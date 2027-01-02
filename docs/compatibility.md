# Compatibility and review coverage

[Canary support](../README.md) · [Quick start](get-started.md) · [Troubleshooting](troubleshooting.md)

## Desktop requirements

| Platform | Requirements |
| --- | --- |
| Mac | macOS 13 or later on Apple silicon or Intel. The English context model runs on Apple silicon with macOS 14 or later. Other supported Macs use the rules-based checks. |
| Windows | Windows 10 or 11 on x64 with .NET Framework 4.8. Starting with 27.01.02.1, the Windows installers and portable ZIP include the Microsoft Visual C++ x64 runtime files for local English analysis. Rules-based review continues if the model cannot run. |
| Office integration | Desktop Word, Excel and PowerPoint for native document review. New Outlook desktop on both platforms and classic Outlook on Windows for optional draft review. For label actions, Office must expose the applicable **Sensitivity** controls to the signed-in user. |

Office Online and embedded Teams editors can use Canary’s manual text review. Use **Open in desktop app** for the native document workflow. For Teams, SharePoint and OneDrive, test opening a file in the desktop app with your organization’s permissions. Check the label in Office after saving and reopening the file. Some protected or cloud-only items require manual review.

## Open desktop Office documents

Enable **Review open Word, Excel and PowerPoint documents**. Canary checks the desktop editor in front, including identifiable documents opened outside a watched folder. Results from the editor surface are partial. If you have a local saved copy in a watched folder, the saved-file route covers more of the document.

| Editor | Foreground content | Limits and common gaps |
| --- | --- | --- |
| Word | Main body, including edits Office has accepted | Up to 32,768 UTF-16 code units. Review headers, footers, comments, notes and other stories separately or use saved-file review. |
| Excel | Committed values in the active worksheet | The used range must fit within 64 cells and the text budget. Press Enter to commit a cell edit. Other worksheets require separate review or a saved copy. |
| PowerPoint | Text frames of top-level shapes on the visible slide | Up to 12 shapes and 32,768 UTF-16 code units. Use saved-file review for other slides and speaker notes. Some cloud decks are ineligible when Office cannot establish protection or download state. |
| New Outlook for Mac and Windows | Text in the active editable draft body, with the separate draft setting enabled | On Mac, allow **Canary Outlook Draft Reader** in Accessibility. On Windows, type in the draft body to give it focus. Canary may miss the draft if Outlook does not expose the editor’s English name. If that happens, use **Review text…**. Review attachments separately and apply labels in Outlook. |
| Classic Outlook for Windows | Body of an eligible separate draft or inline reply or forward, depending on Settings | Up to 32,768 UTF-16 code units. Inline items need an Outlook draft ID. Review attachments separately. In-Canary email confirmation requires an eligible separate compose window. |

Save new Office documents once for dependable review. Never-saved document review is experimental on Windows. On Mac it requires a first save. For Outlook on the web or an unavailable desktop draft, use the [manual or saved-message routes](review-and-label.md#review-outlook-messages-and-attachments).

## Saved files

Folder monitoring checks new and changed supported files. [Discover](get-started.md#review-existing-files-with-discover) separately checks files already in selected folders and their subfolders. Enable **Review files I open in Word, Excel and PowerPoint** to also review eligible files in a watched folder when opened in a desktop editor. For locally synced files, make the copy available offline before reviewing. Canary leaves online-only placeholders unhydrated.

| Formats | Content Canary can examine |
| --- | --- |
| DOCX, DOCM, DOTX, DOTM | Body, headers, footers, comments, footnotes and endnotes |
| XLSX, XLSM, XLSB, XLTX, XLTM | Worksheet values, referenced strings and stored formula results. For XML workbooks, supported notes and threaded comments and replies. Canary uses saved results for formulas. |
| PPTX, PPTM, POTX, POTM, PPSX, PPSM | Slide text, speaker notes, and supported saved comments and replies |
| EML, MSG | Subject, readable plain-text or HTML body, and directly attached supported Office files |
| ICS | Text of a single calendar invitation |
| TXT or manual text | UTF-8 saved text or the text you paste or select |

Saved-file review is bounded to 64 MiB per input file and 2 MiB of readable text, with additional Office decompression limits. Images and scanned text, PDF, macro code, embedded Office objects, and legacy DOC, XLS and PPT files are outside the supported review. For unsupported formats, use a text selection or review the item in its original app. Protection, unreadable content or size limits can lead to a partial or manual review.

### Saved email and calendar invitations

Canary examines up to the first four attachments in memory, with a 4 MiB limit per attachment, 8 MiB total attachment data, 24 MiB total expanded Office content and 2 MiB of extracted attachment text per email. Linked attachments, nested messages and unsupported attachment types need separate review. Inline signature images are outside content review. For calendar invitations, review attachments and linked content separately. Open the Canary review to check how many attachments it examined.

## Language and score interpretation

The interface and explanations are in English. The engine checks structured identifiers across languages and recognizes selected French, Spanish, German, Italian and Portuguese business phrases. Broader wording and context review centers on English. Unsupported or unrecognized text can receive a partial review, a manual review or a zero score.

Base sharing and labeling decisions on the actual content, audience and organization policy. Administrators should [validate scores and nudges on representative material](admin/deploy.md#pilot-and-acceptance-checks) before rolling out a managed policy.
