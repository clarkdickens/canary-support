# Troubleshoot Canary

[Canary support](../README.md) · [Quick start](get-started.md) · [Compatibility](compatibility.md)

Start by finding the Canary bird and checking the version in the sidebar. Try **Try sample nudge** on the setup screen, or use **Meet Canary** in Settings or the bird menu to revisit the introduction. A working sample lets you narrow the problem to your file, Office connection, permissions or notification settings.

## Reviews and notifications

| Symptom | What to check |
| --- | --- |
| I cannot find the bird | Open Canary from Applications on Mac or Start on Windows. On Windows, check hidden notification-area icons or use **Open Windows taskbar settings** from Canary. |
| A save did not show a review | Click the coverage status and confirm the exact local folder is listed. For a synced file, download a local copy. Save a change to a supported document inside that folder. Try **Retry folder access** or select the folder again if it moved or lost access. |
| An open Office document did not show a review | Turn on **Review open Word, Excel and PowerPoint documents**, save the document once, and keep the desktop editor in front for a few seconds. In Excel, press Enter to commit your edit. On Mac, check **System Settings → Privacy & Security → Automation** for the Office app. For protected or unsupported items, review in Office or use a readable saved copy where your policy allows it. |
| A review appeared but there was no hint | In **Settings → Quiet mode**, check whether nudges are paused. Check the level’s notification under **Sensitivity levels**. A score-only level, a repeated save at the same level or a recognized sufficient Office label can keep the review quiet. If using **System notification**, also check the OS notification settings. Click the bird to check for a pending review. |
| The score is low, partial or unavailable | Read the evidence and coverage message. For a missing attachment, worksheet, slide or document section, use the saved-file route or inspect it directly. If the result seems wrong for a supported input, recreate the behavior with fictional content. [Coverage and limits](compatibility.md) |

## Discover

| Symptom | What to check |
| --- | --- |
| I see new saves but no older files | [Turn on Discover](get-started.md#review-existing-files-with-discover). Check whether it follows your work folders or uses its own list. Resume a paused scan and clear any filters. |
| A file is missing or only partly reviewed | Open **Activity**. Check the [supported formats and limits](compatibility.md#saved-files). Discover skips online-only files. If permitted, make a local copy available in a selected folder. |
| I turned Discover off but still see results | Turning it off stops scanning. To remove existing entries, choose **Clear results** in Discover and confirm. Clearing results leaves your files and Recent reviews alone. |

## Office labels

| Symptom | What to check |
| --- | --- |
| Canary lists no labels | With your work account, first verify that you can see the expected **Sensitivity** menu and labels in Word or Outlook. Then use **Learn my labels…** or **Refresh Office labels…**. On Mac, check Accessibility permission for **Canary Label Reader**. If Office itself lacks labels, ask IT to check the signed-in account and label publication. |
| The level appears without a recommended label | Check the document or email assignment in **Sensitivity levels**. A partial review, a sufficient existing label, or an ambiguous label can affect recommendations. If IT manages labels, ask them to verify the mapping and scope. |
| Canary shows **Check in Office** | Bring the same reviewed item to the foreground and finish any Office prompt. Select **Check in Office** to read back the label. If Office control remains unavailable, choose and verify the label in the Office ribbon and save there. |
| An Outlook draft or attachment was skipped | In new Outlook, enable **Automatically review drafts in new Outlook**. Allow the Outlook Draft Reader in Mac Accessibility settings, or focus the draft body on Windows. In classic Outlook for Windows, enable the separate compose or inline option. If the draft remains unavailable, use text or a saved message. Check the attachment count for saved email. [Review Outlook messages and attachments](review-and-label.md#review-outlook-messages-and-attachments) |

## Installation and updates

| Symptom | What to check |
| --- | --- |
| English analysis is unavailable on Windows | Check your version. Starting with 27.01.02.1, the MSI and portable ZIP include the required runtime files. For the ZIP, extract the entire archive together. For managed installations, ask IT to verify the installed package. |
| The installer was blocked | Verify you downloaded the correct package from the GitHub release and check the publisher or checksum. If OS trust or endpoint controls block installation, share the version and verification result with IT. [Package verification](admin/deploy.md#verify-the-download) |
| **Check now** is missing | If **Your organization manages Canary updates** appears, IT supplies updates. Ask your help desk which release is approved. |
| **Check now** fails | Check whether your network can reach GitHub. Try again or use the signed installer from the release page if your device allows self-service installations. |
| Windows portable upgrade offers an installation | **Upgrade and install** moves you to the per-user MSI install. The old portable folder is preserved. Open Canary from Start and confirm the new version in its sidebar. |

[Latest signed release][release]

## Capture a diagnostic report

1. Open **Settings → Troubleshooting…** or choose **Troubleshooting** from the bird menu.
2. Select **Start capture** and reproduce the problem. Select **Stop and review** when finished. Capture stops automatically after 10 minutes or 200 events. **Review diagnostics** reopens a finished report.
3. Review the report before sharing. It includes version, platform, relative timings and fixed event names for operations such as Office connections and update checks. It excludes document and email text, filenames, paths, label names and IDs, scores, account details and raw errors.
4. Select **Copy report** for your internal help desk or paste the relevant details into a public GitHub issue. **Open public GitHub issue…** opens the form without submitting the report. Use **Discard report**, **Clear session** or quit Canary to clear the app’s copy. Any copies you pasted are managed separately.

If Canary cannot open, report the package name, version and exact on-screen error or installer exit code through your help desk. For a public issue, remove identifying details and use fictional filenames and content.

## Get help

For a managed deployment, start with your IT help desk. For public product support, include the Canary version, operating system and version, Office app and build if relevant, steps to reproduce, expected and actual behavior. Explain which review route you used, such as Discover, a watched folder, desktop Office or manual review.

[Search known issues][issues] · [Open a bug report or question][new-issue] · [Report a security vulnerability privately](../SECURITY.md)

[release]: https://github.com/clarkdickens/canary-support/releases/latest
[issues]: https://github.com/clarkdickens/canary-support/issues
[new-issue]: https://github.com/clarkdickens/canary-support/issues/new/choose
