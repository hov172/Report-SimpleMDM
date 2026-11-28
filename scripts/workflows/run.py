"""Run a reviewed SimpleMDM workflow manually, from cron, or through authenticated CGI."""
import argparse
import base64
import hashlib
import json
import os
import sqlite3
import sys
from datetime import datetime
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import HTTPRedirectHandler, Request, build_opener

EVENTS = {"device.enrolled", "device.changed_group", "device.lock.enabled"}


def positive(value):
    return type(value) is int and 0 < value < 2**63


def validate(recipe):
    if not isinstance(recipe, dict) or set(recipe) != {"name", "event", "match", "steps"}:
        raise ValueError("Expected name, event, match and steps")
    if not isinstance(recipe["name"], str) or not recipe["name"].strip():
        raise ValueError("Name required")
    if recipe["event"] not in EVENTS | {"manual"}:
        raise ValueError("Unsupported trigger")
    match = recipe["match"]
    if not isinstance(match, dict) or not all(isinstance(v, str) and v for v in match.values()):
        raise ValueError("Expected device attribute names and string values")
    steps = recipe["steps"]
    if not isinstance(steps, list) or not 1 <= len(steps) <= 32:
        raise ValueError("Expected 1 to 32 steps")
    for step in steps:
        if not isinstance(step, dict) or len(step) != 1:
            raise ValueError("Expected one action per step")
        action, value = next(iter(step.items()))
        if action == "verify_app" and isinstance(value, str) and value.strip():
            continue
        if action not in {"assign_group", "assign_profile"} or not positive(value):
            raise ValueError("Invalid action or target")
    return recipe


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


def api(path, write=False):
    credentials = base64.b64encode((os.environ["SIMPLEMDM_API_KEY"] + ":").encode()).decode()
    request = Request("https://a.simplemdm.com/api/v1/" + path,
                      headers={"Authorization": "Basic " + credentials},
                      data=b"" if write else None)
    with build_opener(NoRedirect()).open(request, timeout=20) as response:
        if not write:
            return json.load(response)


def execute(recipe, device, request=api):
    if not positive(device):
        raise ValueError("Expected a positive device ID")
    path = f"devices/{device}"
    record = request(path)["data"]
    if str(record["id"]) != str(device):
        raise ValueError("Device identity mismatch")
    attributes = dict(record["attributes"])
    if any(key.startswith("custom.") for key in recipe["match"]):
        values = request(path + "/custom_attribute_values")["data"]
        attributes.update({"custom." + item["id"]: item["attributes"]["value"]
                           for item in values if not item["attributes"].get("secret", False)})
    if any(attributes.get(k) != v for k, v in recipe["match"].items()):
        return "skipped"
    for step in recipe["steps"]:
        action, target = next(iter(step.items()))
        if action == "assign_group":
            request(f"assignment_groups/{target}/{path}", True)
        elif action == "assign_profile":
            request(f"custom_configuration_profiles/{target}/{path}", True)
        else:
            page = path + "/installed_apps"
            seen = set()
            while True:
                result = request(page)
                if any(app["attributes"].get("identifier") == target for app in result["data"]):
                    break
                if not result["has_more"] or not result["data"]:
                    return "awaiting_app"
                cursor = int(result["data"][-1]["id"])
                if not positive(cursor) or cursor in seen:
                    raise ValueError("Invalid inventory cursor")
                seen.add(cursor)
                page = f"{path}/installed_apps?starting_after={cursor}"
    return "completed"


def deliver(db, recipe, device, event_key=None, request=api):
    db.execute("CREATE TABLE IF NOT EXISTS runs (id INTEGER PRIMARY KEY, started TEXT DEFAULT CURRENT_TIMESTAMP, name TEXT, device INTEGER, event_key TEXT UNIQUE, status TEXT)")
    with db:
        row = db.execute("INSERT INTO runs(name,device,event_key,status) VALUES(?,?,?,'running') ON CONFLICT(event_key) DO NOTHING",
                         (recipe["name"], device, event_key))
        if not row.rowcount:
            return db.execute("SELECT status FROM runs WHERE event_key=?", (event_key,)).fetchone()[0]
    status = "interrupted"
    try:
        status = execute(recipe, device, request)
    except Exception as error:
        status = f"failed HTTP {error.code}" if isinstance(error, HTTPError) else "failed"
        raise
    finally:
        with db:
            db.execute("UPDATE runs SET status=? WHERE id=?", (status, row.lastrowid))
    return status


def event_target(recipe, event):
    if not isinstance(event, dict) or not isinstance(event.get("data"), dict):
        raise ValueError("Invalid event")
    if event.get("type") != recipe["event"] or event["type"] not in EVENTS:
        return None
    when = datetime.fromisoformat(event["at"].replace("Z", "+00:00"))
    if when.tzinfo is None:
        raise ValueError("Missing timezone")
    data = event["data"]
    device = data.get("device_id")
    if device is None and isinstance(data.get("device"), dict):
        device = data["device"].get("id")
    if not positive(device):
        raise ValueError("Missing managed device ID")
    identity = [recipe["name"], event["type"], when.timestamp(), device]
    return device, hashlib.sha256(json.dumps(identity).encode()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("recipe", type=Path)
    parser.add_argument("--db", required=True)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--device", type=int)
    mode.add_argument("--cgi", action="store_true")
    mode.add_argument("--history", action="store_true")
    args = parser.parse_args()
    os.umask(0o077)
    recipe = validate(json.loads(args.recipe.read_text()))
    with sqlite3.connect(args.db) as db:
        if args.history:
            if db.execute("SELECT 1 FROM sqlite_master WHERE name='runs'").fetchone():
                for row in db.execute("SELECT started,device,status FROM runs WHERE name=? ORDER BY id DESC LIMIT 100", (recipe["name"],)):
                    print(*row)
        elif args.cgi:
            if not os.environ.get("REMOTE_USER"):
                return "403 Forbidden"
            if os.environ.get("REQUEST_METHOD") != "POST":
                return "405 Method Not Allowed"
            if os.environ.get("CONTENT_TYPE", "").split(";")[0] != "application/json":
                return "415 Unsupported Media Type"
            raw_length = os.environ.get("CONTENT_LENGTH", "")
            if not raw_length.isascii() or not raw_length.isdecimal() or len(raw_length) > 8:
                return "400 Bad Request"
            length = int(raw_length)
            if not 0 < length <= 65536:
                return "413 Content Too Large"
            try:
                target = event_target(recipe, json.loads(sys.stdin.buffer.read(length)))
            except (ValueError, TypeError, KeyError, AttributeError, RecursionError):
                return "400 Bad Request"
            if target:
                status = deliver(db, recipe, *target)
                if status not in {"completed", "skipped", "awaiting_app"}:
                    return "409 Conflict"
            return "204 No Content"
        else:
            status = deliver(db, recipe, args.device)
            print(status)
            return 0 if status in {"completed", "skipped"} else 1


if __name__ == "__main__":
    try:
        outcome = main()
    except (ValueError, TypeError, KeyError, AttributeError, OSError, sqlite3.Error) as exc:
        if "GATEWAY_INTERFACE" not in os.environ:
            sys.exit(f"Workflow failed ({type(exc).__name__})")
        outcome = "500 Internal Server Error"
    if isinstance(outcome, str):
        print(f"Status: {outcome}\r\nCache-Control: no-store\r\n\r\n", end="")
    else:
        sys.exit(outcome)
