# Manage sensitivity levels and Office label mappings

[Canary support](../../README.md) · [Deployment and updates](deploy.md) · [Security and privacy](security-and-privacy.md)

Managed policy defines Canary’s level names, score thresholds, notification behavior and Microsoft Purview label mappings. Office publishes and enforces its own labels, including any encryption, justification and sharing rules. Start with the fictional `enterprise-example.json` asset for the release you plan to deploy. [Latest starter policy][policy-download] · [Microsoft sensitivity labels in Office][purview]

## Prepare a policy on a pilot device

1. Use an unmanaged pilot device to set the levels in **Settings → Sensitivity levels → Edit levels…**. Use **Copy policy JSON** under **Policy tools** to export the personal policy for review.
2. To recognize an existing Microsoft label, save a disposable Office document or email with that label applied. In Canary, open **Assign Office labels → Saved-file label mappings → Add from a labeled file…** and select the sample. Assign the detected label to the appropriate Canary level, then copy the policy again to capture its tenant and label IDs.
3. To suggest the label for a managed user, add its exact published `displayName` and its `scope` to the mapping. Check the file or email label in Office with a pilot user who has the same publication policy as the rollout group.
4. Validate the complete JSON with **Settings → Policy tools → Import policy…** on the unmanaged pilot. Import replaces that user’s personal sensitivity levels and saved-file mappings. Export the original policy first if you want to restore it.

**Learn my labels…** and **Refresh Office labels…** read the Word and Outlook menus for the signed-in user. The menu lists and personal menu assignments stay on that device. **Copy policy JSON** includes saved-file ID mappings and sensitivity levels. For managed recommendations use the mappings in the JSON.

## Policy format

The paths below refer to fields in the JSON. Each policy has a top-level `labels` array.

| Field | Accepted values and behavior |
| --- | --- |
| `labels` | 1–12 levels, in increasing `minScore` order |
| `labels[].name` | A unique name, case-insensitive, up to 50 characters after trimming |
| `labels[].minScore` | An integer from 0 to 100. The first level begins at 0. The highest threshold reached determines the level. |
| `labels[].action` | `off` (Score only), `indicator` (Save for review), `hint` (Show a hint), or `native` (System notification). Specify this explicitly in a new policy. Canary can still read the legacy `notify` boolean when `action` is absent. |
| `labels[].durationSeconds` | Hint duration, integer from 3 to 30. Defaults to 6 seconds. |
| `labels[].notifyLocked` | `true` prevents a user from changing the managed level’s action and duration. |
| `labels[].mappings` | Optional list of Microsoft label mappings for the level. A policy can contain up to 512 distinct tenant and label ID pairs total. Each pair belongs to one level. |
| `mappings[].tenantID`, `mappings[].labelID` | Nonzero GUIDs identifying the Microsoft tenant and label |
| `mappings[].displayName` | Exact published Office label name, up to 80 characters on one line. Supply it with `scope` for recommendations. ID-only mappings can still recognize an applied label. |
| `mappings[].scope` | `document`, `email` or `both`, matching the intended Office publication |
| `mappings[].labelDescription` | Optional one-line description up to 400 characters |

This example uses fictional IDs. Replace the sample mapping with a validated tenant mapping or omit it for a level-only rollout.

```json
{
  "labels": [
    {
      "name": "Normal",
      "minScore": 0,
      "action": "off"
    },
    {
      "name": "Sensitive",
      "minScore": 55,
      "action": "hint",
      "durationSeconds": 6
    },
    {
      "name": "Very Sensitive",
      "minScore": 80,
      "action": "hint",
      "durationSeconds": 6,
      "notifyLocked": true,
      "mappings": [
        {
          "tenantID": "11111111-1111-4111-8111-111111111111",
          "labelID": "22222222-2222-4222-8222-222222222222",
          "displayName": "Board material",
          "scope": "document"
        }
      ]
    }
  ]
}
```

## Distribute the policy

| Platform | Managed preference |
| --- | --- |
| macOS | Deliver a forced preference in the `com.clarkdickens.canary` domain using an MDM configuration profile. Set `PolicyJSON` to a String containing the entire JSON document. |
| Windows x64 | Deliver `PolicyJSON` as `REG_SZ` in the 64-bit view of `HKLM\SOFTWARE\Policies\Canary`. Apply the value in the device context. |

Use the JSON file contents as the setting’s value. For macOS, download the [example label policy profile](examples/canary-label-policy.mobileconfig). It sets the three standard levels and locks the Very Sensitive hint. Replace its `PolicyJSON` string with your validated JSON, XML-escape the string where required, and run `plutil -lint canary-label-policy.mobileconfig` before assigning the profile on the device channel. With an MDM preferences editor, enter the JSON as a String. The downloadable **managed-updates.mobileconfig** controls only updates. [Update settings](deploy.md#choose-who-manages-updates)

For a Windows pilot using 64-bit PowerShell in the device context, run the following from the folder containing your validated policy:

```powershell
$policyPath = 'HKLM:\SOFTWARE\Policies\Canary'
$policyJson = Get-Content -LiteralPath '.\canary-policy.json' -Raw -Encoding UTF8
$null = ConvertFrom-Json -InputObject $policyJson -ErrorAction Stop
New-Item -Path $policyPath -Force | Out-Null
New-ItemProperty -Path $policyPath -Name PolicyJSON -PropertyType String -Value $policyJson -Force | Out-Null
```

For fleet rollout, assign the equivalent setting through your management tool. The PowerShell conversion checks JSON syntax. Canary validates the thresholds, mappings and other policy fields when it loads the setting.

## Verify or revert a policy

1. Quit and reopen Canary as a pilot user. **Settings → Sensitivity levels** should state that the organization manages the levels and label recommendations. Check the score ranges, notification locks and Office label recommendations. If a policy warning appears, check the string type, JSON and delivery scope. An invalid policy can cause Canary to use local or default levels.
2. Open **View Office labels** to refresh the real menus and inspect **Policy label mappings**. Test a disposable unlabeled item and a second item already carrying a known sufficient label. The second may no longer need a nudge once Canary recognizes the label.
3. For a policy rollback, apply the previous JSON, or remove only the managed `PolicyJSON` setting if returning control to users. Quit and reopen Canary, then confirm the expected settings. When that managed setting is removed, the user’s local policy is available again.

Keep policies containing internal label names and tenant IDs in your organization’s configuration repository. Use fictional copies in public support requests.

[policy-download]: https://github.com/clarkdickens/canary-support/releases/latest/download/enterprise-example.json
[purview]: https://learn.microsoft.com/en-us/purview/sensitivity-labels-office-apps
