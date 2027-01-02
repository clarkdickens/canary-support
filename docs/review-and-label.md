# Review and label your work

[Canary support](../README.md) · [Quick start](get-started.md) · [Compatibility](compatibility.md)

## Read a review

Open the nudge or click the bird in the menu bar or notification area. Check the sensitivity level, the 0–100 score and the evidence behind the recommendation. The evidence can point to an identifier, sensitive wording or an attachment that drove the result.

Start with **Summary** for the recommendation. Open **Findings** to see what contributed to it, **Checks** to see which checks ran, and **Coverage** to see what Canary could read. **Scoring** explains the score and **Activity** shows what happened during review.

To practice without using your own files, choose **See how I work** on Overview. Explore 40 fictional reviews and compare how different wording affects a score. The **Detection library** explains the sensitive information types, rules and workplace patterns Canary looks for.

- **0** means Canary found no configured signal in the text it could read. Check the content and audience before sharing. A dash means there is no current score.
- **Partial review** means Canary could inspect only part of the item, such as the visible slide or some email attachments. Review the remaining content in the original app.
- **Manual review** means Canary reached a coverage limit or could not read enough of the item, for example because of protection or size. Use the original app to review the item and choose a label.

A sensitivity level is Canary’s interpretation of the score. An Office sensitivity label is the label published by your organization for the document or email. Follow your organization’s sharing and labeling procedures when reviewing the evidence.

## Review a file from Discover

[Set up Discover](get-started.md#review-existing-files-with-discover), then open a result and check **Findings** and **Coverage**. A file may have changed since the scan. Confirm the current contents and label in Office before sharing. If you change a label, save the document and reopen it to verify the saved copy.

## Learn and assign Office labels

1. Sign in to desktop Office with your work account. In a test Word document and, for email labels, an Outlook draft, check which labels appear in Office’s **Sensitivity** menu.
2. Open Canary **Settings → Sensitivity levels → Assign Office labels**. On a managed device, choose **View Office labels**. Select **Learn my labels…** or **Refresh Office labels…**. Canary can open Word and Outlook to read their separate label menus.
3. On Mac, allow **Canary Label Reader** under **System Settings → Privacy & Security → Accessibility** if prompted. Office Automation controls reading document content. Accessibility lets the separate label reader interact with Office menus.
4. If you manage your own settings, assign each applicable document or email label to a Canary level. **Unassigned** leaves the label available for manual selection. When several labels share a level, the first in the Office menu is suggested. IT controls mappings on managed devices.

## Confirm a label

1. Check the document or unsent draft identified in the review. Review the suggested label and select **Confirm**, or use **Choose another** to see the available alternatives.
2. If Office opens a dialog, complete any justification or protection prompt in Office. If Canary shows **Check in Office**, select it after completing the prompt to check the label on the same item.
3. **Label applied** means Canary read the selected label back from Office. Check the label in Office and save or send using your usual workflow.

If confirmation is pending, check the current item in Office before trying again. If Canary offers only guidance, use the **Sensitivity** menu in Office. Examples include a cloud-only document, a saved email copy or a draft Canary cannot reliably identify for confirmation. An existing label that Canary recognizes as sufficient can clear a recommendation.

## Review Outlook messages and attachments

| What you have | How to review it |
| --- | --- |
| A draft in new Outlook for Mac or Windows | In Canary Settings, enable **Automatically review drafts in new Outlook**. On Mac, allow **Canary Outlook Draft Reader** in Accessibility. On Windows, type in the draft body so Canary can identify the active editor. Apply labels in Outlook. |
| A separate compose window in classic Outlook for Windows | In Canary Settings, enable **Review unsent messages in classic Outlook (separate compose windows)**. Bring the draft to the foreground. |
| An inline reply or forward in classic Outlook for Windows | Enable **Review inline replies and forwards in classic Outlook**. Canary can review the body once Outlook assigns the item a draft ID. Pop the draft into a separate window if you also want to try in-Canary confirmation. |
| A text selection in Outlook for Mac | Select the relevant text and choose **Outlook → Services → Review sensitivity with Canary**. You can also copy selected text into **Settings → Manual review tools → Review text…**. |
| Outlook on the web or a draft Canary cannot read | Paste the text into **Review text…**, or review a supported saved message if your client offers an export. |
| A saved message with attachments | Save the message as EML or MSG where your client offers that option. In Outlook for Mac, use **File → Save As → Email Message (.eml)**. In Canary, open **Settings → Manual review tools → Review saved email…** and select the saved copy. Check the attachment count and review any skipped files separately. |

Live draft and selected-text reviews cover only the text available from that route. Review attachments separately before sending. For a saved email, Canary scores the message and each readable Office attachment independently. The highest score sets the recommendation, and the email’s own label is the one Canary can consider against it. [Email and attachment limits](compatibility.md#saved-email-and-calendar-invitations)

## Control nudges and session history

Open **Settings → Quiet mode** and choose **Pause for 24 hours** or **Pause until I resume**. Reviews continue while nudges are paused. Select **Resume nudges** to receive nudges again. For an individual review, you can dismiss the nudge, snooze it or ignore the item.

A new Preview installation uses three levels. Your organization or saved personal policy may use different names or ranges.

| Score | Default level | Default notification |
| --- | --- | --- |
| 0–54 | Normal | Score only |
| 55–79 | Sensitive | Six-second hint |
| 80–100 | Very Sensitive | Six-second hint |

In **Settings → Sensitivity levels**, choose **Edit levels…** to edit a personal policy, or **Level settings…** to see the notification controls your organization leaves available. **For all hints** controls the bird’s movement and chirp. **System notification** follows operating system settings and requires notification permission on Mac. Repeated saves at the same level generally stay quiet. A higher enabled level can prompt again.

Canary keeps up to 30 recent items for the current session. Select **Settings → Privacy & startup → Clear session** or quit Canary to clear those items and session-only evidence. This leaves retained history on your device. To remove the separate Discover list, choose **Clear results** in Discover and confirm. This leaves the original files and Recent reviews alone.

## Inspect an assessment

Starting in 26.12.27.1, open **Settings → Advanced**. On Mac, choose **Inspect…** under **Assessment evidence**. On Windows, choose **Inspect history…** under **Canary Intelligence** and use **Refresh** to update the list.

Select a review by time, source and status. Compare the original recommendation with later label actions. A skipped check could not establish whether a match was present. **No score** means Canary could not calculate a score.

**Session only** keeps evidence in memory by default. For encrypted history under your account, choose **Up to 90 days** or **Up to 180 days**. Canary removes the oldest assessments first to stay within 200 entries and 4 MiB. **Delete retained history** removes the archive and keeps your retention choice. To clear it and stop retaining future evidence, switch to **Session only**.

For support, preview a single assessment using **Preview support report…** on Mac or **Preview support file…** on Windows. The JSON omits document text, matched values, names, paths and label IDs. Scores and categories can still be sensitive. Choose **Back to evidence** to leave without saving. Saved files are unencrypted. Canary sends nothing. Keep them out of public issues and delete copies separately.
