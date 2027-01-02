# Get started with Canary

[Canary support](../README.md) · [Compatibility](compatibility.md) · [Troubleshooting](troubleshooting.md)

## Install and open Canary

If your organization provides Canary, use the version from your IT help desk or company app portal. For a self-service installation, choose the signed download for your computer. [Choose a download](https://canarylabels.com/download/) · [Release notes][release]

| Computer | Install |
| --- | --- |
| Mac, macOS 13 or later, Apple silicon or Intel | Open `Canary-macOS.dmg` and drag **Canary** to **Applications**. If you chose the ZIP, extract it first and move the app there. Open Canary from Applications. |
| Windows 10 or 11, x64, .NET Framework 4.8 | Run `Canary-Windows-x64.msi`. Select **Open Canary** when setup finishes or open **Canary** from Start. The MSI installs for your Windows user. |
| Windows portable, same requirements | Extract all files from `Canary-Windows-x64.zip` into one folder and run `Canary.exe` from that folder. |

On first launch, review the software license. Canary appears in the Mac menu bar or the Windows notification area next to the clock. On Windows, check the arrow that shows hidden icons. From Canary you can select **Open Windows taskbar settings** to make the bird easier to find.

## See your first nudge

1. In Canary, select **Try sample nudge**. Canary scores a fictional example on your device, so you can try it before granting folder or Office access.
2. Select the nudge or click the bird to open the review. Look at the score, sensitivity level and evidence that led to the suggestion.
3. To try a document of your own, choose a local test folder in Canary. In desktop Word, create a blank document with the line `Fictional payment card: 4111 1111 1111 1111` and save it as a DOCX in that folder. Keep Word in front or wait for a saved-file review. Use a fictional document without an existing sensitivity label.

## Choose what Canary reviews

| What you want reviewed | Setup |
| --- | --- |
| Files already on your computer | [Turn on Discover](#review-existing-files-with-discover) to check existing files, including files you haven’t opened recently. |
| New and changed files in selected folders | Choose local work folders, check the paths, and select **Start watching**. Subfolders are included. Canary listens for changes after you set up the folders. Save a new test file to check the setup. |
| An open Word, Excel or PowerPoint document | Enable **Review open Word, Excel and PowerPoint documents** in setup or Settings. This option works without selecting a folder. Keep the desktop editor in front and allow Automation for that app on Mac if prompted. |
| An Office document from Teams, SharePoint or OneDrive | Choose **Open in desktop app** in Microsoft 365, then keep that editor in front. This is a partial review of the Word body, active worksheet or visible slide. Some cloud or protected documents need manual review. |
| An unsent message in new Outlook for desktop | Enable **Automatically review drafts in new Outlook** in Canary. On Mac, allow **Canary Outlook Draft Reader** in Accessibility. On Windows, place the cursor in the draft body and type to help Canary identify the editor. |
| A piece of text or a saved email | In **Settings → Manual review tools**, select **Review text…** or **Review saved email…**. Both work without watched folders. |

Click the coverage status at the top of Canary to add or remove folders later. For file review, use local folders or downloaded copies of synced files. To try your organization’s labels, see [Learn and assign Office labels](review-and-label.md#learn-and-assign-office-labels).

## Review existing files with Discover

Discover starts off. Try it with a folder containing a few fictional documents.

1. Turn on **Discover** during setup or later. It follows your work folders by default. Choose **Customize folders** to give Discover a separate list without changing live monitoring.
2. Sort by sensitivity or search for a file name. Filter by file type or label to narrow the list. **Activity** shows skipped files and partial reviews. You can pause and resume the scan.
3. Open a result to see why it received its score. Check the document in Office, choose a label if needed, and save. Discover doesn’t apply labels in bulk.

Results stay on your computer, separate from **Recent reviews**. Online-only files are skipped. [Troubleshoot Discover](troubleshooting.md#discover) · [Clear results and manage history](https://canarylabels.com/privacy/#discover)

## Keep Canary available

Closing the window leaves Canary running. Click the bird to reopen the most recent pending recommendation. Use **Quit Canary** from the bird menu to stop reviews for the session.

Change sign-in startup in Settings with **Open Canary at login** on Mac or **Open Canary at sign-in** for the Windows MSI. The Windows portable build can start at sign-in using a shortcut to the extracted executable in your personal Startup folder.

Open **Settings → Updates → Check now** to look for a newer Preview. If your settings say **Your organization manages Canary updates**, use the distribution method provided by IT. The number in the sidebar is your installed version. [See update troubleshooting](troubleshooting.md#installation-and-updates)

[release]: https://github.com/clarkdickens/canary-support/releases/latest
