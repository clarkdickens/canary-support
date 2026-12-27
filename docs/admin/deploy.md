# Deploy, update and remove Canary

For an organization-led pilot or rollout, obtain an Enterprise Order from Clark Dickens LLC before deployment. [Licensing and enterprise orders](../../README.md#licensing-and-enterprise-orders)

[Canary support](../../README.md) · [Managed policy](policy.md) · [Security and privacy](security-and-privacy.md)

Use this guide to distribute the Preview to macOS and Windows x64 users. Pilot with the Office builds, sign-in accounts, labels and endpoint controls that employees will use. Canary runs as an interactive desktop app in the employee’s session. [System requirements and workflow coverage](../compatibility.md)

## Choose an installer

For managed deployment starting with 26.12.27.1, download the [enterprise deployment kit](https://github.com/clarkdickens/canary-support/releases/download/v26.12.27.1/Canary-Enterprise-Deployment-Kit.zip) and the matching packages from the [same release](https://github.com/clarkdickens/canary-support/releases/tag/v26.12.27.1). Use the machine-wide enterprise MSI or IntuneWin on Windows and the enterprise PKG on Mac. Follow the kit’s detection, startup and removal instructions. Test your own Intune or Jamf assignments in a pilot.

The DMG and per-user Windows MSI instructions below cover individual packages. Keep their installation and removal procedures separate from managed packages. Before removing either edition, check each user’s [assessment retention and exported files](../review-and-label.md#inspect-an-assessment).

## Verify the download

1. Open the approved version in GitHub Releases. Keep the package and its matching `SHA256SUMS.txt` from the same release with your deployment record.
2. Run the appropriate command from the package directory and compare the SHA-256 value with the line for that filename in `SHA256SUMS.txt`.
3. Verify the package publisher before assigning it. The Mac disk image and app are Developer ID signed by Robert Heinbach (Apple Team ID `7TZRX8342L`), and the distributed Mac app is notarized. The Windows MSI is Authenticode signed by Robert Heinbach.

[Canary releases and assets][releases]

**macOS Terminal**

```sh
shasum -a 256 Canary-macOS.dmg
codesign --verify --verbose=2 Canary-macOS.dmg
codesign -dv --verbose=4 Canary-macOS.dmg
```

After mounting the disk image, check the app’s Gatekeeper assessment with `spctl --assess --type execute --verbose=2 /path/to/Canary.app`, replacing the path with the mounted app location.

**Windows PowerShell**

```powershell
Get-FileHash .\Canary-Windows-x64.msi -Algorithm SHA256
$signature = Get-AuthenticodeSignature .\Canary-Windows-x64.msi
$signature.Status
$signature.SignerCertificate.Subject
```

Check for `Valid` and the expected signer before deployment.

## macOS deployment

1. In Intune, add a **macOS app (DMG)** using `Canary-macOS.dmg`. Set the minimum OS to macOS 13. With another MDM, package the same signed app for deployment to `/Applications/Canary.app`.
2. Under **Included apps**, keep the top-level bundle `com.clarkdickens.canary`. Read its `CFBundleShortVersionString` from `Canary.app/Contents/Info.plist` on the mounted disk image. Canary’s sidebar shows the four-part release number. Intune uses the bundle’s version for detection.
3. Set **Ignore app version** to **No** for versions enforced by IT or **Yes** when users manage updates. Assign the app to the pilot. A **Required** assignment receives the replacement DMG when IT updates the existing app assignment.
4. On the pilot Mac, open Canary as the intended user. Verify any macOS Automation, Accessibility and notification permissions for the pilot workflows. [Permissions by workflow](security-and-privacy.md#office-and-operating-system-permissions)

[Microsoft Intune DMG deployment](https://learn.microsoft.com/en-us/intune/app-management/deployment/add-dmg-macos)

## Windows deployment

1. Deploy `Canary-Windows-x64.msi` in the target **user context**. The MSI is per-user and installs under `%LOCALAPPDATA%\Programs\Canary`.
2. Use the selected MSI’s product code for detection in the same user context. For a separate version check, inspect the **Product version** of the installed `Canary.exe` and compare it with the approved four-part release.
3. Open Canary from Start as the assigned user after a silent deployment. Verify the tray icon, review setup and sign-in behavior. Apply any machine-level policy separately in the device context.

Run these commands from a writable staging folder as the target user. Set your deployment tool’s success and restart handling for MSI exit codes. Keep the MSI log available for internal troubleshooting.

```cmd
msiexec /i "Canary-Windows-x64.msi" /qn /norestart /L*v "Canary-install.log"
```

## Choose who manages updates

IT-managed updates are available from Preview **26.11.30.1**. When IT approves releases, assign the update setting separately from sensitivity policy.

| | macOS | Windows x64 |
| --- | --- | --- |
| Update control | Deploy `managed-updates.mobileconfig` from the release on the device channel, or force the Boolean `OrganizationManagesUpdates` to `true` in `com.clarkdickens.canary`. | Set `OrganizationManagesUpdates` to `1` as `REG_DWORD` in the 64-bit view of `HKLM\SOFTWARE\Policies\Canary`. Apply in the device context. |
| Verify after quit and reopen | **Settings → Updates** shows **Your organization manages Canary updates.** | **Settings → Updates** shows the same message. |
| Deliver an approved update | Replace the DMG in device management and verify the detected version. | Assign the approved MSI as an upgrade in the user context. Verify detection and the sidebar version. |

With this setting active, Canary skips its version requests and in-app upgrade offers. If employees own updates, leave it unset. When Canary is running, the default is a daily version check, and the user can select **Check now** or choose when to install a signed upgrade. [Network endpoints](security-and-privacy.md#network-and-updates) · [Microsoft Intune custom Apple profiles](https://learn.microsoft.com/en-us/intune/device-configuration/templates/configure-custom-settings-apple)

## Pilot and acceptance checks

| Check | What to verify before expanding |
| --- | --- |
| Install and upgrade | The deployment tool detects the correct package in the correct context. The user can start Canary after a clean install and an upgrade. The sidebar shows the approved release and the user’s folder and nudge settings survive the upgrade. |
| Review and coverage | Run the sample nudge, save a fictional DOCX to a watched folder, and test live Word, Excel and PowerPoint review if planned. Test Office Online and cloud-only or protected items to confirm the expected manual or partial review. |
| Outlook | Test the actual Outlook client and compose surface you plan to support. Check a fictional unsent draft, a saved message with an attachment and a message with an attachment that requires separate review. |
| Microsoft Purview labels | Confirm users see labels published for their role and the correct file or email scope. On a disposable item, test a recommended label, an existing sufficient label, an Office justification prompt if applicable, and readback and persistence after saving. |
| Notification and permissions | Verify each configured level, a low-score routine item and the expected OS permissions. Compare Canary’s recommendations against a held-out set of representative routine and sensitive examples reviewed by your organization. Record unexpected nudges, missed cases and partial reviews. |
| Operations | Record the release and package digest, OS and Office builds, managed settings applied and the internal support owner. Exercise diagnostics and reversion on the pilot before widening the assignment. |

A Preview release can differ across Office builds and tenant settings. Confirm the workflows you intend to support before making Canary part of a standard desktop image.

## Revert a change or remove Canary

- **Policy change:** Reassign the previous known-good `PolicyJSON` or withdraw the managed setting, then quit and reopen Canary. Verify the levels, notifications and mappings in Settings. [Managed policy](policy.md#verify-or-revert-a-policy)
- **Return updates to users:** Withdraw the Mac update profile or remove the Windows `OrganizationManagesUpdates` DWORD. Quit and reopen Canary and verify **Check now** returns. The user’s prior automatic-check preference is available again.
- **Pause a rollout:** Halt the wider assignment and keep the approved release with your deployment records. The Windows MSI blocks an in-place downgrade. If an earlier version is required, validate uninstall and reinstall with the older signed package and verify preferences and policy on the pilot before proceeding.
- **Remove the app:** Quit Canary first. On Mac, remove the app through MDM or from Applications on an unmanaged Mac. For a managed Windows MSI, use the app’s uninstall assignment in the same user context, or **Settings → Apps → Installed apps** on an unmanaged PC. For portable Windows, remove its extracted folder and any Startup shortcut you created. Withdraw the managed Canary settings if they are no longer needed.

[releases]: https://github.com/clarkdickens/canary-support/releases
