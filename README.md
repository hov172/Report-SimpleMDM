# <img src="Images/app-icon.png" width="48" align="top" alt=""> ReportSimpleMDM

ReportSimpleMDM is a native SwiftUI client for SimpleMDM that runs on macOS, iOS, iPadOS, and visionOS. It gives admins a fast, operator-focused view of fleet state while exposing the full SimpleMDM API surface through native workflows, bulk operations, an API catalog, and runnable endpoint presets.

The app is designed first as a standalone SimpleMDM operations client. Optional MunkiReport enrichment is supported but additive rather than foundational.

**Assistant guides** · [Questions to ask the Assistant](#common-questions-to-ask-the-assistant) · [Custom report examples](#common-custom-report-requests) · [Find an installed app on one device or across the fleet](#example-k2-assignment-group-and-keyaccess-installation)

## Download

- **iOS and iPadOS (App Store):** [ReportSimpleMDM on the App Store](https://apps.apple.com/us/app/reportsimplemdm/id6760626379)
- **macOS (Mac App Store, recommended):** [ReportSimpleMDM on the Mac App Store](https://apps.apple.com/us/app/reportsimplemdm/id6760626379?platform=mac)
- **macOS (direct, manual alternative):** notarized DMG of [2.2.4 (Build 35)](https://github.com/hov172/Report-SimpleMDM/releases/tag/v2.2.4-build35), split into two files because the app is larger than GitHub's 2 GiB limit per release file. A single-file copy of the same 2.2.4 (Build 35) DMG is on [Google Drive](https://drive.google.com/file/d/1XkveBil4v3vaIEa01wHSa0v75jizZv9r/view?usp=sharing) (about 2.5 GB), so there is nothing to join.
  - **Two files:** download both into one folder and keep their original names (the second ends in `.002.dmgpart`; do not rename or merge them). Then open the `.dmg`; macOS reads the second part automatically.
  - **Will not open?** A file smaller than its size in the release listing means the download was cut short, so download it again. Then check the image:

    ```sh
    hdiutil verify ReportSimpleMDM-2.2.4-b35.dmg
    ```

  - **Error 110 when double-clicking?** Mount it from Terminal in that folder, then drag the app to Applications:

    ```sh
    hdiutil attach ReportSimpleMDM-2.2.4-b35.dmg
    open /Volumes/ReportSimpleMDM
    ```
- **iOS (TestFlight):** [Join the public beta](https://testflight.apple.com/join/JMh5jvXY) to get builds before they reach the App Store

## What's New in 2.2.4 (Build 35)

- **Fleet questions are answered in code:** group, profile, catalog and device totals, device filters, combinations of conditions and "which devices..." lists no longer depend on the model. Version counts work for any app ("how many devices have KeyAccess version 7"), including "no older copy", "nothing newer", "both A and B", "either A or B" and "A but not B". Apple Intelligence and the local model give the same numbers.
- **Refresh re-syncs everything:** start a question with "refresh" to re-sync the records and re-read the apps and profiles of every device that checked in since its list was read. Data older than 12 hours is re-synced automatically before an answer.
- **Honest numbers:** devices whose lists could not be read are reported, not counted from old data, and a count a model gives without reading your data is withheld.

## What's New in 2.2.3 (Build 34)

- **Crash fix:** the app could abort while the Assistant was reading its cached per-device lists. They are now stored inside the database. The first launch after updating drops the old cache and the lists are re-read from SimpleMDM when needed, so the first Assistant answer can be slower.

## What's New in 2.2.2 (Build 33)

- **Version counts are exact:** "How many have KeyAccess 8 or higher", "...with no older copy" and "...but still has an older copy" are answered in code from `get_app_coverage`, so Apple Intelligence and the local model give the same numbers. The answer says how old the lists are, and starting with "Refresh, then" re-reads them first.
- **Other version questions** ("which devices have KeyAccess 8 or higher") now reach the model instead of ending in a report with no number.
- **Apple Intelligence** tool arguments written `name:value` work, and its list tools return smaller pages so they fit its 4 KB limit.

## What's New in 2.2.1 (Build 32)

- **Right app counts:** a device with two copies of an app (an old 7.8 beside a newer 8.x) counts once. "How many have KeyAccess 8 or higher" now reports `meeting`, `fullyOn` (no older copy left) and `alsoOlder`, and reports say how many devices their rows are on.
- **Fresher data:** answers say how old the installed lists are, you can ask the Assistant to refresh them, and after every sync the oldest per-device lists are re-read in the background.
- **Keyboard:** suggestions stay tappable while a reply streams.

## What's New in 2.2.0 (Build 31)

- **Fewer tokens, same answers:** OpenAI, OpenRouter and GitHub Models now receive tool groups chosen by your question (about 5,000 tokens a request instead of 33,000); Settings, Assistant, Send all tools restores everything. On a 111-prompt gpt-4.1 check the planned set matched the all-tools set on correct first calls at about a third of the input tokens (see the changelog for the numbers and their limits).
- **The assistant reads what it is missing:** fleet-wide app, profile and user questions read the per-device lists they need first (up to 600 devices a question), and a **Sync now** banner appears when the cache is old.
- **Saved names are per fleet**, and `get_device` now includes a device's cached users.
- Rate-limit waits follow `Retry-After` (seconds or date) and `X-RateLimit-Reset`.

## What's New in 2.1.9 (Build 30)

- **Smarter names:** when no rule matches an app or profile name, the assistant engine you selected reads the whole installed catalog (name, bundle id, device count) page by page and picks the match; bundle ids such as `com.vendor.k2` now match "K2". A name that still matches nothing is reported in its own "Not found" paragraph.
- **Saved names:** say "remember K2 is Secure Client" in the chat, or add it under Settings, Assistant, Saved names; reports use it first. Kept per fleet (the account you are connected to), stored on the device, not synced. Names saved by an older version stay unassigned until you assign them to a fleet in Settings.
- **Assistant device lists:** installed apps, profiles and local users of a device are read from the server when they were never read or are over a day old, instead of asking you to open the device first.
- **Focused reports:** "create a PDF of the Macs missing KeyAccess" builds exactly that report (also saved as Word and Excel). Custom reports can list apps, profiles, users and logs, count and cross-tab, total and average, sort and limit, use dates like "30 days ago", and start with an "Asked for" block that shows what the report covers.
- **Local model:** the bundled model scores 50 of 50 on the assistant evaluation, and text inside a device name can no longer make it run a tool.

## What's New in 2.1.8 (Build 28)

- **Assistant:** "Which computers are not running K2 or KeyAccess?" now gets the focused app report instead of a full fleet inventory that dropped K2. "Not running" and "not using" are read as not installed, and the report says the installed list cannot show whether an app is running.

## What's New in 2.1.7 (Build 27)

- **Assistant app questions:** "which Macs have or lack Slack", including "Slack and Zoom", "Slack or Zoom", comma lists, and follow-ups like "what about Zoom", are scoped to the group, platform and window you name.
- **Smarter names:** "MS Teams" finds "Microsoft Teams", "Chrome" finds "Google Chrome.app", "Zoom" finds "zoom.us", one-letter typos match, a bundle id can name an app its display name hides, and the report says what each name matched and what it left out. When no rule matches, the assistant engine you selected reads the installed catalog and picks the name, and the report says so. A name that still matches nothing is flagged as "Not found"; tell the chat "remember K2 is Secure Client" (or use Settings, Assistant, Saved names) and reports use it from then on.
- **Honest coverage:** lists that were never read, are over 24 hours old, or failed to refresh count as unknown, never as missing an app.
- **Custom reports:** filter any combination of AND, OR and NOT conditions over every device field, installed apps, profiles and local users; malformed filters are rejected instead of matching everything.
- **Share formats and progress:** every report type exports every format, and the chat shows live progress while a report runs.
- **Devices:** the keyboard can be dismissed by dragging or tapping Done.


## What's New in 2.1.6 (Build 26)

- **Inventory report:** a new "Fetch installed apps and profiles first" switch reads each device's lists before building, and devices never fetched now say "not fetched" instead of "none".
- **Page layout:** every report picks portrait or landscape from the widths of its tables.
- **PDF export:** fixed the render timeout and the empty PDF.
- **Assistant:** fixes for OpenAI 400 errors, "No report was generated", and the on-device model's decode error. It keeps the phone awake during a reply, and the text field stays editable so keyboard suggestions work.
- **Custom reports:** "not in group" filters now match correctly and unknown filter fields are rejected instead of silently matching everything.


## What's New in 2.1.5 (Build 25)

- **Workflows:** save, import and export account-specific workflows from Admin Center or the Assistant. Pick a managed device, review its serial number and every step, then run it. Each run's result is shown in the app.
- **Safe by default:** installed-app checks need read access, and group and profile assignments need write access and your approval.
- **Companion runner:** run workflows on a schedule or from a webhook with [the workflow runner](scripts/workflows/README.md).
- **Assistant coverage:** tools now cover all 135 documented SimpleMDM API method and path pairs.
- **What the Assistant can do:** ask about your fleet in plain language and get tables, charts and exportable reports back, look up device details, and draft or run saved workflows. It has 238 tools covering every documented SimpleMDM API route. Write actions are off by default, and when you turn them on, every change appears as an approval card before anything is sent.
- **Pick your AI engine:** Apple Intelligence, the bundled on-device model, your own Ollama server, or a cloud engine (Claude, OpenRouter, GitHub Copilot Models, OpenAI / Codex) with your own API key. Cloud engines are off until you choose one and accept a one-time privacy notice, and secrets are redacted before anything is sent. [Set up a cloud engine](#set-up-a-cloud-engine-step-by-step).
- **Quick Model switch:** the chat's More menu (iPhone) and side panel (iPad and Mac) have a Model item that switches engine or Claude model without opening Settings.
- **Ollama:** Settings > Assistant shows the real tool count instead of a stale number.

Earlier releases are in the [Changelog And Release History](#changelog-and-release-history).

---
## 🌐 Connect With Me
- [GitHub](https://github.com/hov172)  
- [PowerShell Gallery](https://www.powershellgallery.com/profiles/hov172)  
- 📨 Slack: **@Hov172**  
- 🕹️ Discord: **Jay172_**  
- [LinkedIn](https://www.linkedin.com/in/jesus-a-785bb616?trk=people-guest_people_search-card)  
- 🐦 [Twitter / X (@AyalaSolutions)](https://twitter.com/AyalaSolutions)  
- <a href="https://bsky.app/profile/ayalasolutions.bsky.social"><img src="https://raw.githubusercontent.com/bluesky-social/social-app/main/assets/logo.png" width="20" alt="Bluesky Logo"></a> [@AyalaSolutions](https://bsky.app/profile/ayalasolutions.bsky.social)  
- [![Buy Me A Coffee](https://img.shields.io/badge/Buy_Me_A_Coffee-FFDD00?style=flat&logo=buy-me-a-coffee&logoColor=black)](https://buymeacoffee.com/hov172)  
- 📧 *Contact via GitHub, Social accounts issues or discussions*  

## Screenshots

All screenshots use the built-in sample data (Settings, "Try with sample data"). Nothing in them is a real device.

### Dashboard
![Dashboard with KPI cards, Action Items, Enrollment Status, and OS Versions](Images/mac-01-dashboard.jpg)

### Device Inventory
![Device list with status and OS filters, search, serial, security state, and last-seen times](Images/mac-02-devices.jpg)

### Device Detail
![A MacBook Pro with battery, storage, security checks, hardware details, and device actions](Images/mac-03-device-detail.jpg)

### Fleet Assistant
![Fleet Assistant with a fleet brief, suggested questions, and a model switch](Images/mac-04-assistant.jpg)

### Fleet Audit
![Fleet Audit summary with danger, warning, and info counts and recommended fixes](Images/mac-06-fleet-audit.jpg)

### Admin Center
![Admin Center with API coverage counts, operation groups, and the tools list](Images/mac-07-admin-center.jpg)

### On iPhone
<p>
  <img src="Images/iphone-01-dashboard.jpg" width="230" alt="Dashboard on iPhone">
  <img src="Images/iphone-03-device-detail.jpg" width="230" alt="Device detail on iPhone">
  <img src="Images/iphone-04-assistant.jpg" width="230" alt="Fleet Assistant on iPhone">
</p>

## Table Of Contents

- [What The App Can Do Today](#what-the-app-can-do-today)
- [Architecture](#architecture)
- [Platform Support](#platform-support)
- [Detailed Capability Breakdown](#detailed-capability-breakdown)
- [Settings, Diagnostics, And Operator Controls](#settings-diagnostics-and-operator-controls)
- [API Permission Model](#api-permission-model)
- [Performance Characteristics](#performance-characteristics)
- [How Data Flows Through The App](#how-data-flows-through-the-app)
- [Startup, Sync, Cache, And Snapshot Lifecycle](#startup-sync-cache-and-snapshot-lifecycle)
- [MunkiReport SimpleMDM Module](#munkireport-simplemdm-module)
- [Works With SimpleMDM-MunkiReport And SimpleMDM-MCP](#works-with-simplemdm-munkireport-and-simplemdm-mcp)
- [Quickstart](#quickstart)
- [Using The Fleet Assistant And Automation](#using-the-fleet-assistant-and-automation)
  - [Questions to ask the Assistant](#common-questions-to-ask-the-assistant)
  - [Custom report examples](#common-custom-report-requests)
  - [Find an installed app on one device or across the fleet](#example-k2-assignment-group-and-keyaccess-installation)
- [Deployment Examples](#deployment-examples)
- [Feature To Data Source Mapping](#feature-to-data-source-mapping)
- [Capability Matrix](#capability-matrix)
- [Permission Matrix](#permission-matrix)
- [Endpoint Appendix](#endpoint-appendix)
- [Failure Modes And Fallback Behavior](#failure-modes-and-fallback-behavior)
- [Known Limitations](#known-limitations)
- [Known Bugs](#known-bugs)
- [Security And Secrets](#security-and-secrets)
- [Architecture Diagram](#architecture-diagram)
- [Troubleshooting Recipes](#troubleshooting-recipes)
- [Glossary](#glossary)
- [Changelog And Release History](#changelog-and-release-history)
- [Validation Checklist](#validation-checklist)
- [Important Operational Details](#important-operational-details)
- [Security And Storage](#security-and-storage)
- [Current Boundaries And Caveats](#current-boundaries-and-caveats)
- [Bottom Line](#bottom-line)
- [Building the local model engine](#building-the-local-model-engine)
- [Fleet assistant engines](#fleet-assistant-engines)
- [Connect With Me](#connect-with-me)

## What The App Can Do Today

At a practical level, the current codebase supports all of the following:

- connect directly to SimpleMDM with a saved API key
- save and switch between multiple SimpleMDM accounts without re-entering credentials
- browse and filter the live device fleet
- bulk-select devices and execute lock, sync, push-apps, restart, disable Activation Lock, or send-message across all selected at once
- export the current device list to CSV via the native share sheet
- cache fleet data locally for fast relaunches
- inspect enrolled and non-enrolled devices
- load device subresources including profiles, apps, users, and logs
- view and inline-edit custom attribute values per device
- run scripts on a specific device and receive a local notification when the job completes
- execute common and advanced device actions, and review single-attempt **Device Action History** receipts with read-only check-in, Activation Lock, and command-log evidence plus CSV export
- preview live **Profile Assignment Preview** impact (lose, keep, or need verification) before removing a profile from a group across Profile Manager, Assignment Group Manager, and assistant approval cards, and inspect per-device profile assignment sources and App Restrictions precedence
- run offline **Fleet Audits** against the cached fleet and the public SOFA OS feed (`sofafeed.macadmins.io`) with prioritized findings and fixes
- generate, preview (paginated PDFKit), compare, and export **Reports** (Fleet Security Audit, Device Logs Audit, Inventory, Executive Summary, Configuration Backup, and Custom Reports with reusable templates) as PDF, Markdown, CSV, Word (`.docx`), and Excel (`.xlsx`)
- schedule daily or weekly **Fleet Digests** comparing complete sync snapshots with opt-in local notifications, PDF/CSV export, and optional on-demand AI narrative
- track frozen assignment-group cohorts against a minimum OS target and deadline in **OS Update Rollouts**, with deadline follow-up digests and spreadsheet-safe CSV exports
- query the fleet and run approval-gated operations in the **Assistant** tab across **7 AI engines** (on-device Apple Intelligence, bundled `llama.cpp`/Qwen3, Ollama, Claude, OpenRouter, GitHub Copilot Models, and OpenAI / Codex) with a searchable tool catalog, native Markdown rendering, interactive Swift Charts, and fullscreen table/chart expand viewers
- summarize DEP server token status on the dashboard and surface a token-expiry action item when renewal is needed
- view the push certificate expiry date and see a prominent warning banner when it expires in fewer than 30 days
- review dashboard Action Items and customize which triage signals are shown
- create and manage assignment groups, including viewing filter criteria for dynamic groups
- set custom attribute values on assignment groups
- create and manage app catalog entries, including viewing and deleting Munki pkginfo
- create and manage custom configuration profiles
- create and manage custom declarations
- create, edit, and delete custom attribute definitions
- browse account-level MDM logs with search and CSV export
- manage enrollments, DEP servers, push certificates, managed app configs, scripts, and script jobs
- view account details including name, email, push certificate status, and ABM connection state
- edit account settings
- browse a built-in SimpleMDM API catalog with copy-as-curl support
- tune cache freshness, inspect sync history, and review sync diagnostics

This is not just a dashboard demo. The app contains real management surfaces, write flows, confirmation UX, permission-aware behavior, local persistence, and a wide range of operational tooling covering the full SimpleMDM API v1.55 surface.

## Architecture

### Source Of Truth

The app works in two modes:

- `SimpleMDM API Only`
  - direct read and write access to SimpleMDM
  - no MunkiReport dependency
- `SimpleMDM + MunkiReport Module`
  - SimpleMDM remains the system of record for devices and actions
  - optional MunkiReport module data can enrich dashboards and device detail with supplemental context

SimpleMDM is the source of truth for:

- device inventory
- device detail and subresources
- device actions
- resource management
- catalog operations
- write mutations

MunkiReport support is additive. When configured, the app can read module-backed data to enrich:

- dashboard widgets
- connected-resource summaries
- supplemental fleet context
- source detection and enrichment-health visibility

If MunkiReport is not configured, the app still functions as a standalone SimpleMDM client.

### App Structure

The top-level app experience is organized into five main tabs:

- `Dashboard`
- `Devices`
- `Admin`
- `Assistant`
- `Settings`

On first launch, the app shows a setup flow that verifies the SimpleMDM API key against `GET /account`, writes it to the keychain, and saves connection metadata in user defaults. Once configured, the main tab UI is unlocked.

The welcome screen also offers `Try with sample data`. Sample data mode runs the entire app against a bundled fictional tenant (14 devices across macOS, iOS, and tvOS, plus groups, profiles, apps, scripts, webhooks, and logs) without an account or network access. A `URLProtocol` registered on the service session answers requests signed with the sample-mode sentinel key from JSON fixtures in `ReportSimpleMDM/DemoData`, so every view, decoder, and filter runs unchanged. Write actions return a 403 with "Not available in sample data mode", a banner marks every tab, and sample records cache under their own host key so they never mix with a real tenant. Saving a real key or tapping `Connect tenant` exits the mode. Fixtures are regenerated with `scripts/generate_demo_fixtures.py`.

### Connecting To The Optional MunkiReport Module

If you use the MunkiReport `simplemdm` module, the setup, connection, examples, and usage notes are grouped later in [MunkiReport SimpleMDM Module](#munkireport-simplemdm-module).

### Persistence And Startup Strategy

The app is designed to be usable on larger fleets and slower networks. It uses:

- SwiftData-backed persistence for cached devices, launch snapshots, resource records, smart groups, and sync history
- keychain storage for SimpleMDM and optional MunkiReport secrets, including per-account keys for multi-account support
- cache-first startup so a recent fleet snapshot can appear before a live refresh finishes
- incremental page persistence during device pagination
- deferred loading of secondary dashboard resources after the initial device snapshot appears
- sync summaries that track request counts, request category, duration, and errors

The current persistence model includes cached fleet data, launch snapshots, resource records, smart-group data, and sync history.

## Platform Support

The project is a shared SwiftUI app for Apple platforms. Minimum versions: iOS and iPadOS 18.0, macOS 14.6, visionOS 26.2. The Apple Intelligence engine additionally needs macOS 26 or iOS 26 with Apple Intelligence turned on.

Current platform-specific behavior includes:

- iOS background refresh scheduling on physical devices
- local notifications for script job completion (not iOS-only)
- compact iPhone layouts for dashboard and inventory screens
- macOS split-view device detail with a dedicated actions sidebar
- visionOS shares the same SwiftUI codebase, with iOS-only behaviors compiled out where the platform does not support them
- a common shared service layer and most shared management workflows across the supported platforms

## Detailed Capability Breakdown

### 1. Dashboard

The dashboard is a substantial operational screen. It currently supports:

- total device KPI
- enrolled vs unenrolled KPI
- enrollment status widget
- OS version breakdown
- recently seen devices, each with the date and time of its last check-in
- device posture summary
  - DEP-enrolled
  - supervised
  - FileVault enabled
- push certificate expiry banner
  - warning state when fewer than 30 days remain
  - critical state when fewer than 7 days remain
- Action Items panel
  - enabled by default
  - works with either the original dashboard layout or Compact Dashboard Layout
  - each Action Item type can be enabled or disabled individually
  - items are grouped by SimpleMDM API, MunkiReport module, MunkiReport supplemental, and cache source
- auto-hide control for the `Unenrolled` KPI when the count is zero
- live direct-resource cards
  - DEP servers
  - scripts
  - script jobs
  - assignment groups
  - apps
  - custom declarations
  - push certificate

When optional module data is available, the dashboard adds a labeled **MunkiReport Insights** section (a header with a MODULE tag and the configured server host) grouping the module-only widgets:

- sync health
- compliance
- supplemental overview
- AppleCare coverage
- MCP Findings — severity totals (danger/warning/info) plus the 5 most recent active findings (severity, category, serial), with a "+N more" overflow line and a "View All Findings" link to the in-app findings list, fed by the module's token-readable `get_mcp_findings?limit=25` route
- Findings Timeline — a 30-day New vs Resolved line chart (Swift Charts; New in the warning/orange color, Resolved in mint), fed by `get_mcp_finding_timeline?days=30`, with an empty state ("No findings activity in the last 30 days.") when there's nothing to show
- Top Devices by Findings — a ranked list (max 10) of devices by weighted active-finding risk (score = 3×danger + 2×warning + 1×info) with per-severity count badges and the score, fed by `top_devices` in `get_mcp_finding_stats`

The section renders only while module data is actually loading successfully — in API-only mode (or when the module connection is down) it disappears entirely, so the dashboard looks complete in every backend mode. The three findings cards additionally need a MunkiReport module release with the analytics routes above (beyond the current documented module baseline, on the unreleased v1.3.0 line); on older modules, or when MCP findings are disabled server-side, those routes 404/403 and the affected card simply doesn't render — the rest of the section is unaffected. All module widgets, including the findings cards, use the fixed `X-SIMPLEMDM-API-KEY` auth header when header auth is in use; no MunkiReport browser session is needed.

Dual-source widgets stay in the main grid and switch data sources transparently: OS version breakdown, assignment group distribution, and resource type distribution show a small "via MunkiReport" caption when module data is feeding them, and fall back to direct SimpleMDM API data otherwise.

Interactive navigation is wired into dashboard content. Examples:

- selecting `Unenrolled` jumps into a filtered device list
- selecting a specific OS version opens devices filtered to that version
- posture panels drive inventory filtering
- live resource cards open resource-specific list or management screens

Startup behavior is optimized for faster first paint:

- a cached device snapshot may render first
- the first page of live devices can publish quickly
- remaining pages continue in the background
- lower-priority dashboard resources are deferred until after the initial fleet view appears

The dashboard also exposes operational health:

- refresh banners
- sync health
- freshness state
- collapsible or lower-priority diagnostic surfaces so primary fleet information stays prominent

### 2. Device Inventory

The device list supports both local filtering and live server-side querying.

Supported search and filtering behavior includes:

- server-side SimpleMDM search
  - name
  - serial
  - UDID
  - IMEI
  - MAC address
  - phone number
- status filtering
- OS-family filtering
- exact OS version filtering
- posture filtering
  - DEP enrolled
  - supervised
  - FileVault enabled
- model family filtering
- passcode compliance filtering
- assignment group filtering
- device group filtering
- last-seen recency filtering
- `include awaiting enrollment`
- `include secret custom attributes`

The device list also supports local smart groups backed by SwiftData, so operators can save and reapply local filter bundles without going back to the server.

#### Bulk Actions

The device list has a selection mode. When active:

- tap any device row to toggle it into the selection set
- a bottom action bar appears showing the count of selected devices
- available bulk actions: Lock, Sync, Push Apps, Restart (confirmation-gated), Disable Activation Lock (confirmation-gated), and Send Message (Send Message opens a sheet to compose one message for all selected devices)
- the bulk action bar scrolls horizontally so actions never overflow on narrow screens
- all selected devices receive the action concurrently via a task group
- exiting selection mode or completing an action clears the selection

#### CSV Export

A share-sheet button in the toolbar exports the current filtered device list to CSV. The export includes:

- Name
- Serial
- Status
- Model
- OS Version
- Last Seen
- Supervised
- DEP
- FileVault
- IP Address

### 3. Device Detail

Device detail is one of the deepest parts of the app.

Current device detail behavior includes:

- a dedicated overview experience
- an inventory view
- an Attributes tab
- a Jobs tab
- device actions
- automatic live detail loading for enrolled devices
- graceful handling for non-enrolled devices

The overview and inventory flows expose:

- battery data
- storage data
- hardware identity
- security posture
- connected resources
- assignment group and device group context
- synced subresource summaries
- full inventory fields
- an opt-in Device Secrets card on the Inventory tab (FileVault recovery key, firmware and recovery lock passwords, Activation Lock bypass codes, admin passwords, Lock & Erase PINs), masked by default with per-row reveal and copy; shown only when `Show Device Secrets` is enabled

#### Custom Attributes Tab

The Attributes tab shows all attribute definitions from the account. For each attribute:

- the current value for this device is shown
- an inline text field allows editing the value
- a Save button writes the new value to the API immediately
- save state per attribute is tracked independently so multiple can be edited at once

#### Script Jobs Tab

The Jobs tab shows recent script jobs associated with this device and allows running new ones.

- all script jobs linked to this device are listed with status badges and timestamps
- status badge colors: mint for completed, amber for pending, red for failed
- a script picker shows all scripts in the account
- Run button creates a new script job scoped to this device
- the service layer fires a local push notification when the job reaches a terminal status

### 4. Device Subresources

The app loads and displays multiple per-device subresources:

- profiles
- installed apps
- users
- logs

Subresource UI includes:

- expand/collapse behavior
- summary counts
- section-based navigation from summary rows
- device log fetches using device-specific lookup
- log-detail fetches for individual log records

When MunkiReport enrichment is configured, device detail can show connected-resource summaries and MCP findings summaries for supplemental module-backed context. MCP findings are not shown when MunkiReport is not configured.

### 5. Installed Apps

Installed apps are implemented as a real workflow, not a raw JSON dump.

Current installed-app features include:

- per-device installed-app lists
- installed-app detail screens
- grouping by management and catalog state
  - managed and in catalog
  - managed and not in catalog
  - unmanaged and in catalog
  - unmanaged and not in catalog
- catalog matching against live SimpleMDM app records
- assignment-group-derived app context
- managed-app-config signal visibility

Supported installed-app actions include:

- request management
- update
- uninstall

The service layer keeps a cached per-device installed-app inventory state so the UI does not have to recompute joins and derived state on every render.

### 6. Device Actions

The app supports a wide range of device actions.

Current action coverage includes:

- lock
- wipe — including the additional parameters Preserve cellular data plan, Release Activation Lock, Disallow Proximity Setup, Return to Service (with WiFi profile picker), **Preserve Managed Apps** (iOS 26+/visionOS 26+, with Return to Service), and Obliteration behavior (macOS)
- sync or refresh
- clear passcode
- **restart** — remote restart for supervised devices; also available as a confirmation-gated bulk action with receipt tracking
- shutdown
- push apps
- clear restrictions password
- **send message** — composes and sends a message to the device (supervised iOS/iPadOS); also available as a bulk action
- **disable activation lock** — releases Activation Lock so the device can be set up by a new user (enrolled + supervised devices that currently have Activation Lock on); also available as a confirmation-gated bulk action with receipt tracking
- **refresh cellular plans** — refreshes eSIM/cellular plans using the carrier's eSIM server URL (enrolled, cellular-capable iOS devices)
- unenroll

Tracked **Restart** and **Disable Activation Lock** requests (from Device Detail, bulk actions, and Assistant writes) persist an account-scoped **Device Action History** receipt before sending and execute single-attempt (`maxAttempts = 1`) so transient network failures never duplicate commands. Refreshing evidence in **Admin → Device Action History** (or from Device Detail / the post-batch results sheet) performs only read-only `GET` requests for device state and command logs, distinguishes `Confirmed`, `Unverified`, `Rejected`, and `Command failed`, and exports filtered rows to CSV.

Each action is gated by an availability rule and shows a disabled state with the reason when the current device does not qualify (for example, not enrolled, not supervised, Activation Lock not enabled, or no cellular capability). The device detail inventory also surfaces an **Activation Lock** status row (Enabled / Disabled / Unknown).

Lost Mode support includes:

- enable
- disable
- play sound
- update location

Advanced action coverage includes:

- clear firmware password
- rotate firmware password
- clear recovery lock password
- rotate recovery lock password
- rotate FileVault recovery key
- set admin password
- rotate admin password
- update OS
- enable remote desktop
- disable remote desktop
- enable bluetooth
- disable bluetooth
- set time zone

Safeguards in the UI include:

- explicit confirmation for destructive actions
- lock-specific payload handling
- wipe-specific confirmation flow
- lost-mode form validation
- separation of mutation errors from detail-loading errors

Action availability is permission-aware and state-aware. The app disables actions after observed permission failures and presents the missing permission domain in a user-facing way.

### 7. Device Editing And Assignment

Native device management includes:

- edit the SimpleMDM record name
- edit device-facing name where supported
- create device placeholders
- assign a device to assignment groups
- remove a device from assignment groups
- optionally remove other group assignments when moving a device

On macOS, device management is especially strong because the detail view keeps actions in a dedicated sidebar.

### 8. Assignment Groups

Assignment groups are a first-class management area.

Current assignment-group workflows include:

- list and search groups
- create groups
- edit groups
- delete groups
- inspect group metadata
- inspect membership summaries
- assign and unassign apps
- assign and unassign profiles
- assign and unassign devices
- push apps
- update apps
- sync profiles
- clone groups

The group list row displays a Static or Dynamic capsule badge for each group so type is visible at a glance without opening the detail screen.

#### Dynamic Groups

When a group has `group_type: dynamic`, the detail screen shows a read-only Filter Criteria section:

- Attribute — the device field used for matching
- Operator — the comparison operator
- Value — the match target
- Matched Devices — the current member count

Dynamic group membership is computed by SimpleMDM and cannot be edited directly.

#### Custom Attributes On Groups

The group detail screen includes a Custom Attributes section listing all attribute definitions in the account. Each row shows a text field for the value and a Save button that writes the value to `PUT /assignment_groups/{id}/custom_attribute_values/{key}`.

The group detail screen also tracks local assignment state for:

- assigned app IDs
- assigned profile IDs
- assigned device IDs

This gives the UI fast feedback while still writing back through the service layer.

### 9. Apps And App Catalog

The app catalog is managed natively.

Current app-catalog coverage includes:

- list and search app records
- create App Store catalog entries
- edit catalog entries
- delete app records
- inspect app detail
- inspect device installs for a catalog app
- jump from a catalog app into assignment-group management
- jump from a catalog app into managed-app-config workflows
- view and delete Munki pkginfo XML for a catalog app

#### Munki Pkginfo

Each app in the catalog has a Munki Pkginfo action. The view:

- fetches the raw XML pkginfo via `GET /apps/{id}/munki_pkginfo`
- displays the XML in a horizontally scrollable monospaced view
- allows permanent deletion via `DELETE /apps/{id}/munki_pkginfo` with a confirmation dialog

### 10. Profiles

Profile coverage is split between live profiles and custom configuration profiles.

Current profile workflows include:

- browse live profile records
- browse custom configuration profiles
- create custom configuration profiles with full SimpleMDM parameter parity (user scope, attribute support, escape attributes, reinstall after OS update, declarative, auto-renew SCEP certificates, allowed platforms, min/max macOS version, and allowed macOS architecture)
- edit custom configuration profiles with the same full parameter set, pre-filled from the existing profile
- restrict custom profiles via the Platform Restrictions editor — per-platform targeting (macOS / iOS / iPadOS / tvOS), a macOS version range, and Mac architecture (any / Intel x86 / Apple Silicon arm), with validation that blocks auto-renew SCEP alongside declarative and enforces max ≥ min versions
- delete custom configuration profiles
- download custom configuration profile contents
- inspect live or custom profile details
- deploy profiles to devices
- deploy profiles to device groups
- manage assignment-group relationships for profiles, with live **Profile Assignment Preview** before removing a profile from a group (showing which devices will lose their last known assignment, keep the profile via another direct/group/legacy source, or need verification)
- inspect per-device profile assignment sources and competing App Restrictions group priority from Device Detail

The codebase distinguishes:

- `custom configuration profiles` — fully managed as native CRUD workflows
- the broader live `profiles` endpoint — available as a browsable reference and deployment surface

### 11. Custom Declarations

Custom declarations are a native feature area.

Current declaration workflows include:

- list declarations
- inspect declaration details, including the Payload UUID used to reference `com.apple.asset.*` declarations
- download declaration payloads
- inspect payload content in-app
- create declarations
- edit declarations
- delete declarations
- assign declarations to devices
- unassign declarations from devices
- enter declaration management from device inventory

### 12. Custom Attributes

Custom attributes are fully managed in the app.

#### Attribute Definitions

The Custom Attributes tool in Admin Center supports:

- list all custom attribute definitions
- create a new attribute with a name and optional default value
- edit an existing attribute name or default value
- delete an attribute with a confirmation dialog

#### Per-Device Values

The device detail Attributes tab allows:

- viewing the current value of every attribute on a device
- editing any value inline
- saving individual values independently via `PUT /devices/{id}/custom_attribute_values/{key}`

#### Per-Group Values

The assignment group detail screen Custom Attributes section allows:

- setting any attribute value on the group via `PUT /assignment_groups/{id}/custom_attribute_values/{key}`

### 13. Managed App Configs

Managed app configurations have native coverage.

Current supported workflows include:

- list configs by app
- create config entries
- delete config entries
- push managed-config updates
- app-linked entry points from catalog-app detail
- value-type-aware entry forms

### 14. Enrollments

Enrollment management is implemented with dedicated views.

Current enrollment workflows include:

- list active enrollments
- inspect enrollment details
- send invitations by email or phone
- review enrollment URL and auth flags
- delete enrollments after typing DELETE to confirm

### 15. DEP Servers

DEP server management is in place.

Current DEP workflows include:

- list registered DEP servers
- inspect summary metadata
- view token status and expiry details for each DEP server
- trigger `sync with Apple`
- load and inspect DEP devices for a server

### 16. Push Certificate Management

The app currently supports:

- show the current APNs push certificate metadata via `GET /push_certificate`
- display expiry date and days remaining
- fetch the signed CSR
- upload replacement certificate content
- push certificate expiry banner on the dashboard when fewer than 30 days remain

### 17. Scripts And Script Jobs

Scripts and jobs are part of the lower-tier admin tooling.

Current capabilities include:

- list scripts
- create scripts
- update scripts
- delete scripts
- list script jobs
- create script jobs targeting devices, assignment groups, or custom attribute patterns
- cancel script jobs
- inspect job results and output
- run a script directly from device detail
- receive a local push notification when a job reaches a terminal status (completed, failed, cancelled, error)

The notification system polls the job status every 10 seconds for up to 10 minutes. Notification permission is requested automatically the first time a script job is created.

### 18. Webhooks

SimpleMDM's API has no webhook endpoints (`/webhooks` answers 404), so the app cannot list, create, edit or delete webhooks. See SimpleMDM's API documentation for the events it can send.

Admin Center → Webhooks Guide is a read-only reference of the supported event types. The Assistant's `verify_webhook_payload` tool checks a webhook body you paste in.

### 19. Account Management

The Account settings screen provides:

- account name
- account email
- ABM (Apple Business Manager) connection status
- push certificate Apple ID
- push certificate expiry date with days remaining
- inline editing of the account name via `PATCH /account`

### 20. Account Logs

The Account Logs tool in Admin Center provides a full account-level MDM log browser.

Features:

- fetches all log entries from `GET /logs` with cursor-based pagination
- client-side search by event type, namespace, level, or log ID
- each row shows event type, namespace and level capsule badges, and timestamp
- tap any row to open the full log entry detail screen
- Load More button for paginating through large log histories
- refresh button to reload from the beginning
- CSV export of all loaded log entries via the native share sheet

The CSV export includes: ID, Event Type, Namespace, Level, Source, Timestamp.

### 21. Multi-Account Support

The app supports saving and switching between multiple SimpleMDM accounts.

From Settings → Saved Accounts:

- save the current connection as a named account profile
- the API key and MunkiReport credentials are stored per-account in the keychain using UUID-namespaced service strings
- all non-secret connection metadata (backend mode, URLs, action names) is stored in UserDefaults
- tap any saved account to switch to it — the service layer resets and reloads automatically
- the active account is marked with a badge
- the trash button in the Delete Account card removes a saved account profile, its keychain entries and its Assistant memory and audit files (no confirmation prompt)

Switching accounts is non-destructive. The previously active connection state is preserved in its account profile and can be switched back to at any time.

### 22. Admin Center

The `Admin` tab groups operations by operational value and frequency and acts as a central launch point for native tools and API-backed endpoint workflows.

It currently includes:

- `High Value` operations
  - device search and include flags
  - device-user deletion
  - firmware and recovery-lock operations
  - FileVault key rotation
  - admin-password operations
  - OS update
  - remote desktop and bluetooth controls
  - time-zone update
  - assignment-group device assignment and unassignment
- `Medium Value` operations
  - device creation and update
  - assignment-group CRUD
  - app CRUD
  - custom attribute operations
  - enrollment invitation and deletion
  - DEP sync
- `Lower Value` operations
  - legacy device groups
  - push certificate operations
  - custom config profiles
  - managed app configs
  - scripts
  - script jobs
  - webhook reference

The Admin Center also includes direct entry points into:

- Fleet Audit
- Reports (built-in and Custom Report builder with reusable templates)
- OS Update Rollouts
- Fleet Digest
- App Catalog Manager
- Profile Manager
- Enrollment Manager
- DEP Server Manager
- Push Certificate
- Managed App Configs
- Scripts & Jobs
- Assignment Group Manager
- Create Device
- Full API Explorer
- Custom Declarations
- Custom Attributes
- Webhooks Guide
- Device Action History
- Account Logs

### 23. API Explorer

The generic API explorer provides:

- a built-in catalog based on `SimpleMDM API v1.55`
- searchable endpoint discovery
- endpoint detail pages
- parameter editors
- request-body editors
- form-encoded request helpers
- live resource pickers so operators can choose existing IDs by name
- runnable endpoints where the app has enough metadata to execute them
- documentation-only entries for endpoints that are cataloged but not directly runnable
- copy-as-curl button that generates a ready-to-paste curl command for the current endpoint, method, parameters, and body

The copy-as-curl feature uses the active API key to populate the Authorization header, the resolved path including any parameter values, and the current request body. The button label changes to "Copied!" for two seconds after use.

## Settings, Diagnostics, And Operator Controls

The settings area is mature and covers both connection management and operational tuning.

Current settings coverage includes:

- backend mode selection
- SimpleMDM API key entry — verified against `GET /account` before it is saved; a rejected key shows an inline error and nothing is stored. A link to the SimpleMDM admin console (Settings > API) sits under the field
- optional MunkiReport base URL
- optional MunkiReport auth header name and value
- optional MunkiReport cookie
- configurable module path prefix
- configurable action names for lock, wipe, and sync
- dashboard-widget visibility control, grouped by source (SimpleMDM API vs MunkiReport Module) — new widget cases (MCP Findings, Findings Timeline, Top Devices by Findings) are default-enabled for fresh installs only; existing installs with a saved widget selection must enable them manually
- dashboard Action Items visibility control
- optional Compact Dashboard Layout control
- auto-hide control for the `Unenrolled` KPI when the count is zero
- sync-capability visibility
- sync history visibility and clearing
- cache freshness reporting
- cache TTL overrides
  - device snapshot
  - primary dashboard resources
  - apps catalog
  - custom declarations
  - custom configuration profiles
- bundle version and build visibility
- debug logging toggle for full fleet sync pagination
- `Show Device Secrets` toggle — sends `show_secrets=true` on Devices API requests; requires the `Device Secrets` API key permission
- `Clear Saved Connection` — removes the API key and MunkiReport secrets, returning to the welcome screen
- `Reset App` — factory reset: clears every key and saved account, the SwiftData cache (devices, resources, snapshots, smart groups, sync history), sample data mode, and every preference
- `Leave Sample Data Mode` — shown at the top of Server & API while sample data mode is on

Account-level and operational settings:

- `Account` — view and edit account details, push cert info, ABM status
- `Saved Accounts` — save the current connection, switch accounts, delete saved profiles
- `Assistant` — choose among the 7 AI engines, store per-provider API keys/tokens (Keychain), load available model lists from each provider, configure Ollama URL and send-all-tools toggle, and opt into approval-gated `Allow write actions`
- `Fleet Digest` — enable/pause daily or weekly digests, scope to whole fleet or an assignment group, choose change categories (including OS rollout follow-ups), opt into local notifications and on-demand AI narrative, or run `Compare now`
- `Acknowledgements` — open-source licenses for bundled components (`llama.cpp`, `Qwen3`)

Two settings-adjacent informational screens also exist for hybrid deployments:

- `Supplemental Enrichment (A)` — live detection-oriented view for module-backed enrichment sources when available
- `Client Reporter Ingestion (B)` — explanatory and guidance-oriented screen for client-reporter concepts

## API Permission Model

The app can still be useful with a mostly read-only API key, but many write flows require the matching SimpleMDM permission domain.

The code explicitly models these permission domains:

- `Devices: write`
- `Assignment Groups: write`
- `Installed Apps: write`
- `Profiles: write`
- `Apps: write`
- `Managed App Configs: write`

The `Show Device Secrets` toggle separately needs the `Device Secrets` permission on the API key; it is not a modeled write domain.

Current permission behavior includes:

- disabling actions after observed `401` or `403` failures
- surfacing missing permission requirements in the UI
- avoiding raw backend error dumps when the permission issue is already understood

## Performance Characteristics

The current codebase includes several non-trivial performance and reliability optimizations:

- paginated fleet loading
- background continuation after the first page
- reuse of cached launch snapshots — dashboard and device list appear at ~160ms on warm launch
- recovery from incomplete earlier pagination runs
- per-family resource TTLs
- deferred secondary resource loading
- per-device lazy detail hydration
- reduced repeated recomputation for installed-app joins
- request throttling through a cancellation-safe concurrency limiter
- refresh banners rather than hard UI resets during live reloads
- sync-history retention capped to the most recent 100 syncs per host
- `@Observable` granular invalidation — `SimpleMDMService` uses `@Observable` so only views that read a specific property re-render when it changes, eliminating the cascading full-view invalidation that `ObservableObject` caused on every state update
- inline device list hydration before revalidation starts, so the device list is always populated alongside the dashboard snapshot rather than waiting for background work to free the main actor

The app also distinguishes between:

- `Full Fleet Snapshot` — a fully completed cached fleet snapshot
- `Incremental Snapshot Recovery` — a partial previously persisted snapshot that can still render immediately while background refresh continues

This is useful in large fleets because the user does not have to wait for a full cold sync every time the app launches.

## How Data Flows Through The App

This app has two distinct data paths:

- `Direct SimpleMDM` — the primary operational path used for fleet inventory, device detail, resources, and write actions
- `Optional MunkiReport enrichment` — a secondary read-only enrichment path used to add supplemental dashboard and device-context data when available

In normal operation with hybrid mode enabled, both paths run in parallel:

- SimpleMDM provides the core truth
- MunkiReport adds extra context where the module has data

### Core Direct Data Path

The direct SimpleMDM path is responsible for:

- loading the device list
- loading resource catalogs:
  - device groups
  - assignment groups
  - profiles
  - custom configuration profiles
  - apps
  - custom attributes
  - custom declarations
  - scripts
  - enrollments
  - DEP servers
  - script jobs
  - push certificate
- loading per-device detail
- loading per-device subresources
- loading account-level logs
- executing all direct write operations

The app configures a shared service layer at startup. That layer owns:

- current live device state
- dashboard snapshot state
- cached resource catalogs
- per-device detail state
- per-device subresource state
- per-device custom attribute values
- installed-app derived state
- account info state
- account log state
- dashboard/module enrichment state
- refresh banners
- sync and freshness reporting

### Optional Module Enrichment Path

When hybrid mode is configured, the same service also sends authenticated GET requests to the MunkiReport `simplemdm` module for:

- sync telemetry
- command-status summaries
- compliance summaries
- assignment-group stats
- resource-type stats
- OS-security summaries
- supplemental status
- supplemental overview
- AppleCare summaries
- device connected-resource context

The key rule:

- direct SimpleMDM data remains authoritative
- module data is layered on top only where the app has dedicated enrichment surfaces for it

## Startup, Sync, Cache, And Snapshot Lifecycle

### Launch Sequence

At a high level, the startup flow is:

1. The app creates the SwiftData container.
2. The app loads saved configuration from user defaults and keychain.
3. The shared service layer is created and attached to the app environment.
4. The app decides whether to show the setup screen or the main tab UI.
5. The current settings are applied to the service layer.
6. The app waits briefly so the first frame can render cleanly.
7. `ensureInitialLoad()` begins the initial data process.
8. Deferred dashboard resources are scheduled after launch.

The launch path is intentionally split so the UI can render quickly before more expensive cache hydration and network work begins.

### What Happens During Initial Load

During initial load, the service minimizes time-to-first-usable-screen:

1. Check whether the current connection is configured.
2. Check whether a cached launch snapshot exists for the current configuration fingerprint.
3. Publish any cached snapshot immediately, whether it is fresh, stale or partial. If it is fresh and complete, device paging is skipped and only resources and module data revalidate.
4. Otherwise start or resume live SimpleMDM device loading. Device paging, primary dashboard resources and module enrichment run in parallel, not one after another.
5. Publish the first useful device page as soon as possible.
6. Continue remaining device pagination in the background.
7. Load primary dashboard resources.
8. Load optional module enrichment routes if hybrid mode is enabled.
9. Load deferred lower-priority dashboard resources shortly after launch.

This is why the user can sometimes see cached data first, then a refresh banner, then more complete live data as background work finishes.

### Device Sync Strategy

The app does not have an upstream incremental token from SimpleMDM, so the direct sync strategy is based on:

- full-resource fetch fallback
- paginated device retrieval
- selective cache reuse
- targeted revalidation using TTLs and cached timestamps

That produces three practical sync modes in the UI:

- `Full Fleet Snapshot` — the cached default fleet snapshot completed successfully
- `Incremental Snapshot Recovery` — cached data exists but the last session ended before full pagination completed
- `Incremental Query Paging` — active server-filtered device queries are loading page by page

### Per-Device List Freshness And Background Refresh

Installed apps, installed profiles and local users are separate lists per device, so each needs its own request. They are not part of the device sync.

- **Reuse window.** A list read less than 24 hours ago is reused by the Assistant, custom reports and the per-device lookups. Older or never-read lists are read first, up to 100 devices per request and 600 per question.
- **Background refresh.** After each sync ends, the 30 enrolled devices whose installed apps and profiles were read longest ago (or never) are re-read in the background, about 2 requests each. Devices read in the last hour are skipped, so frequent syncs do not re-read the same ones. When it finishes, the Assistant rebuilds its snapshot. Users stay on-demand. A fleet of about 460 devices is fully refreshed after about 15 syncs, oldest first.
- **Forcing a read.** Ask the Assistant to refresh, or it passes `refresh=yes` to `get_app_coverage`, `load_device_lists`, `get_devices_missing_profile` or `get_device_user_count_outliers`. That re-reads lists even when they are under a day old, skipping only those read in the last 5 minutes.
- **Saying how old.** Answers built from these lists carry `listsAgeHours` (oldest and newest) and, when the oldest is an hour or more old, a note that recent installs or removals may be missing.

### Snapshots

The app uses launch snapshots so the dashboard and device list can become useful immediately after launch.

Snapshot behavior:

1. A default-query device snapshot is persisted locally.
2. Snapshot freshness is evaluated using the configured TTL.
3. If the snapshot is still considered fresh, it is shown immediately.
4. If it is stale or incomplete, it may still be reused as a recovery baseline while live pagination continues.
5. As fresh device pages arrive, the in-memory device set and dashboard snapshot are updated.

The snapshot model is not just a screenshot of the UI. It is a persisted fleet-data payload the app can decode back into live device models.

### Resource Cache Lifecycle

The app caches non-device resource families separately. Each family has its own TTL, cache timestamp, and freshness check. This lets the app avoid reloading every resource family on every launch while still allowing operators to tune cache aggressiveness in Settings.

### Deferred Resource Loading

Some resources are intentionally deferred until after the initial device/dashboard content appears so the first useful dashboard renders faster and less critical resource catalogs can catch up shortly afterward.

### Sync Tracking And Finalization

The app tracks sync sessions in a dedicated sync tracker. Tracked read activity is categorized into device requests, resource requests, module requests, and other requests.

When a sync session goes idle, it is finalized into a summary that records:

- duration
- device count
- request count
- request category counts
- error count
- last error
- host
- source (for example Startup, Startup Incremental, Foreground, Manual or Background)

Recent summaries are stored locally and surfaced in Settings and dashboard sync-health views.

## Works With SimpleMDM-MunkiReport And SimpleMDM-MCP

ReportSimpleMDM is one of three companion projects. Each works on its own; together they share one data path, with the MunkiReport module in the middle.

| Project | What it is | Talks to |
|---|---|---|
| [ReportSimpleMDM](https://github.com/hov172/Report-SimpleMDM) (this app) | Native macOS / iOS / iPadOS client | SimpleMDM API directly; optionally the MunkiReport module (dashboard reads; with write actions on, the assistant can also push findings or request a module sync, only after you approve) |
| [SimpleMDM-MunkiReport](https://github.com/hov172/SimpleMDM-MunkiReport) | A MunkiReport module that syncs SimpleMDM data into MunkiReport and exposes `/module/simplemdm/...` routes | SimpleMDM API (its own sync); serves the app and the MCP |
| [SimpleMDM-MCP](https://github.com/hov172/SimpleMDM-MCP) | An MCP server that lets Claude or any MCP client query and act on SimpleMDM in natural language | SimpleMDM API directly; optionally the MunkiReport module (reads data, writes findings) |

How the pieces connect:

```
SimpleMDM API
   |            \
   |             \ (module sync)
   v              v
ReportSimpleMDM   SimpleMDM-MunkiReport module  <--push findings--  SimpleMDM-MCP
   |                 ^   |                                             ^
   |                 |   |                                             |
   +----reads--------+   +------------------reads-----------------------+
```

- **ReportSimpleMDM and the MunkiReport module.** Switch `Settings > Server & API > Backend Mode` to `SimpleMDM + MunkiReport Module`, enter the MunkiReport base URL, and authenticate with the `X-SIMPLEMDM-API-KEY` header set to the same SimpleMDM API key the module stores. The app then enriches the dashboard and device detail with module data. Full steps are in [MunkiReport SimpleMDM Module](#munkireport-simplemdm-module) below, and the server-side view is in the [module README](https://github.com/hov172/SimpleMDM-MunkiReport#connect-reportsimplemdm).
- **SimpleMDM-MCP and the MunkiReport module.** In the MCP server's environment set `MUNKIREPORT_BASE_URL`, `MUNKIREPORT_AUTH_HEADER_NAME=X-SIMPLEMDM-API-KEY`, and `MUNKIREPORT_AUTH_HEADER_VALUE` to that same API key. The MCP can then read module data (`get_munkireport_*` tools) and publish audit results into the module's findings channel, either on demand with `push_munkireport_findings` or automatically with `MUNKIREPORT_ENABLED=true`. Details are in the [module README](https://github.com/hov172/SimpleMDM-MunkiReport#connect-simplemdm-mcp-natural-language-queries) and the MCP's [findings middleware doc](https://github.com/hov172/SimpleMDM-MCP/blob/main/docs/findings-middleware.md).
- **ReportSimpleMDM and SimpleMDM-MCP.** There is no direct connection between the app and the MCP server. They meet through the module: findings the MCP publishes show up in the app's **MunkiReport Insights** dashboard section (MCP Findings, Findings Timeline, Top Devices by Findings) and in each device's detail view. If MunkiReport is not configured in the app, nothing from the MCP is shown.

Minimum setup for the full loop:

1. Install and sync the SimpleMDM-MunkiReport module on your MunkiReport server.
2. Point the MCP server at that MunkiReport instance with the three `MUNKIREPORT_*` variables above and run an audit tool or enable auto-publish.
3. In ReportSimpleMDM, enable the MunkiReport backend mode with the same base URL and API key.
4. One API key is shared by all three. If you rotate it in SimpleMDM, update the module, the MCP environment, and the app together.

## MunkiReport SimpleMDM Module

### Connecting And Setup

If you want supplemental MunkiReport enrichment, use `SimpleMDM + MunkiReport Module` in `Settings > Server & API`. The server-side view of this setup (module requirements, curl verification, troubleshooting) is documented in the [SimpleMDM-MunkiReport README's "Connect ReportSimpleMDM" section](https://github.com/hov172/SimpleMDM-MunkiReport#connect-reportsimplemdm).

Step by step:

1. Open the app and go to `Settings > Server & API`.
2. Change `Backend Mode` to `SimpleMDM + MunkiReport Module`.
3. Enter your normal `SimpleMDM API Key`.
4. In `MunkiReport Server Address`, enter the MunkiReport site root.
   Example for rewrite-enabled routing: `https://munkireport.example.com`
   Example for non-rewrite routing: `https://munkireport.example.com/index.php?`
   The address must use `https://`. The module requests carry your API key, so the app does not load MunkiReport data over plain `http://` (except from `localhost`).
5. Leave `Module Path Prefix` set to `/module/simplemdm` unless your MunkiReport deployment is intentionally customized.
6. Choose one MunkiReport authentication method.
   Sync-token auth (recommended, module `f8dd079` or later): `Auth Header Name` is fixed to `X-SIMPLEMDM-API-KEY` and `Auth Header Value` can stay blank — the app sends your SimpleMDM API key automatically, and the module accepts it on its read-only dashboard routes. No auth header-name configuration is needed for this path.
   Header-based auth: keep the fixed `X-SIMPLEMDM-API-KEY` header name and set `Auth Header Value` to whatever your MunkiReport deployment expects.
   Cookie-based auth: leave the auth-header fields blank and paste the full cookie value into `Cookie Header`.
7. Save the configuration.
8. Return to the dashboard or settings screens and let the app refresh.
9. Confirm the direct SimpleMDM connection still works first. Devices should load even if MunkiReport enrichment is unavailable.
10. Confirm module enrichment is working. `Settings > Supplemental Enrichment (A)` should show detected-source status instead of the generic unavailable message. `Settings` should show `Module Data: Available` once module telemetry or supplemental status is loaded.

Quickest safe default:

- `MunkiReport Server Address`: your MunkiReport root
- `Module Path Prefix`: `/module/simplemdm`
- `Auth Header Name`: fixed to `X-SIMPLEMDM-API-KEY` (sync-token auth requires module `f8dd079`+)
- `Auth Header Value`: blank (the app substitutes your SimpleMDM API key)
- `Cookie Header`: blank unless you are authenticating with a MunkiReport session cookie

## Quickstart

1. Build and run the app on macOS, iOS, iPadOS, or visionOS.
2. On first launch, enter your SimpleMDM API key when prompted, or tap `Try with sample data` to explore every screen with a fictional tenant first.
3. The app verifies the key, saves it to the keychain, and loads the fleet.
4. Use the `Devices` tab to browse and filter your fleet.
5. Tap any device to open its detail screen.
6. Use the `Admin` tab for management operations.
7. Use `Settings` to tune connection, cache, and display preferences.

To add a second SimpleMDM account:

1. Go to `Settings > Saved Accounts`.
2. Enter a display name and tap Save as Account.
3. Change the API key in `Settings > Server & API` to the new account.
4. Return to `Settings > Saved Accounts` and save again with a different name.
5. Tap either account row to switch between them instantly.

## Using The Fleet Assistant And Automation

Everything in this section was added in 2.0.0. The reference table of engines, limits, and the full tool registry lives under [Fleet assistant engines](#fleet-assistant-engines); this section is the hands-on walkthrough.

### Step 1: Pick An Engine

Open `Settings > Assistant`. The engine picker lists seven options. Pick the first one that fits:

| You want | Choose | Setup |
|---|---|---|
| No setup, nothing leaves the device | **Apple Intelligence (on device)** | Requires macOS 26 / iOS 26 with Apple Intelligence turned on in System Settings. Greyed out otherwise. |
| Works offline on older OS versions | **Bundled model (on device)** | Nothing to configure. Qwen3 4B ships inside the app (about 2.5 GB). Apple Silicon Mac, Intel Mac with 16 GB, or an iPhone/iPad with 8 GB. First message loads the model; it unloads when you leave the chat. |
| Your own LLM server | **Ollama (your own server)** | Install [Ollama](https://ollama.com), run `ollama pull llama3.1` (or `qwen3`, any tool-capable model), then enter the server address (default `http://localhost:11434`) and the model name. On an iPhone, point it at your Mac's LAN address. Tap `Load models` to pick from what the server has. |
| Best answers, you have an API key | **Claude**, **OpenRouter**, **GitHub Copilot Models**, or **OpenAI / Codex** | Paste the key or token into the labelled field on that engine's card. The eye toggle shows it while you check it. Tap `Load models` to fetch the provider's catalog and pick one, or type a model id. |

Keys and tokens go into the Keychain, one entry per provider, and are sent only to that provider's endpoint. Where to get them:

- **Claude**: an Anthropic API key from `console.anthropic.com`.
- **OpenRouter**: a key from `openrouter.ai/keys`; use any catalog model that supports tool calling.
- **GitHub Copilot Models**: a GitHub personal access token with the `models` permission (included with a Copilot subscription).
- **OpenAI / Codex**: an OpenAI API key from `platform.openai.com`.

The first time you send a message through a cloud engine, a privacy sheet explains what is sent (your question, the fleet brief, and the results of any tools the model calls) and must be accepted once. On-device engines and Ollama never show it. See [docs/privacy/cloud-assistant.md](docs/privacy/cloud-assistant.md).

#### Set up a cloud engine, step by step

1. Open `Settings > Assistant`. Each cloud provider has its own card: Claude, then OpenRouter, GitHub Copilot Models and OpenAI / Codex.
2. Create a key or token at the provider. Each card links to the right page (`Get an API key`, or `Create a token` for GitHub):

| Provider | Create it at | Field on the card | Default model |
|---|---|---|---|
| Claude | `console.anthropic.com/settings/keys` | `API Key` (`sk-ant-…`) | Claude Sonnet 5.5. The `Model` picker also offers Claude Haiku 5.5 (fastest) and Claude Opus 5.5 (strongest). |
| OpenRouter | `openrouter.ai/keys` | `API Key` (`sk-or-…`) | `anthropic/claude-sonnet-4.5` |
| GitHub Copilot Models | `github.com/settings/personal-access-tokens`, with the `models` permission | `Personal Access Token` (`github_pat_…` or `ghp_…`) | `openai/gpt-4.1` |
| OpenAI / Codex | `platform.openai.com/api-keys` | `API Key` (`sk-…`) | `gpt-4.1` |

3. Paste it into the field. It is stored in the Keychain and sent only to that provider's endpoint. To change a key, paste the new one over the old one.
4. For OpenRouter, GitHub and OpenAI, tap `Load models` and pick one, or type a model id. The model must support tool calling, because the assistant answers by calling tools. Claude uses its `Model` picker instead.
5. Choose that engine in the engine picker on the same screen.
6. Open the `Assistant` tab and ask a question. Accept the one-time privacy sheet. A cloud answer is labelled `Sent to <Provider>` with its input, output and cached token counts, which confirms the cloud engine answered.

You are billed by the provider on your own account; the app's developer never sees your key, prompts or answers.

### Step 2: Ask Something

Open the `Assistant` tab. Every engine reads the same local cache that the rest of the app uses, so sync first if the data looks stale; the Assistant tab and the banner shown on the other tabs both offer **Sync now**. Fleet-wide app, profile and user questions read any missing per-device lists from SimpleMDM before answering (the status line shows progress), so the first such question on a large fleet takes longer than the next.

#### Common questions to ask the Assistant

Use your own group, app, or profile name in these examples. For a question about one Mac, include its serial number so similarly named devices are easier to distinguish.

| When you want to… | Ask the Assistant |
| --- | --- |
| Review fleet changes | “Show the latest fleet digest.” |
| Find devices that stopped checking in | “Which Macs have not checked in for 30 days? Show serial number and last seen.” |
| Look up a help desk device | “For the Mac with serial SN12345, what are its model, OS version, and last check-in?” |
| Check group membership | “Which assignment groups is the Mac with serial SN12345 in?” |
| Compare OS versions | “How many devices are on each OS version? Show a chart.” |
| Track an update rollout | “Which OS update rollouts are behind their deadline?” |
| Triage security findings | “Run a fleet security audit and summarize the critical findings.” |
| Check encryption | “Which Macs in the Marketing group have FileVault off?” |
| Check a certificate deadline | “When does our push certificate expire?” |
| Verify software deployment | “Which Macs in the K2 assignment group are missing KeyAccess?” |
| Find a missing profile | “Which Macs are missing the Campus Wi-Fi profile?” |
| Review software by device | “Create an installed apps report for the Marketing group.” |
| Review local accounts | “Create a report listing local users on each Mac in the Sales group.” |
| Share an inventory | “Generate an inventory report for the Sales group as Excel.” |
| Prepare a remediation list | “Create a PDF of Macs without FileVault, grouped by model, with serial number and OS version.” |
| Review previous actions | “Show the Assistant write audit log.” |

#### Common custom report requests

| Question you need to answer | Prompt to copy |
| --- | --- |
| Which Macs should we update first? | “Create a report of Macs sorted by the oldest OS, first 5. Include device name, serial number, and OS version.” |
| Which iPads are missing our Wi-Fi profile? | “Export a spreadsheet of iPads missing the Campus Wi-Fi profile. Include device name and serial number.” |
| Who has local admin access? | “Create a report listing local administrator accounts on each Mac.” |
| What software is installed in Engineering? | “Export a CSV of installed apps on devices in the Engineering assignment group.” |
| Which assignment groups manage the most devices? | “Create a report of assignment groups with their device counts, largest first.” |
| Which models have the least disk space available on average? | “Make a report of average free storage by model, lowest first.” |
| How does OS update status vary across platforms? | “Create a report counting devices by platform and OS status.” |
| Which iPhones need a supervision review? | “Create a PDF of unsupervised iPhones with device name, serial number, and last seen.” |

For a device list you plan to act on, ask for **serial number** so you can identify Macs with similar names. For a count, say what each row should represent. “Count Macs by model” gives a different result from “List Macs with their model and serial number.”

“Which Macs are missing KeyAccess, grouped by assignment group?” searches across groups and organizes the results. “Which Macs in the K2 assignment group are missing KeyAccess?” limits the search to K2 members. Before following up on a missing app or profile, check **Asked for** and **Coverage** in the attachment to see which devices and inventory the report considered.

What you get back:

- **Tables** for lists of more than a few devices, scrollable sideways on iPhone with a fullscreen expand button.
- **Charts** (bar, line, pie) when counts are compared. Tap or drag on a chart to read values; tap the expand button for fullscreen.
- **Report attachments** when you ask for a report. Each run produces PDF, Markdown, CSV, Word, Excel, and JSON; the share button on the attachment picks the format you named.
- **Custom reports from plain text.** Name columns (`serial`, `model`, `OS version`, `last seen`, `FileVault`, `firewall`, `supervised`, `assignment groups` and more), filters (`without FileVault`, `not seen in 30 days`, `in the Sales group`), or a breakdown (`by model`, `per assignment group`) and the app builds that report directly, with no model involved. The reply lists what it understood and previews the first rows of each table. Installed apps, profiles, and users are listed under one heading per device. A plain `inventory report` still runs the built-in Inventory report. Ask for a PDF of any slice ("a PDF of the Macs missing KeyAccess"): every report is also saved as Word and Excel.
- **What a custom report can hold.** Rows of devices, installed apps, profiles, local users, logs, assignment groups, catalog apps and profiles, DEP devices, scripts and declarations; several tables in one report; counts and cross-tabs (`by model and OS`); totals and statistics (`average storage free`, `max CVEs behind`) and percent of the whole; sort and limit (`10 oldest OS`); dates such as `last seen older than 30d` or `6 months ago`; version-aware compares (`15.10` is newer than `15.2`); and scopes by assignment group, device group, serials or last N days. Every report starts with an "Asked for" block (scope, conditions in plain words, sort and limit) and "Data as of", then coverage and any unmatched names. A report that must read installed lists from more than 150 devices asks you to confirm first.
- **Vague report requests** go to the model, which builds the report with the `build_custom_report` tool. The bundled on-device model is constrained to call a report tool for such a request, and may set the source, sort, limit, measures and percent of that report. If a reply to a report request ends with no report attached, a note says so.
- **Model switch**: the chat menu's Model item changes the engine (and the Claude model) without leaving the chat; cloud engines still show the cloud notice first.
- **Chat history** is kept per account, with its report attachments, and is cleared with the account. Each chat bubble has a menu to share that message or delete it from the history.
- **Write audit trail**: every assistant action you approve or cancel is saved per account and survives restarts, clearing the chat, and deleting a bubble. Ask for the write audit log.
- **Cloud engines get a redacted copy of fleet configuration**: passwords, tokens, keys, and certificate data in profiles, declarations, scripts, managed app configs, script output, and logs are replaced before they are sent. The filter matches secret-looking key names and well-known token shapes (private key blocks, JWTs, Bearer credentials, common provider token prefixes), so a secret with neither can still be sent. On-device engines see the full content.
- **A footer** on every answer naming the engine, the token count, and, for cloud engines, that the request was sent to that provider.

The side panel (`Fleet brief` on Mac and iPad) shows the compact fleet summary the model sees on every turn.

#### Example: K2 assignment group and KeyAccess installation

A Mac can belong to the K2 assignment group while missing KeyAccess. It can also have KeyAccess installed outside that group.

| Ask the Assistant | What the report checks |
| --- | --- |
| “Is KeyAccess installed on the Mac with serial number SN12345? Show the matching app name.” | Installed apps on that Mac, regardless of its assignment groups. Replace SN12345 with the device’s serial number. |
| “Which devices across the entire fleet have KeyAccess installed? Include device name, serial number, and assignment groups.” | Installed apps across all platforms and groups, including ungrouped devices. Assignment groups are a display column. |
| “Which Macs are in the K2 assignment group?” | Recorded membership in K2. |
| “Which Macs are missing KeyAccess?” | Installed-app inventory across the fleet. |
| “Which Macs in the K2 assignment group are missing KeyAccess?” | K2 membership and missing KeyAccess on the same Mac. |

A Mac can hold two copies of an app at once, for example KeyAccess 7.8 beside 8.2. A device counts once. “How many Macs have KeyAccess version 8 or higher?” reports `meeting` (some copy is version 8 or higher), `fullyOn` (no older copy remains) and `alsoOlder` (meets it but still has an older copy). Reports whose sections list apps, profiles or users have one row per installed copy and say “N rows on M devices” when a device has more than one row.

Check **Asked for** at the top of the report to confirm its scope and filters. **Coverage** shows how many devices had a recent app inventory. A Mac with an unread or stale inventory is excluded from the missing-app results.

If you ask “Which computers are not running K2 or KeyAccess?”, the Assistant treats both names as software and checks installed-app inventory. That inventory cannot show whether a process is currently running.

### Step 3: Let It Make Changes (Optional)

The assistant supports live reads and approval-gated writes for the published SimpleMDM v1.55 routes. Ask for API coverage to list the live read paths. Script jobs can target Macs by device ID, assignment group, or legacy device group, and can save their output to a custom attribute. For enterprise app uploads and replacements, choose the IPA or flat PKG on the approval card. SimpleMDM reports job completion separately from accepting the request.

To compare route registrations with the current public reference, download the [SimpleMDM API reference](https://api.simplemdm.com/v1) as HTML and run `python3 scripts/check_simplemdm_api_coverage.py reference.html`. This checks HTTP methods and paths. Account permissions, device eligibility, and Apple services determine whether a live operation succeeds.

Write tools are off by default. Turn on `Settings > Assistant > Allow write actions` to enable them. Even then nothing runs on its own:

1. Ask for the change, for example `move SN12345 to the Finance group` or `push the Wi-Fi profile to the Sales group`.
2. The assistant replies with an **approval card** showing exactly what will be sent to SimpleMDM.
3. Tap **Approve** to run it, or dismiss it. Destructive actions (wipe, unenroll, delete, clear or rotate passwords) need an extra "I understand this cannot be undone" toggle before Approve. Lock does not.
4. Removing a profile from a group shows a **Preview removal** button on the card first, which opens the Profile removal preview, so you can see which devices would lose it.
5. Restart and Disable Activation Lock requests record a receipt in **Device Action History** before they are sent.

Write cards respect your API key's permissions. If SimpleMDM refuses a path with 401 or 403, the assistant remembers it and refuses later proposals on that path with the reason.

### Step 4: Schedule A Fleet Digest

A digest compares two complete syncs and reports what changed: devices added or removed, OS and posture changes, new and resolved audit findings, expiring push and DEP credentials, and OS rollout deadlines.

1. Open `Settings > Fleet Digest` and turn on `Fleet digest`.
2. Choose `Cadence` (daily or weekly) and `Scope` (whole fleet or one assignment group).
3. Tick the change categories you care about.
4. Turn on `Notify when there are changes`. The app asks for notification permission at that moment, not at launch. `Also notify when all clear` sends a quiet "no changes" note.
5. Tap `Compare now` to build the first baseline. From then on the digest runs after each background refresh on iOS and when the app becomes active (on iOS and macOS), at most once per cadence window.

Read digests under `Admin > Fleet Digest`. Each one exports to PDF or CSV. With `AI narrative` on, an `Explain this digest` button runs one tool-free turn on your selected engine over the stored events only; it never runs in the background and cloud engines need the same one-time privacy acceptance.

### Step 5: Track An OS Update Rollout

1. Open `Admin > OS Update Rollouts` and tap `Track rollout`, or start one directly from an OS version or end-of-life finding in a Fleet Audit.
2. Pick the assignment group, the minimum OS version, and a follow-up deadline. The group's membership is frozen at that moment so the target does not drift.
3. Each full sync updates how many devices have reached the target. When the deadline passes, the next Fleet Digest includes a follow-up entry.
4. Export the remaining devices to CSV to chase them.

### Troubleshooting

- **Apple Intelligence is greyed out**: the device or OS does not support it, or it is off in System Settings. Pick the bundled model instead.
- **Bundled model missing** in a source build: run `scripts/fetch_local_model.sh` before building. See [Building the local model engine](#building-the-local-model-engine).
- **Ollama on iPhone cannot connect**: use the Mac's LAN IP, not `localhost`, and start Ollama with `OLLAMA_HOST=0.0.0.0 ollama serve` so it listens beyond loopback.
- **`Load models` fails**: the key is wrong or lacks the models permission (GitHub). The error text names the HTTP status.
- **On-device answers are shallow**: Apple Intelligence and the bundled model see a keyword-routed subset of tools because of their small context window. Ask narrower questions, or turn on `Send all tools` for Ollama models with a large window.
- **A hosted engine picked the wrong tool**: OpenAI, OpenRouter and GitHub Models get tool groups chosen by your question to keep each request near 5,000 tokens instead of 33,000. If an answer used a near-miss tool, rephrase with the thing you want ("security posture of serial X"), or turn on `Send all tools` (Settings, Assistant) to send everything at about six times the input cost.
- **Answer looks stale**: the assistant answers from the cache, and reads from the server only the per-device app, profile and user lists a fleet-wide question needs and the cache lacks (up to 600 devices a question). A banner offers **Sync now** when the cache is old or a sync did not finish; tap it, or pull to refresh on the Devices tab, then ask again.

## Deployment Examples

### Standalone SimpleMDM Client

Use `SimpleMDM API Only` mode. Enter your API key. The full feature set is available without any external dependencies.

### With MunkiReport Enrichment

Use `SimpleMDM + MunkiReport Module` mode. Configure both the SimpleMDM API key and the MunkiReport connection. Dashboard widgets will automatically populate with enrichment data where available.

### Multi-Account (Multiple Orgs)

Use `Settings > Saved Accounts` to register each SimpleMDM API key as a named account. Switch accounts at any time without losing the other connection's configuration.

## Feature To Data Source Mapping

| Feature | Data Source |
|---------|-------------|
| Device inventory | SimpleMDM `GET /devices` |
| Device detail | SimpleMDM `GET /devices/{id}` |
| Device actions | SimpleMDM device action endpoints |
| Custom attributes per device | SimpleMDM `GET /devices/{id}/custom_attribute_values`, `PUT /devices/{id}/custom_attribute_values/{key}` |
| Script jobs | SimpleMDM `GET/POST/DELETE /script_jobs` |
| Job notifications | Local UNUserNotificationCenter after polling `GET /script_jobs/{id}` |
| Assignment groups | SimpleMDM `GET/POST/PATCH/DELETE /assignment_groups` |
| Apps catalog | SimpleMDM `GET/POST/PATCH/DELETE /apps` |
| Munki pkginfo | SimpleMDM `GET/DELETE /apps/{id}/munki_pkginfo` |
| Custom attributes (definitions) | SimpleMDM `GET/POST/PATCH/DELETE /custom_attributes` |
| Account info | SimpleMDM `GET/PATCH /account` |
| Account logs | SimpleMDM `GET /logs` |
| Push certificate | SimpleMDM `GET/PUT /push_certificate` |
| Dashboard enrichment | MunkiReport `simplemdm` module routes |

## Capability Matrix

| Capability | Supported |
|-----------|-----------|
| Device inventory with pagination | Yes |
| Server-side search | Yes |
| Multi-filter client filtering | Yes |
| Smart groups (local saved filters) | Yes |
| Bulk device actions | Yes |
| CSV device export | Yes |
| Device detail (all fields) | Yes |
| Custom attributes per device (view + edit) | Yes |
| Script jobs per device | Yes |
| Script job completion notifications | Yes |
| All core device actions | Yes |
| Send Message (per-device + bulk) | Yes |
| Disable Activation Lock (per-device + bulk) + status | Yes |
| Refresh Cellular Plans (eSIM) | Yes |
| Wipe: Preserve Managed Apps | Yes |
| Lost Mode | Yes |
| Advanced device actions | Yes |
| Assignment group CRUD | Yes |
| Dynamic group filter criteria display | Yes |
| Custom attributes per group | Yes |
| App catalog CRUD | Yes |
| Munki pkginfo view + delete | Yes |
| Custom configuration profile CRUD | Yes |
| Custom declaration CRUD | Yes |
| Custom attribute definitions CRUD | Yes |
| Webhook CRUD | No (SimpleMDM has no webhook API) |
| Enrollment management | Yes |
| DEP server management | Yes |
| Push certificate management | Yes |
| Push cert expiry banner | Yes |
| Scripts CRUD | Yes |
| Script job management | Yes |
| Managed app config CRUD | Yes |
| Account info view + edit | Yes |
| Account-level log browser | Yes |
| Log CSV export | Yes |
| Multi-account support | Yes |
| API Explorer with 55+ endpoints | Yes |
| Copy-as-curl | Yes |
| MunkiReport enrichment (optional) | Yes |
| Offline browsing from cache | Yes |
| HTTP 429 retry with backoff | Yes |
| Permission-aware action UI | Yes |

## Permission Matrix

| Operation | Required Permission |
|-----------|-------------------|
| Browse devices | Devices: read |
| Device actions (lock, wipe, etc.) | Devices: write |
| Browse assignment groups | Assignment Groups: read |
| Manage assignment groups | Assignment Groups: write |
| Manage installed apps | Installed Apps: write |
| Deploy profiles | Profiles: write |
| Manage app catalog | Apps: write |
| Manage app configs | Managed App Configs: write |
| View device secrets (`Show Device Secrets` on) | Device Secrets |

## Endpoint Appendix

The app covers the following SimpleMDM API v1.55 endpoint groups:

- `/account` — GET, PATCH
- `/apps` — GET, POST, PATCH, DELETE
- `/apps/{id}/installs` — GET
- `/apps/{id}/munki_pkginfo` — GET, DELETE
- `/apps/{id}/managed_configs` — GET, POST
- `/apps/{id}/managed_configs/{id}` — DELETE
- `/apps/{id}/managed_configs/push` — POST
- `/assignment_groups` — GET, POST, PATCH, DELETE
- `/assignment_groups/{id}/apps/{id}` — POST, DELETE
- `/assignment_groups/{id}/clone` — POST
- `/assignment_groups/{id}/custom_attribute_values/{key}` — PUT
- `/assignment_groups/{id}/devices/{id}` — POST, DELETE
- `/assignment_groups/{id}/profiles/{id}` — POST, DELETE
- `/assignment_groups/{id}/push_apps` — POST
- `/assignment_groups/{id}/sync_profiles` — POST
- `/assignment_groups/{id}/update_apps` — POST
- `/custom_attributes` — GET, POST, PATCH, DELETE
- `/custom_configuration_profiles` — GET, POST, PATCH, DELETE
- `/custom_configuration_profiles/{id}/download` — GET
- `/custom_declarations` — GET, POST, PATCH, DELETE
- `/custom_declarations/{id}/devices/{id}` — POST, DELETE
- `/custom_declarations/{id}/download` — GET
- `/dep_servers` — GET
- `/dep_servers/{id}/dep_devices` — GET
- `/dep_servers/{id}/dep_devices/{id}` — GET
- `/dep_servers/{id}/sync` — POST
- `/devices` — GET, POST, PATCH, DELETE (`?show_secrets=true` on GET when `Show Device Secrets` is enabled)
- `/devices/{id}/custom_attribute_values` — GET
- `/devices/{id}/custom_attribute_values/{key}` — PUT
- `/devices/{id}/installed_apps` — GET
- `/installed_apps/{id}` — GET, DELETE
- `/installed_apps/{id}/update` — POST
- `/installed_apps/{id}/request_management` — POST
- `/devices/{id}/lost_mode` — POST, DELETE
- `/devices/{id}/lost_mode/play_sound` — POST
- `/devices/{id}/lost_mode/update_location` — POST
- `/devices/{id}/profiles` — GET
- `/devices/{id}/users` — GET
- `/devices/{id}/users/{id}` — DELETE
- `/devices/{id}/*action*` — POST (all device action endpoints)
- `/enrollments` — GET
- `/enrollments/{id}/invitations` — POST
- `/enrollments/{id}` — DELETE
- `/logs` — GET
- `/logs/{id}` — GET
- `/profiles` — GET
- `/profiles/{id}/devices/{id}` — POST, DELETE
- `/profiles/{id}/device_groups/{id}` — POST, DELETE
- `/push_certificate` — GET, PUT
- `/push_certificate/scsr` — GET
- `/script_jobs` — GET, POST, DELETE
- `/script_jobs/{id}` — GET
- `/scripts` — GET, POST, PATCH, DELETE

## Failure Modes And Fallback Behavior

| Scenario | Behavior |
|----------|----------|
| No network on launch | Cached snapshot renders if available; refresh banner shown |
| API key invalid (401) | The request fails with "The API key or module credentials were rejected."; nothing is cleared automatically |
| Permission denied (403) | Specific permission domain disabled; action UI reflects this |
| Rate limited (429) | Service retries with backoff |
| Conflict (409) | Error surfaced inline without crashing state |
| MunkiReport unavailable | App continues normally; module widgets show unavailable state |
| Partial pagination | Incremental snapshot recovery baseline used on next launch |
| Script job watcher timeout | Notification not fired; job still visible in jobs list |

## Known Limitations

- The app does not support uploading binary files (mobileconfig, certificate PEM) through the API Explorer; use the dedicated management views for those operations.
- Account-level log export exports only the pages loaded in the current session. Load More pages before exporting if a complete export is needed.
- Script job completion notifications require the app to remain running (or be resumed via background refresh on iOS) while the job in progress. Notifications will not fire if the app is force-quit before the job completes.
- Dynamic group filter criteria fields (`filter_attribute`, `filter_operator`, `filter_value`) are displayed as returned by the SimpleMDM API. If the API does not include them in the response for a given group, those rows will not appear.

- Installed apps, profiles and users are per-device reads. Lists under 24 hours old are reused, so a change made in the last hours can be missing until the background refresh or a `refresh=yes` read reaches that device. With about 60 requests a minute allowed, re-reading a fleet of about 460 devices takes several minutes.
- The bundled model makes the direct macOS DMG larger than GitHub's 2 GiB per-file limit, so the direct DMG ships as two files. 2.2.4 (Build 35) and 2.2.3 (Build 34) have it; 2.2.2 (Build 33) has none.

## Known Bugs

None currently known. (Fixed in 1.5.5: dashboard count corruption from active search, search result truncation, and spurious error banner.)

## Security And Secrets

All credentials are stored in the system data-protection keychain (`kSecUseDataProtectionKeychain`); unsigned builds fall back to the legacy login keychain:

- SimpleMDM API key — per-account, namespaced by UUID
- MunkiReport auth header value — per-account, namespaced by UUID
- MunkiReport cookie — per-account, namespaced by UUID
- Optional cloud AI provider keys/tokens (Anthropic, OpenRouter, GitHub Models, OpenAI) — per-provider Keychain entries

Device secrets fetched with `show_secrets=true` are held in memory only and excluded from the on-disk device cache.

No secrets are written to UserDefaults, logs, or any file on disk. API keys are redacted in all internal logging. Destructive operations require typed confirmation or explicit confirmation dialogs before execution, and assistant write tools are disabled by default behind an explicit approval card.

See [PRIVACY.md](PRIVACY.md) and [docs/privacy/cloud-assistant.md](docs/privacy/cloud-assistant.md) for the full privacy policy and cloud AI disclosures. The app ships a privacy manifest (`PrivacyInfo.xcprivacy`): no tracking, no collected data, and a single required-reason API entry for UserDefaults (CA92.1); the app declares `ITSAppUsesNonExemptEncryption = NO`.

## Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│                         SwiftUI Views                           │
│  Dashboard │ Devices │ Device Detail │ Admin │ Assistant │ Settings │
└───────────────────────────┬─────────────────────────────────────┘
                            │ @Environment
┌───────────────────────────▼─────────────────────────────────────┐
│                       SimpleMDMService                          │
│  @Observable @MainActor                                         │
│  ┌─────────────────┐  ┌────────────────────────────┐            │
│  │ ResourceCatalog │  │ Observed device/UI state   │            │
│  └─────────────────┘  └────────────────────────────┘            │
│  ┌─────────────────┐  ┌────────────────────────────┐            │
│  │ RequestLimiter  │  │ SyncSessionTracker         │            │
│  └─────────────────┘  └────────────────────────────┘            │
└──────────┬──────────────────────┬───────────────────────────────┘
           │                      │
┌──────────▼──────────┐  ┌────────▼──────────────────┐
│   SimpleMDM API     │  │  MunkiReport Module        │
│   (HTTP Basic Auth) │  │  (optional enrichment)     │
└─────────────────────┘  └───────────────────────────┘
           │
┌──────────▼───────────────────────────────┐
│   On-Device Persistence                  │
│   SwiftData: Devices, Snapshots, Logs    │
│   App Support: Reports, Digests,         │
│                OS Rollouts, Action History│
└──────────────────────────────────────────┘
```

## Troubleshooting Recipes

**Devices not loading**
1. Check `Settings > Server & API` — confirm the API key is entered.
2. Pull to refresh on the device list.
3. Check `Settings > Sync History` for recent error messages.

**Dashboard widgets missing data**
1. In `SimpleMDM + MunkiReport Module` mode, confirm `Settings > Supplemental Enrichment (A)` shows detected sources.
2. In `SimpleMDM API Only` mode, module widgets intentionally do not appear.

**Bulk action did not reach all devices**
1. Individual action errors are logged but do not block other devices in the batch.
2. Check each device's detail screen for a device-level error.

**Push cert banner not disappearing**
1. After renewing the certificate, refresh the resource catalog via the Admin Center push certificate view.
2. The banner recalculates from live `resourceCatalog.pushCertificate` data on each render.

**Script job notification not received**
1. Confirm notification permission was granted. Check system notification settings for the app.
2. The app must be running or resumed within 10 minutes of job creation for the poll loop to complete.

**Saved account not switching**
1. Tap the account row in `Settings > Saved Accounts`.
2. Confirm the confirmation dialog before the switch is applied.

**Cloud engine says "The API key was rejected"**
1. The provider returned 401 or 403. Copy the key into its card in `Settings > Assistant` again and check it was not revoked.
2. GitHub Copilot Models: the token needs the `models` permission and an active Copilot subscription.
3. Tap `Load models` on the card as a quick test. It uses the same key and shows the same message.

**`Load models` shows nothing, or "The server returned no models."**
1. Confirm the key (or, for Ollama, the server address) is filled in. The button is disabled without a key.
2. Ollama: run `ollama list` on the server and check the address is reachable from this device.

**"Could not reach <Provider>"**
1. Check the network, VPN or firewall. The app connects straight to the provider (`api.anthropic.com`, `openrouter.ai`, `models.github.ai`, `api.openai.com`).
2. Ollama on a phone: use your Mac's LAN address and start Ollama with `OLLAMA_HOST=0.0.0.0`.

**"<Provider> returned 429" or another status**
1. The app retries 429 and 5xx responses with backoff before showing an error. A persistent 429 or a quota message means the provider account is out of rate limit or credit. Fix it with the provider.

**The assistant ignores fleet tools or answers without fleet data**
1. The chosen model may not support tool calling. Pick another one from `Load models`.

## Glossary

| Term | Meaning |
|------|---------|
| Assignment Group | A SimpleMDM container grouping devices, apps, and profiles for deployment targeting |
| Custom Attribute | A user-defined metadata field that can be set per device or per assignment group |
| DEP | Device Enrollment Program — Apple's automated enrollment via Apple Business Manager |
| Dynamic Group | An assignment group whose members are automatically computed by SimpleMDM based on a filter rule |
| FileVault | macOS full-disk encryption |
| Lost Mode | A supervised iOS/iPadOS feature that locks the device to a custom message screen |
| Munki Pkginfo | An XML metadata file describing a software package for use with the Munki management system |
| Push Certificate (APNs) | The Apple Push Notification service certificate required for MDM communication |
| Resource Catalog | The app's in-memory collection of all non-device SimpleMDM resources loaded at startup |
| Smart Group | A locally saved device filter bundle stored in SwiftData, not synced to SimpleMDM |
| Webhook | An HTTP endpoint that SimpleMDM notifies when specific MDM events occur |

## Changelog And Release History

Releases 2.1.6 to 2.2.1 are listed on the [Releases page](https://github.com/hov172/Report-SimpleMDM/releases).

### 2.2.4 (Build 35)

- **Fleet questions in code** — totals, filters, combined conditions, lists and version counts for any app, same on every engine.
- **Refresh re-syncs everything** — records plus the apps and profiles of devices that checked in since; data over 12 hours old is re-synced before an answer.
- **No guessed counts** — an answer a model gives without reading your data is retried and then withheld.

### 2.2.3 (Build 34)

- **Crash fix** — per-device lists are stored inside the database instead of as external files (schema version 3); the old cache is dropped on first launch and re-read on demand.

### 2.2.2 (Build 33)

- **Exact version counts** — "how many ... N or higher", "... with no older copy" and "... but still has an older copy" are answered from `get_app_coverage` without a model reading the numbers; other version questions go to the model; Apple Intelligence `name:value` arguments and smaller list pages.

### 2.2.1 (Build 32)

- **Right app counts** — a device with two copies of an app counts once; `get_app_coverage` takes `min_version`, `version`, `status` and `platform` and reports `meeting`, `fullyOn` and `alsoOlder`; an exact app name beats a partial match; `list_app_installs` shows every copy's version; report sections say how many devices their rows are on.
- **Fresher data** — answers report how old the installed lists are, `refresh=yes` re-reads them, and after each sync the 30 oldest per-device lists are re-read in the background.
- **Keyboard suggestions** stay tappable while a reply streams.

### 2.2.0 (Build 31)

- Sync prompts, planned tool groups for hosted engines, the Assistant reads the lists it is missing, per-fleet saved names, and rate-limit waits from `Retry-After` and `X-RateLimit-Reset`.

### 2.1.5 (Build 25)

Run saved workflows from Admin Center or AI chat, review the target device and steps, and inspect results by account.

### 2.1.4 (Build 24)

- **The Assistant's OS summary says what it leaves out** — it counts enrolled devices only, so a reply could present that count as the fleet total. The result now says how many devices are not enrolled and not included.

### 2.1.3 (Build 23)

- **No more fake webhook screens** — SimpleMDM has no webhook API, so the Webhook Manager, its dashboard count and card, the "disabled webhooks" signal and a request that always failed on every sync are gone. Admin Center now has a read-only Webhooks Guide listing the events SimpleMDM documents. The app-only `list_webhooks` assistant tool is removed (224 tools).
- **Switch the Assistant's engine from the chat menu** — the Model item next to Clear chat shows the current engine and model and switches without opening Settings. Cloud engines keep the privacy notice, and nothing can be switched while a reply is streaming or a write action is waiting for your answer.
- **Review fixes** — a 429 cooldown now covers every request; cloud redaction catches a credential under any key; a rollout approval is bound to the device list you saw; a name that matches several items asks for a unique ID; failed report deletions are shown.

### 2.1.2 (Build 22)

- **No more "request failed 429" on a first open** — a request now waits out SimpleMDM's rate limit (up to eight times, honoring Retry-After, never over a minute) with every request held for the wait, instead of failing after three quick tries.
- **The Assistant can do more** — create, update and delete OS update rollouts; save and delete report templates; delete report runs; assign and unassign profiles on device groups; delete Munki pkginfo. Editing an enrollment or a managed app config has no SimpleMDM API, so there is no tool for them.
- **Secrets by shape** — text sent to a cloud model is also redacted by the shape of the value (private key blocks, JWTs, Bearer credentials, well-known token formats), whatever the field is called.

### 2.1.1 (Build 21)

- **Data stays correct** — a failed or cancelled sync keeps the previous data instead of emptying lists; device counts no longer drop during a sync; the dashboard is never replaced by a filtered Devices search; answers that arrive after you switch account are dropped, so one account's fleet is never shown or cached under another; "Recently Seen" and the Assistant refresh after every sync and when you return to the app; "Updated" and "Data as of" show when data was fetched.
- **Profiles, script jobs, new devices** — profile-to-group links are read from the profile record and cover every profile type; a script job's devices show their own status, exit code and output; a created device is explained as awaiting enrollment with its enrollment link; the Inventory report says when assigned profiles cannot be listed.
- **Security** — MunkiReport requests never follow redirects; script source, job output, webhook tokens, logs, MunkiReport output and profile attributes are redacted before they reach a cloud model; a failing automatic refresh retries at most every 5 minutes.
- **Easier to press** — every admin row, tool card and list row takes the tap from anywhere on it and shows an arrow when it opens something; small icon buttons have a 44 pt target; bar chart labels no longer overlap their bars.

### 2.1.1 (Build 20)

- **Security** — accounts no longer share a fleet cache (the first launch re-syncs once); an approved assistant action runs only on the connection it was proposed on; cloud engines get fleet configuration with passwords, tokens, keys, and certificate data redacted; MunkiReport requests require `https://`; deleting an account removes its Keychain items; CSV exports are safe to open in a spreadsheet.
- **Fixed** — Recently Seen no longer shows the same devices: the fleet refreshes when the app returns to the foreground with a stale device list; the Assistant now refreshes its fleet data after every sync; a change request such as running a script is sent once and never retried after a network failure; a refused per-device list no longer counts as "none installed"; the assistant's tool-call limit applies before a tool runs; building a report no longer blocks the interface on a large fleet.
- **Write audit trail** — every assistant action you approve or cancel is saved per account and survives restarts and clearing the chat.
- **Inventory report** — apps and profiles assigned through assignment groups are compared with what is installed; shows when SimpleMDM holds a FileVault recovery key.
- **Chat** — share or delete a single chat message from its menu.

### 2.1.0 (Build 18)

- **Custom reports from plain text** — name columns, filters, a scope, or a breakdown in the Assistant and the app builds that report directly, lists what it understood, and previews the tables. Requests with specifics no longer return the same built-in Inventory report.
- **`build_custom_report` tool** — any engine can build a custom device report from loose field names (214 tools, was 213).
- **Count tables and per-device grouping** — Custom Reports can count devices by a field and list installed apps, profiles, and users under one heading per device.
- **Bundled model is now Qwen3 4B** (about 2.5 GB, was Qwen3 1.7B) and must call a report tool for a report request. **iOS and iPadOS 18.0 are now the minimum**; macOS is unchanged at 14.6.
- **Recently Seen** shows each device's last check-in date and time. Assistant chat history is saved per account.
- **Fixed** — report requests that claimed a report without attaching one, "OS version summary" being run as a report, six build warnings, and slow launch-time cache loading.

### 2.0.0 (Build 17)

- **Fleet Assistant** — `Assistant` tab with 7 AI engines (Apple Intelligence, bundled Qwen3/`llama.cpp`, Ollama, Claude, OpenRouter, GitHub Copilot Models, OpenAI / Codex), 213 tools (126 read/analytics/builder/report/rollout/action-history + 87 approval-gated write tools), native Markdown (`swift-markdown-ui`), interactive Swift Charts with auto-horizontal bars and fullscreen expand, and compact `group_by` breakdowns in `list_devices`.
- **Fleet Audit & Reports** — offline SOFA-backed compliance engine; 6 report types including Custom Reports with reusable templates, PDFKit paginated previews, Compare diffs, and PDF/Markdown/CSV/DOCX/XLSX exports.
- **Fleet Digest** — scheduled daily/weekly fleet change and compliance digests with opt-in local notifications, transactional cursor commits, and optional on-demand AI narrative.
- **OS Update Rollouts** — frozen assignment-group OS rollout tracking with deadline follow-up digests and CSV export.
- **Profile Assignment Preview** — live removal impact previews in Profile Manager, Assignment Group Manager, and assistant approval cards, plus per-device assignment sources and App Restrictions priority.
- **Device Action History** — single-attempt tracked Restart and Disable Activation Lock receipts with read-only evidence refresh, batch results, and CSV export.
- **Data-protection keychain** — migrated secrets to `kSecUseDataProtectionKeychain` to avoid macOS signature-change prompts.
- **Apple Intelligence hardening** — charts attach natively from tools instead of being transcribed by the on-device model; XPC interruptions reset the session and retry once; Markdown HTML-tag normalisation, landscape iPhone bubbles, scrollable tables and charts with fullscreen expand.
- **Settings input chrome** — higher-contrast glass fields with labels, focus rings, and show/hide toggles; Server & API and the welcome screen share the settings card layout.

### 1.8.3 (Build 16)

**Added**
- Sample data mode: `Try with sample data` on the welcome screen runs the whole app against a bundled fictional tenant with no API key. Write actions are refused with a clear message and a banner marks every tab.
- `Reset App` in Server & API returns the app to first-launch state.
- API key is verified against `GET /account` before it is saved; a link to the SimpleMDM admin console sits under the key field.
- Welcome screen always starts on `SimpleMDM API Only`; header text wraps on iPhone.

**App Store readiness**
- Privacy manifest (`PrivacyInfo.xcprivacy`) and `ITSAppUsesNonExemptEncryption = NO`.

### 1.8.2 (Build 15)

**Added**
- Custom declaration detail shows the Payload UUID (used to reference asset declarations) with selectable text.

### 1.8.1 (Build 14)

**Fixes**
- Keychain writes for connection secrets now run on a background serial queue instead of the main thread.

### 1.8.0 (Build 13)

**Device secrets**
- New Show Device Secrets setting sends `show_secrets=true` on Devices API requests (needs the Device Secrets key permission). Device detail gains a masked Device Secrets card covering FileVault recovery keys, firmware and recovery lock passwords, Activation Lock bypass codes, admin passwords, and Lock & Erase PINs. Secrets never reach the on-disk cache.

### 1.7.3 (Build 12)

**API path fixes**
- Send Message now posts to the documented `push_message` endpoint. Device and assignment group custom attribute reads and writes use the documented `custom_attribute_values` paths with `PUT` for sets.

### 1.7.2 (Build 11)

**Dashboard: DEP token visibility**
- The dashboard now shows DEP server token status buckets (valid / expiring soon / expired / missing), adds a conditional token-expiry action item, and surfaces token-expiry fields in DEP server detail.

### 1.7.2 (Build 10)

**Device detail and MCP visibility**
- Device detail now shows a compact MCP findings summary in the Overview tab and a badge in the device header when MunkiReport enrichment is configured. The full findings list is reachable from device detail, but MCP findings are hidden entirely when MunkiReport is not set up.
- The MCP findings list now exposes a direct "Open Device" path when the serial resolves to a SimpleMDM device; unresolved serials continue to show the not-in-SimpleMDM note.
- MunkiReport enrichment now uses the fixed `X-SIMPLEMDM-API-KEY` auth header name. The header name is no longer user-editable in the UI or settings flow.

**Dashboard: MCP Findings widgets**
- **MCP Findings card** — severity totals (danger/warning/info) plus the 5 most recent active findings (severity, category, serial) with a "+N more in MunkiReport" overflow line, fed by the module's token-readable `get_mcp_findings?limit=25` route.
- **Findings Timeline card** — a 30-day New vs Resolved line chart (Swift Charts; New in the warning/orange color, Resolved in mint) fed by `get_mcp_finding_timeline?days=30`, with an empty state ("No findings activity in the last 30 days.") when there's nothing to show.
- **Top Devices by Findings card** — a ranked list (max 10) of devices by weighted active-finding risk (score = 3×danger + 2×warning + 1×info) with per-severity count badges and the score, fed by `top_devices` in `get_mcp_finding_stats`.
- All three render only inside MunkiReport Insights (hybrid-module mode, configured URL, and at least one module route returning data) and use the fixed `X-SIMPLEMDM-API-KEY` auth header when header auth is in use. Servers without the analytics routes (module older than the unreleased v1.3.0 line) or with MCP findings disabled return 404/403, so the affected card silently doesn't render — the rest of the section is unaffected.
- New widget cases are default-enabled for fresh installs only; existing installs with a saved widget selection must enable "MCP Findings", "Findings Timeline", and "Top Devices by Findings" manually in Dashboard Widgets settings.
- Added `McpFindingsTests` (3) and `McpAnalyticsTests` (4) — plain `JSONDecoder` decode tests.

### 1.6.2 (Build 7)

**MunkiReport module connectivity fixed**
- **Dashboard module routes renamed to match the server** — the nine module-backed dashboard reads used `simplemdm/data/*` route strings that never existed in the SimpleMDM MunkiReport module (and double-prefixed the configured `/module/simplemdm` path), so every module-mode dashboard read silently 404'd. They now call the module's real `get_*` endpoints, matching the already-correct `get_device_resources/{serial}` form.
- **Sync telemetry reads the right module** — the sync-health card fetched a nonexistent `inventory/data/sync_health` route; it now uses the simplemdm module's `get_sync_telemetry`.
- **Server counterpart (SimpleMDM-MunkiReport `f8dd079`)** — the module now accepts the app's `X-SIMPLEMDM-API-KEY` header on its ten read-only dashboard routes, so module-mode dashboards work without a MunkiReport browser session; the same module release fixes a memory-exhaustion 500 in `get_device_resources` on large fleets.
- **Resource-type stats decode fixed** — `get_resource_type_stats` rows are keyed by `resource_type` rather than `label`; the shared stats model now accepts either key, clearing the "Decoding failed at Index 0.label" dashboard banner.
- **`Auth Header Name` defaults to `X-SIMPLEMDM-API-KEY`** — empty stored values now reset to the default at launch, so the module connection needs zero auth configuration (the app substitutes the SimpleMDM API key when the header value is blank).
- **Dashboard "MunkiReport Insights" section** — the four module-only widgets (Sync Health, Compliance, Supplemental Overview, AppleCare Coverage) are grouped under a labeled section that renders only when module data is available; dual-source widgets (OS Versions, Assignment Groups, Resource Types) stay in the main grid with a "via MunkiReport" caption when module data feeds them; the Customize sheet groups widgets by source.
- **Action Item drill-downs for MunkiReport findings** — sync API errors open the actual error messages from the last sync run, noncompliant devices open a tappable reason breakdown, "below minimum OS" navigates to a new matching device filter, and command failures show per-device failure events fetched from the module's `get_events` route.
- Direct SimpleMDM API mode is unaffected.

### 1.6.1 (Build 6)

**Custom Configuration Profile API parity**
- **Full create/update parameter parity** — the custom configuration profile editor now sends every parameter the SimpleMDM API supports, closing the gap left in 1.6.0: `auto_renew_scep_based_certificates`, `allowed_platforms[]` (macOS / iOS / iPadOS / tvOS), `minimum_macos_version`, `maximum_macos_version`, and `allowed_macos_architecture` (any / Intel x86 / Apple Silicon arm), alongside the existing scope/attribute/reinstall/declarative flags. Applies to both `POST /custom_configuration_profiles` and `PATCH /custom_configuration_profiles/{id}`.
- **New "Platform Restrictions" editor card** with per-platform toggles, min/max macOS version fields, and an architecture picker; edit mode pre-fills from the existing profile.
- **API-matching validation** — auto-renew SCEP is rejected (and auto-disabled in the UI) when Declarative is on, versions must be dotted-numeric, and maximum must be ≥ minimum (numeric compare, so `14.10 > 14.4`). Added `CustomConfigurationProfileInputTests`.

**Packaging & distribution**
- **Build number now actually reports Build 6** — `Config/Info.plist` had `CFBundleVersion` hardcoded to `3` (so Builds 4/5/6 all shipped as 3); it now uses `$(CURRENT_PROJECT_VERSION)`, matching how the short version uses `$(MARKETING_VERSION)`.
- **App stapled for offline first launch** — the distributed `.app` is notarized and stapled in its own right (not just the DMG), so it passes Gatekeeper offline after being copied out of the DMG. Both app and DMG carry tickets; the release DMG was verified to download, mount, and launch cleanly.

### 1.6.0 (Build 5)

**New device actions (SimpleMDM API parity through v1.55)**
- **Send Message** — per-device message sheet plus a bulk variant (one message to all selected). Supervised iOS-family only. `POST /devices/{id}/push_message`.
- **Disable Activation Lock** — per-device confirmation action plus bulk variant; gated to enrolled, supervised devices with Activation Lock on. `POST /devices/{id}/disable_activation_lock`. Device detail now shows an "Activation Lock" status row.
- **Refresh Cellular Plans** — per-device action with an https-validated eSIM server URL sheet. Enrolled, cellular-capable iOS devices. `POST /devices/{id}/refresh_cellular_plans` (`esim_server_url`).
- **Wipe → Preserve Managed Apps** — new wipe toggle (`preserve_managed_apps`), available only with Return to Service (iOS 26+ / visionOS 26+, DEP + bootstrap token).

**Supporting changes**
- Bulk actions now carry form fields; new availability rules (`supervisedIOSFamily`, `activationLockManageable`, `cellularCapable`) with clear disabled-state messaging; horizontally scrollable bulk action bar; new unit tests for the action kinds, payloads, and availability rules.

**Performance**
- **Fixed a ~26-second main-thread stall at launch on large fleets.** `DateHelper.date(from:)` allocated a fresh `ISO8601DateFormatter` on every call, and the dashboard re-parsed and re-sorted every device by last-seen date on each render (parsing inside the sort comparator, recomputed twice per `body`). On a 449-device account this produced hundreds of thousands of formatter allocations and saturated the main thread for ~26s during startup revalidation. The formatters are now cached and reused, and the Recently Seen list and stale-device count parse each date once per render (added `DateHelperTests`).

> Send Message (`POST /devices/{id}/push_message`, `message` up to 225 characters) and Disable Activation Lock (empty body) are documented in the public SimpleMDM API reference as of 2026-09.

### 1.5.6 (Build 4)

**SwiftData reliability**
- **Schema migration infrastructure** — Added `AppSchemaV1` (`VersionedSchema`) and `AppMigrationPlan` (`SchemaMigrationPlan`). Future model changes now migrate cleanly without destroying cached data on app update.
- **Unique device cache key** — `PersistentDevice.cacheKey` is now `@Attribute(.unique)`, matching the uniqueness enforcement already in place on all other cache-keyed models. Duplicate rows from any upsert edge case are no longer possible.
- **Sync log pruning** — `pruneSyncLogsIfNeeded` now calls `modelContext.save()` after deleting old entries so pruning is durable across app launches.

**Concurrency correctness**
- **Cancellation-safe request limiter** — `RequestLimiter.acquire()` now uses `withTaskCancellationHandler` and a UUID-keyed waiter dictionary. Cancelled tasks cleanly remove themselves from the queue and resume with `CancellationError` instead of leaking a hung continuation.
- **Script job watcher** — `watchScriptJobForCompletion` now propagates `CancellationError` from `Task.sleep` so the poll loop exits immediately on cancellation rather than ignoring it.
- **Modern CPU offloading** — `sortedDevices` and `buildDashboardSnapshot` are now `@concurrent nonisolated` async functions. All four `Task.detached { }.value` sort/snapshot sites are replaced with direct `await` calls, expressing off-actor intent at the declaration rather than every call site.
- **Background decoding** — `decodeInBackground` is now `@concurrent`, removing the nested `Task.detached` wrapper.
- **Removed redundant main-actor hops** — Eliminated two unnecessary `await MainActor.run {}` calls in `DeviceDetailView` that were no-ops (already on the main actor inside a `Task {}` from a `@MainActor` view).

**SwiftUI modernisation**
- **`@Observable` navigation state** — `AppNavigationState` migrated from `ObservableObject`/`@Published`/`@StateObject`/`@EnvironmentObject` to `@Observable @MainActor`. Views now receive per-property change notifications instead of full-view invalidation on any state change. `AppTab` and `DevicePostureFilter` moved to dedicated files.
- **`foregroundStyle` everywhere** — Replaced all deprecated `.foregroundColor()` calls with `.foregroundStyle()` across 38 view files.
- **`clipShape` everywhere** — Replaced all deprecated `.cornerRadius()` calls with `.clipShape(.rect(cornerRadius:))` in `DashboardView`, `DeviceListView`, and `GlassTextField`.
- **`scrollIndicators` modernised** — Replaced deprecated `showsIndicators:` initializer parameter with `.scrollIndicators()` modifier in `DeviceListView` and `MunkiPkginfoView`.
- **Account switcher accessibility** — `onTapGesture` in `AccountSwitcherView` replaced with `Button`, making account rows accessible to VoiceOver and Voice Control.
- **Automatic task cancellation** — `Task {}` inside `DeviceListView.onAppear` for device hydration replaced with `.task {}` modifier so the work is automatically cancelled if the view disappears before it completes.

**Startup diagnostics**
- **Accurate `totalMs` in deferred hydration log** — The original startup timestamp is now threaded through the full deferred-hydration call chain so the "first publish" log line reflects true wall-clock time from app launch rather than always showing 0ms.
- **Named publish sources** — Every device-list publish now carries a descriptive source label in the startup timing log (`sync_page`, `query_page`, `load_more`, `startup_page`, `bg_sync_page`, `bg_sync_complete`) instead of `unspecified`.

**Performance — `@Observable` migration for `SimpleMDMService`**
- **Eliminated 24-second startup revalidation delay** — `SimpleMDMService` migrated from `ObservableObject`/`@Published` (46 properties) to the modern `@Observable` macro. With `ObservableObject`, every property change fires `objectWillChange` across all 30 subscriber views, causing full body re-evaluations of large views (DashboardView is 2598 lines). During startup revalidation, this kept the main actor occupied for up to 24 seconds, blocking the revalidation Task from starting. With `@Observable`, only views that read a specific property re-render when it changes. The `startCachedLaunchRevalidation` Task now starts within 1ms of being queued rather than waiting up to 24 seconds. Startup revalidation on a warm launch dropped from 24.6 seconds to 167ms.
- **Inline device hydration** — Deferred device list hydration now runs inline before revalidation starts, guaranteeing devices are available to the list view immediately at ~160ms alongside the dashboard snapshot rather than waiting for the main actor to become free.

### 1.5.5 (Build 3)

- **Search Match Reason** — When a device matches a search term on a field that isn't visible in the list row (OS version, IP address, IMEI, phone number, assignment group, device group, or custom attribute), a labeled hint (e.g. "Assignment group: Marketing") now appears below the row so the match is always explained.
- **OS Version Filter — Starts With** — The OS Version filter now groups by major.minor (e.g. "14.5") and matches any patch release (14.5.0, 14.5.1, 14.5.2, …), eliminating long duplicate lists of nearly identical versions.
- **Dashboard Snapshot Age** — A subtle "Updated X ago" timestamp now appears below the KPI bar on the dashboard, updated whenever the device list is refreshed or a new snapshot is computed.
- **Dashboard Count Accuracy** — Fixed a bug where typing in the device search box triggered a server-side paged fetch that replaced the full device list with only the first page of results. Dashboard KPI counts (Total Devices, Enrolled, Unenrolled) and Action Item totals now always reflect the complete fleet regardless of active search text.
- **Search Result Completeness** — Text search now runs entirely as a local filter against all loaded devices. Searching "iMac" (or any term) now returns all matches across the full fleet rather than being capped at the first API page (~100 results).
- **Expanded Search Fields** — Device search now matches across name, serial number, model name (including model year and chip, e.g. "M1 2021"), OS version, IP address, IMEI, phone number, assignment group names, device group name, and custom attribute string values.
- **Error Banner Fixed** — Resolved a spurious "The operation couldn't be completed. (ServiceError error 4.)" banner appearing on the dashboard. The error description function now correctly identifies `ServiceError` values that have been bridged through NSError, ensuring user-readable messages are always shown.
- **Snapshot Isolation** — Dashboard snapshot is now protected from corruption when server-side filters (awaiting enrollment, secret custom attributes) are active. Counts shown on the dashboard remain anchored to the last full-population refresh.
- **UI Consistency** — Removed misleading "Server-filtered query" labels and incremental-load warnings that were shown during local-only text searches.

### 1.5.4

- **Reporting Accuracy** — Fixed a critical issue where "shallow" API responses in large fleets caused Assignment Groups and Device Groups to report zero counts for apps, devices, and profile memberships.
- **API Optimization** — Updated service fetches to use the `include` parameter for relationships, ensuring data consistency during high-performance list fetches.
- **Robust Parsing** — Added support for `meta.count` in the resource models, allowing the app to correctly display totals even when the API omits the full list of relationship objects for performance.
- **Device Groups** — Added live device counts to Device Group dashboard rows and management lists, identifying them with a dedicated "Device Group" label.
- **Assignment Group Fallback** — Improved group type detection to correctly categorize groups without a `group_type` attribute as static groups, matching SimpleMDM default behavior.

### 1.5.3

- **Wipe Device** — full SimpleMDM v1.55+ additional parameter support: Preserve cellular data plan, Release Activation Lock (Basic zone, default ON), Disallow Proximity Setup, Return to Service with on-demand WiFi profile picker (iOS 17+/tvOS 18+), and Obliteration behavior (macOS). Advanced options collapsed by default behind a styled DisclosureGroup. Return to Service shows a native pre-submit confirmation alert naming the chosen WiFi profile and the offline-risk consequence before wiping.
- **Assignment Groups** — redesigned list rows with navigation chevrons, Group Type (Static/Dynamic) and Auto Deploy capsule badges, monospaced ID display, and premium AppColors styling throughout. Detail view resource rows (Apps, Profiles, Devices) now show full metadata with tappable chevron navigation to the underlying resource.

### 1.5.2

- device wipe enhancements: preserve data plan, disallow proximity setup, release activation lock, obliteration behavior, and Return-to-Service WiFi profile selection
- full SimpleMDM API v1.55 coverage (100% PRD requirements implemented)
- multi-account support with per-account keychain storage
- bulk device actions (lock, sync, push apps) with multi-select UI
- CSV export for device list
- custom attributes: full CRUD for definitions, inline edit per device, set per assignment group
- script jobs tab in device detail with run-script UI and local completion notifications
- dynamic group filter criteria display in assignment group detail
- group_type (Static/Dynamic) capsule badge in assignment group list
- Munki pkginfo view and delete per app catalog entry
- webhook event type reference
- account management view with edit support
- push certificate expiry banner on dashboard (warning <30 days, critical <7 days)
- dashboard Action Items with per-item visibility settings
- optional Compact Dashboard Layout
- dashboard setting to auto-hide the `Unenrolled` KPI when the count is zero
- account-level log browser with search, pagination, and CSV export
- copy-as-curl in API Explorer

## Validation Checklist

- [x] API key entry and keychain save
- [x] Device list loads and paginates
- [x] Filter by status, OS, posture, group
- [x] Bulk select devices → Lock, Sync, Push Apps, Disable Activation Lock, Send Message
- [x] CSV export of device list
- [x] Device detail opens for enrolled device
- [x] Custom attributes tab shows values and allows save
- [x] Script jobs tab — run script → notification fires on completion
- [x] Device actions: lock, sync, wipe (with confirmation)
- [x] Assignment group list shows Static/Dynamic badge and accurate resource counts
- [x] Device group list shows accurate device counts
- [x] Dynamic group detail shows filter criteria
- [x] Custom attributes per group can be saved
- [x] App catalog → Munki Pkginfo action → XML displayed → delete works
- [x] Dashboard push cert expiry banner appears when cert < 30 days
- [x] Dashboard Action Items panel appears by default and `Customize` opens dashboard settings
- [x] Settings → Dashboard Widgets → Action Item groups can enable/disable individual items
- [x] Settings → Dashboard Widgets → Compact Dashboard Layout can be toggled independently from Action Items
- [x] Settings → Dashboard Widgets → Auto-Hide Unenrolled KPI When Zero hides or shows the zero-count card
- [x] Admin Center → Custom Attributes → create, edit, delete
- [x] Admin Center → Webhooks Guide (read-only event types)
- [x] Admin Center → Account Logs → loads, search works, CSV export
- [x] Settings → Account → shows name, email, ABM status, cert expiry
- [x] Settings → Saved Accounts → save, switch, delete
- [x] API Explorer → endpoint → Copy as curl → clipboard has valid command

## Important Operational Details

- The app never stores secrets outside the system keychain.
- The SimpleMDM API key is transmitted as an HTTP Basic Auth username with an empty password, encoded as Base64 — this is the documented SimpleMDM authentication pattern.
- Wipe and unenroll actions require typed confirmation to prevent accidental execution.
- Sync operations on assignment groups are rate-limited to once every 30 seconds by SimpleMDM; the app surfaces this constraint when the action is triggered too quickly.
- Script job polling runs in a detached background task. The task exits automatically after 10 minutes if the job has not reached a terminal status.
- Multi-account switching resets the entire service state including cached devices, resource catalogs, and per-device detail. The switch triggers a fresh load for the new account.

## Security And Storage

| Data | Storage Location |
|------|-----------------|
| SimpleMDM API key | Data-protection Keychain (per account, UUID-namespaced) |
| MunkiReport auth header value | Data-protection Keychain (per account, UUID-namespaced) |
| MunkiReport cookie | Data-protection Keychain (per account, UUID-namespaced) |
| Optional AI provider API keys/tokens | Data-protection Keychain (per provider) |
| Connection metadata (URLs, mode, names, Ollama URL) | UserDefaults |
| Saved account metadata | UserDefaults (non-sensitive fields only) |
| Active account ID | UserDefaults |
| Cached devices and snapshots | SwiftData on-device store |
| Smart groups | SwiftData on-device store |
| Sync history | SwiftData on-device store |
| Saved reports and custom templates | Application Support (`reports/<account>/`) |
| Fleet digests, OS rollouts, device action receipts | Application Support (`digests/<account>/`) |

## Current Boundaries And Caveats

- Binary file uploads (mobileconfig, certificate PEM, app IPA) are handled only in dedicated management views, not in the API Explorer.
- The app does not support SimpleMDM multi-org accounts natively — each saved account profile corresponds to one SimpleMDM API key.
- Native MunkiReport dashboard/device enrichment is read-only; MunkiReport write routes (such as pushing audit findings) are available only through explicitly enabled, per-action approved Assistant write tools.
- The app does not support VPP (Volume Purchase Program) token management.
- Device log export is available at the account level (Account Logs → CSV) and via the Device Logs Audit report (PDF/Markdown/CSV/DOCX/XLSX).

## Bottom Line

ReportSimpleMDM implements the full SimpleMDM API v1.55 surface across a native SwiftUI app for macOS, iOS, iPadOS, and visionOS. Every PRD-defined requirement is implemented, including multi-account support, bulk operations, custom attribute management, webhook CRUD, script job notifications, dynamic group display, Munki pkginfo, account log browsing, and push certificate expiry monitoring.

The app is production-ready for SimpleMDM fleet operators who want a native, fast, full-featured alternative to the SimpleMDM web console.

---
## 🌐 Connect With Me
- [GitHub](https://github.com/hov172)  
- [PowerShell Gallery](https://www.powershellgallery.com/profiles/hov172)  
- 📨 Slack: **@Hov172**  
- 🕹️ Discord: **Jay172_**  
- [LinkedIn](https://www.linkedin.com/in/jesus-a-785bb616?trk=people-guest_people_search-card)  
- 🐦 [Twitter / X (@AyalaSolutions)](https://twitter.com/AyalaSolutions)  
- <a href="https://bsky.app/profile/ayalasolutions.bsky.social"><img src="https://raw.githubusercontent.com/bluesky-social/social-app/main/assets/logo.png" width="20" alt="Bluesky Logo"></a> [@AyalaSolutions](https://bsky.app/profile/ayalasolutions.bsky.social)  
- [![Buy Me A Coffee](https://img.shields.io/badge/Buy_Me_A_Coffee-FFDD00?style=flat&logo=buy-me-a-coffee&logoColor=black)](https://buymeacoffee.com/hov172)  
- 📧 *Contact via GitHub, Social accounts issues or discussions*  

## Building the local model engine

The fleet assistant's bundled engine needs two git-ignored artifacts, pinned in `scripts/local_model.lock`:

```bash
scripts/fetch_local_model.sh   # llama.cpp XCFramework (72 MB) and Qwen3 4B Q4_K_M GGUF (2.5 GB)
```

The "Verify local model" build phase fails the build with that script's name when the model is missing or its checksum differs. Simulator builds skip the framework (the release zip has no simulator slice), so the bundled engine reports itself unavailable there; use a Mac or a device. Licences for llama.cpp (MIT) and Qwen3 (Apache 2.0) ship in the app under Settings > Acknowledgements.

## Fleet assistant engines

The `Assistant` tab answers questions about the cached fleet, runs audits, generates reports, inspects digests/rollouts/action receipts, and (when explicitly enabled) proposes approval-gated write actions. Seven engines are available in **Settings → Assistant**:

| Engine | Runs where | Needs | Data leaves the device | Notes |
|---|---|---|---|---|
| Apple Intelligence (on device) | macOS 26 / iOS 26 with Apple Intelligence enabled | nothing | no | 8,192-token window; history capped at six turns and compacted; keyword-routed tool subset (up to 8 tools). |
| Bundled model (on device) | Apple Silicon Macs, Intel Macs with 16 GB, iPhones and iPads with 8 GB | model fetched by `scripts/fetch_local_model.sh` at build time | no | Qwen3 4B Q4_K_M on `llama.cpp`; ~2.5 GB in the app; loads on first message and unloads when leaving chat. |
| Ollama (your own server) | Your Mac or LAN server (default `http://localhost:11434`) | a running Ollama instance with a tool-capable model (e.g. `llama3.1`, `qwen3`) | only to your Ollama server | No API key; keyword-routed tools plus the ranker's best pick; optional send-all-tools toggle; always includes `find_tools`. |
| Claude (cloud, your API key) | any supported OS | Anthropic API key in Keychain | yes, on send / Explain | Prompt caching enabled; model list loaded from your key; labelled `Sent to Anthropic` with token counts. |
| OpenRouter (cloud, your API key) | any supported OS | OpenRouter API key in Keychain | yes, on send / Explain | Accesses OpenRouter's tool-capable catalog; labelled `Sent to OpenRouter`. |
| GitHub Copilot Models (cloud, your token) | any supported OS | GitHub PAT with `models` permission in Keychain | yes, on send / Explain | Uses `models.github.ai`; labelled `Sent to GitHub`. |
| OpenAI / Codex (cloud, your API key) | any supported OS | OpenAI API key in Keychain | yes, on send / Explain | Uses `api.openai.com/v1`; labelled `Sent to OpenAI`. |

The assistant registers **238 tools**:
- **130 read, analytics, builder, report, and operational tools**: full SimpleMDM-MCP read parity over the local cache plus documented server lookups (account logs, managed app configs, MunkiReport module routes), compact `group_by` breakdowns on `list_devices` (`assignment_group`, `os`, `model`, `platform`), payload builders (profiles and declarative JSON), `get_fleet_digest`, `get_os_rollouts`, `get_device_action_history`, `get_app_capabilities`, and `find_tools`.
- **108 approval-gated write tools**: disabled by default behind **Settings → Assistant → Allow write actions**. Even when enabled, write tools never execute automatically—every proposed mutation renders an approval card in chat (respecting API key write permissions, showing **Profile Assignment Preview** before group profile removals, and recording **Device Action History** receipts for tracked Restart / Disable Activation Lock commands).

Assistant answers render with native Markdown (`swift-markdown-ui`) and interactive Swift Charts (`ChatChartView`: automatic horizontal bars for dense/long labels, touch/drag value inspection, fullscreen expand viewers for charts and overflowing tables, and a "Building chart…" placeholder while streaming). From chat you can also run audits, generate or recap reports (PDF, Markdown, CSV, DOCX, XLSX), and open/share attached reports directly from the bubble. See [PRIVACY.md](PRIVACY.md) and [docs/privacy/cloud-assistant.md](docs/privacy/cloud-assistant.md) for privacy details.
