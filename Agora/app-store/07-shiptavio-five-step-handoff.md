# Shiptavio — five-step submission handoff / 五步填表
Updated 2026-12-11. Not submitted. Use the live dashboard labels where they differ; authenticated guide remains inaccessible.

## 1. App information
Name: Agora; app ID: agora-chat; framework: Flutter; iOS only. Proposed audience: not made for children. Encryption: yes (application cryptography in baseline); exemption classification unresolved. Content rights: owner attestation required. Privacy: https://agorachat.online/privacy (owner-supplied URL, not verified). Support: https://agorachat.online/support (email pending). Terms: https://agorachat.online/terms. Bundle ID baseline: dev.agora.agoraApp; publisher must confirm before allocation. See 01 and 03.

## 2. Source
Upload the actual final Flutter project ZIP, not the enclosing Downloads repository or the IPA. Public guide accepts a project ZIP up to 200 MB, or a repository containing the project; iOS binary alone is not accepted. Include lib, assets, vendor dependencies, pubspec.yaml/lock and native iOS project. Exclude generated build and VCS directories from the handoff; check private inputs and keep them on an authorized channel. Exact baseline command: `flutter build ios --release --no-codesign --dart-define=API_BASE="$API_BASE_URL"`. Publisher sets actual verified production HTTPS endpoint, Flutter toolchain and signing. No dummy URL. Since April 28, 2026 Apple requires Xcode 26+ / iOS 26+ SDK; the deployment target is a separate setting. Root ios/Podfile is absent in old ZIP; confirm the actual dependency integration (CocoaPods or supported Swift Package Manager), do not assume build succeeds. See 08 and tools/.

## 3. Store listing
Use 01's English draft only for the actual matching communication edition. Name and subtitle max 30 characters each; keywords max 100 bytes; description max 4,000 characters; promotional text max 170 characters. Category candidate Social Networking. Supply genuine 1024x1024 opaque icon and actual screenshots. Existing five 1179x2556 files match Shiptavio's listed phone size and Apple's medium Dynamic Island size. Tablet support in baseline requires actual 13-inch iPad screenshots. Use tools/release_inventory.py to extract unchanged assets locally from the source ZIP, then review visible content and final UI before upload. See 02. Apple screenshot requirement page also describes a large-display requirement when the large Dynamic Island image is absent; confirm the publisher's exact media slots and capture matching real-device images if needed.

## 4. Compliance
Populate privacy and age answers only from final source + actual server and processors (04). Record all external services, regions, production HTTPS behavior, genuine account deletion and user-content moderation. For rights and publishing consent, the real rights holder must approve; no pre-ticked unknown answers. Shiptavio explicitly excludes cryptocurrency/financial trading and paid apps/IAP/subscriptions. Existing source has wallet login, wallet services and a DApp browser; the current archive is not an established eligible release. Obtain eligibility confirmation before paying, or prepare a genuinely eligible edition by separate scope decision. Do not hide functionality or bypass review.

## 5. Review and submit
Confirm exact build number, bundle identity, listing, real support/review contact, test access, rights and publisher consent. Keep reviewer credentials private, use isolated zero-value test identity and provide second account if required. Publisher may request real-device recording; capture from launch through sign-in, messaging, account deletion, report and block. Submission and payment not performed. Apple approval is external.

## Sources (read 2026-12-11)
- https://shiptavio.com/how-to-submit
- https://shiptavio.com/prohibited-apps
- https://shiptavio.com/guides/flutter-publishing
- https://developer.apple.com/help/app-store-connect/reference/app-information/screenshot-specifications
- https://developer.apple.com/support/upcoming-requirements/requirement-20260428a/
- https://developer.apple.com/app-store/review/guidelines/
