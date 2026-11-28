# Custom SimpleMDM workflows

In Admin Center, open **Workflows and Webhooks → Create workflow**. Add steps, then choose **Review and run this workflow** or **Save to this account**. Previously exported JSON files can be imported into the account. In Assistant, ask “Run my saved Onboarding workflow on device 42” or use the Run saved workflow toolbar button. Review the device name, serial number, filters and ordered steps before confirming. A verification-only run works with inventory read access. Assignments require Allow write actions and the corresponding API permissions.

The app records the outcome under **Run saved workflow or view history**. A started manual run continues while the app process remains active after dismissing the review. If the app quits partway through, history retains the last recorded step. Check the device before repeating any assignments.

## External runner for unattended automation

Choose **Export workflow file** to use the same recipe on an automation host.

The runner requires Python 3.8+ and a SimpleMDM API key in the host's SIMPLEMDM_API_KEY environment variable. Use one private directory, run database and least-privilege key per SimpleMDM account. An administrator installs the reviewed file on the host. Anyone who can edit that file can change future actions.

    python3 run.py onboarding.json --db runs.sqlite --device 42
    python3 run.py onboarding.json --db runs.sqlite --history

Manual runs target exactly one device. Schedule the same command using cron or launchd with absolute paths and a service environment containing the key. Remove the schedule to disable it. Example recipe:

    {
      "name": "Pilot onboarding",
      "event": "device.enrolled",
      "match": {"name": "Pilot Mac"},
      "steps": [{"assign_group": 3}, {"assign_profile": 2}, {"verify_app": "com.example.app"}]
    }

Filters use exact string values from the live device record. Use custom.department to match a non-secret department custom attribute. Empty filters match every targeted device. Group assignment preserves existing memberships and uses the apps already assigned to that group. Verify checks the current installed-app inventory. A device can report installation later. Use a verification-only recipe on a schedule to check again without repeating the assignments.

## Webhook delivery

Configure an HTTPS web server with CGI and authenticated POST access for a dedicated webhook principal. Have the server verify credentials and populate CGI REMOTE_USER itself. Configure the matching webhook credentials in SimpleMDM. Map each callback to a fixed executable wrapper such as:

    #!/bin/sh
    exec /usr/bin/python3 /opt/workflows/run.py /opt/workflows/onboarding.json --db /var/lib/workflows/runs.sqlite --cgi

Keep the recipe, database and API key outside the web root. Set request-body and timeout limits at the server. Register the callback URL and select the event in the SimpleMDM dashboard. Remove the callback to disable it. The runner handles enrollment, group-change and lock-enabled events that carry an integer managed device ID in data.device_id or data.device.id. Capture a test delivery to confirm the tenant's metadata before enabling assignments. Unenrollment and ABM additions do not trigger device assignments.

History records completed, skipped, awaiting_app and failed runs. The runner claims webhook deliveries before issuing requests. A duplicate delivery returns without repeating writes. After an interruption, inspect the live device and the run history before manually resuming with the remaining steps. A running entry can indicate a terminated worker. Each manual or scheduled invocation starts a new run.
