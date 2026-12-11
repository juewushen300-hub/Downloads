# Source evidence and actual release deltas
2026-12-11. Re-read ZIP central directory and selected DEFLATE files from Downloads main, parent 710cb5551989c2b22beb1b1863c7d1bdf662e415, ZIP blob b13962356503fc2263d38e076e426299a5c132b4. 1,136 entries; source version 2.1.68+69. New 2.1.70 bytes not present in main; Releases empty; two other AgoraPublish repositories found with size zero. Both known workstations offline. No final build executed.

| Source evidence (old version) | Actual finding / required delta |
|---|---|
| ios/ directory listing | Main ios/Podfile absent; vendor example Podfiles are not the app's Podfile. Determine integration from 2.1.70; restore a compatible project configuration if necessary. |
| ios/Runner/Runner.entitlements lines 11,16 | Push notifications and associated domains keys present; publisher must provision actual app capabilities and domain association. |
| ios/Runner/Info.plist lines 55,62,77,89,94,97,100,114 | Camera, local network, background modes, photo library read/write, microphone, location, Face ID declarations. Review purpose strings and actual release use. |
| lib/core/config.dart lines 148–171 | API_BASE build-time config with documented localhost fallback risk; final release must explicitly use verified HTTPS endpoint and avoid development fallback. |
| lib/ui/login/login_page.dart lines 375–408,433–457 | Wallet generation/import and loginWithMnemonic are actual client code, not just an unused dependency. |
| lib/services/wallet_service.dart; lib/services/walletconnect_service.dart; lib/ui/wallet/dapp_browser_page.dart | Wallet-related implementation exists; inspect final reachable functionality and publisher eligibility. |
| lib/ui/me/blocked_users_page.dart lines 3,58 | GET /api/blocks documented and unblockUser called. Does not establish successful server mutation or complete moderation. |
| lib/ui/me/account_data_page.dart; lib/ui/widgets/report_sheet.dart | Files exist. Presence is not proof of account deletion or reporting behavior; inspect final flow and backend outcome. |
| ZIP root | No root LICENSE/COPYING/NOTICE found. Vendor license files exist, including livekit_client, local_notifier, record_linux and tdesign_flutter_icons. Does not prove Agora commercial rights. |
| ZIP iOS native tree | No app PrivacyInfo.xcprivacy path found in baseline; dependencies may contribute manifests at build. Final app bundle and required-reason API inventory remain to verify. |

## Policy and access status
Public Shiptavio how-to-submit and prohibited-apps pages retrieved on 2026-12-11. Authenticated guide and the three Agora privacy/terms/support URLs could not be retrieved by the web reader; this is not proof the websites are down. Publisher policy accepts source for iOS, explicitly excludes cryptocurrency/financial trading and paid app functionality. No eligibility claim, account creation, payment or approval. Apple current SDK baseline: Xcode 26+ with iOS 26+ SDK; iOS 15 deployment target in old archive is not itself an SDK incompatibility.

## Actual remaining product work
Latest source, original release guide and newer privacy/moderation/backend documents, actual iPad assets, final native dependency setup, privacy manifests, real support and review contacts, private reviewer access, ownership/licensing evidence, actual production backend and store declarations. The owner deferred financial licensing; no source feature has been silently removed. Any communication-only edition must be genuine and separately verified. See 07 and 09. Do not upload credentials or internal config here.
