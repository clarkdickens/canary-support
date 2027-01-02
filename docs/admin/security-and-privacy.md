# Security and privacy for Canary administrators

[Canary support](../../README.md) · [Deployment and updates](deploy.md) · [Managed policy](policy.md)

Canary analyzes content locally and works offline. It requires no Canary sign-in or Microsoft tenant consent for desktop review. Office still uses its own sign-in, licensing, permissions, synchronization and labeling services. [Canary privacy statement][privacy]

## What Canary accesses and retains

| Data | Handling |
| --- | --- |
| Saved documents and emails | Canary reads eligible saved files under selected folders and files you explicitly choose for manual review. Folder monitoring is recursive and event-driven. Online-only placeholders stay unhydrated. |
| Discover | Off by default. When enabled, Discover checks existing supported files in work folders or a separate folder list, including subfolders. It skips online-only files. Results can include file names, paths, modification dates, scores and available labels. Canary keeps this list on the device and sends no inventory to administrators. |
| Live documents and drafts | With the corresponding setting enabled, Canary reads a bounded surface from the foreground desktop editor. Office still governs access and protection. See [compatibility and review coverage](../compatibility.md) for limits and client differences. |
| Recent reviews and excerpts | Canary keeps recent reviews in memory. **Clear session** or quitting Canary clears recent reviews and session-only evidence. Nudges keep filenames, subjects and excerpts inside the main Canary window. |
| Assessment evidence | Session only by default. In 26.12.27.1 and later, users can opt into encrypted local history for up to 90 or 180 days, capped at 200 entries and 4 MiB. Mac uses AES-GCM with a Keychain key. Windows uses current-user DPAPI. Retained evidence survives **Clear session** and quitting. [Inspect and delete evidence](../review-and-label.md#inspect-an-assessment) |
| Support export | The user can preview one assessment and save an unencrypted JSON file. Assessment history and its JSON exports exclude document text, matched values, names, paths and label IDs. Categories and scores can be sensitive. Canary does not upload assessments. Delete saved copies separately. |
| Preferences | Local settings can include watched folders, notification choices, label policy and learned label metadata. Document and email text, excerpts and history stay out of app preferences and logs. |
| Optional diagnostics | A user starts and stops capture. Reports include fixed event names and relative timings. Canary keeps one report in memory and shares it only when the user copies and sends it. [Capture and review a report](../troubleshooting.md#capture-a-diagnostic-report) |

**Discover retention.** Results are separate from Recent reviews and assessment evidence. Session-only results last until the user quits. The optional 90-day and 180-day settings allow encrypted local retention. Turning off Discover stops scanning. Use **Clear results** in Discover to remove the file list. Use **Delete retained history** in the inspector to remove saved assessment evidence. [Discover privacy details](https://canarylabels.com/privacy/#discover)

On Mac the main Canary app is sandboxed, with read-only user-selected file access and no network entitlement. The bundled Mac Outlook Draft Reader communicates with the app on-device. On both platforms, the optional English language model runs locally. The OS and Office continue to control storage, cloud sync and access to original files.

## Office and operating system permissions

| Workflow | Permission or dependency |
| --- | --- |
| Mac saved-file review | The user selects the folders or individual files to review. The sandbox grants read access to those paths. |
| Mac Word, Excel and PowerPoint foreground review | macOS Automation access for each Office app in use. |
| Mac Office label menus and assisted confirmation | **Canary Label Reader** (`com.clarkdickens.canary.labelreader`) uses Accessibility to interact with eligible Office menus. |
| Mac new Outlook draft review | The separate **Canary Outlook Draft Reader** (`com.clarkdickens.canary.draftreader`) uses Accessibility to read the active draft after the user turns the feature on. |
| Windows Office review and label assistance | Desktop Office and Windows automation interfaces that expose the active item and its controls. Endpoint or Office policy can block or limit particular routes. |
| System notifications | The operating system controls delivery. macOS asks for notification permission if **System notification** is used. |

Confirm these permissions on the managed device during the pilot. If a workflow is unavailable under your controls, choose a supported saved-file or manual route. For label confirmation, Canary checks that it is acting on the reviewed item and tries to read the result back. Office owns the label change, protection, saving and sending. Users should follow your organization’s information protection rules when Canary can provide only guidance.

## Network and updates

| Action | Network behavior |
| --- | --- |
| Local content review | Runs on the device, including when disconnected. |
| Version check | By default, Canary fetches `/clarkdickens/canary-support/main/updates/preview.txt` from `raw.githubusercontent.com` once a day while running. **Check now** uses the same feed. The request carries ordinary network metadata such as the source IP, and excludes document content, credentials and the installed version. On Mac, a separately sandboxed update service performs the request. |
| User-initiated upgrade | Fetches the platform appcast and signed packages from GitHub Releases, which can redirect to GitHub’s asset download hosts. Sparkle on macOS and WinSparkle on Windows verify update signatures. Test access from the deployment network if you allow employees to upgrade. |
| IT-managed updates | Enterprise packages always use IT-managed updates. Individual installations can use `OrganizationManagesUpdates` to skip version and upgrade requests. Distribute the approved signed package through your device management service. [Manage updates](deploy.md#choose-who-manages-updates) |

Report suspected vulnerabilities privately. Send ordinary deployment issues through your internal help desk or public product support using only fictional examples. [Security reporting](../../SECURITY.md)

[privacy]: https://canarylabels.com/privacy/
