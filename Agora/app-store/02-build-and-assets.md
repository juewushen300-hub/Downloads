# 02 — Source, build and asset evidence

## Actual inspected archive
Paths relative to AgoraPublish-master/ within the repository ZIP.
| Item | Observed evidence |
|---|---|
| pubspec.yaml lines 1,16–18 | agora_app; 2.1.68+69; Dart >=3.4.0 <4.0.0 |
| ios/Runner.xcodeproj/project.pbxproj lines 353–376, 481–558 | iOS deployment target 15.0; device family 1,2; bundle identifier dev.agora.agoraApp |
| build_ipa.sh line 38 | flutter build ios --release --no-codesign --dart-define=API_BASE="$API_BASE_URL" |
| ios/Runner/Info.plist | camera, microphone, photo library read/write, local network, location, Face ID usage keys; background modes |
| PrivacyInfo.xcprivacy | No matching path in inspected archive; native SDK manifests may be supplied by dependencies at build time |
| IPA / docs/ | No IPA or docs/ entries in old ZIP |

## Asset metadata (decoded PNG headers)
| File | Dimensions | Color |
|---|---|---|
| images/icons/icon_1024x1024.png | 1024 × 1024 | RGB (PNG color type 2) |
| images/iphone_screenshoot/1.png | 1179 × 2556 | RGB |
| images/iphone_screenshoot/2.png | 1179 × 2556 | RGB |
| images/iphone_screenshoot/3.png | 1179 × 2556 | RGB |
| images/iphone_screenshoot/4.png | 1179 × 2556 | RGB |
| images/iphone_screenshoot/5.png | 1179 × 2556 | RGB |

The five files match an Apple accepted iPhone medium-display pixel size. Pixel content, branding, personal data, actual final UI and any PNG transparency chunks have not been reviewed. Latest assets not verified. The original target supports iPad; provide actual 13-inch iPad screenshots (2064 × 2752 or 2048 × 2732, orientation may vary) unless the publisher explicitly approves an appropriate iPhone-only target and code is adjusted accordingly. No fabricated or stretched tablet screenshots.

## Publisher build handoff
From final Flutter project root, using a compatible publisher-provided Flutter/Xcode/CocoaPods toolchain:
```sh
flutter --version
flutter pub get
flutter build ios --release --no-codesign --dart-define=API_BASE="$API_BASE_URL"
```
This is a baseline command, not a successful build record. Use actual public HTTPS API_BASE from the final build guide, not an assumed domain or a private credential. Validate dependency pins, native pod configuration, entitlements, push notification capabilities, privacy manifests, permission purpose strings, release ATS settings and application identifiers. Confirm signing and required SDK versions with the publisher. Final distribution archive/signing is publisher-managed if its service accepts the app. An unsigned IPA is not an App Store submission-ready signed archive.

Apple reference: https://developer.apple.com/help/app-store-connect/reference/app-information/screenshot-specifications
