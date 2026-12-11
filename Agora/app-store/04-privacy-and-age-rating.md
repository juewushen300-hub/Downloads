# 04 — App Privacy and age rating worksheet
DRAFT — not a final Apple privacy nutrition label. The owner's newer data collection/retention/deletion document must be read, and final client + server + SDK behavior checked. Permissions alone do not establish data collection.

For every data type, confirm whether data leaves the device and is retained beyond servicing a real-time request, the purpose(s), whether linked to an identity, whether used for tracking, third-party sharing, retention and deletion. Unknown is not No.

| Candidate Apple data type | Why to inspect | Collection / linkage / tracking |
|---|---|---|
| User ID | Account identity, profile and sign-in | Pending |
| Device ID | Push token and SDK identifiers | Pending |
| Name, email, phone | Profile/contact/support fields, if any | Pending |
| Contacts | Contact discovery/address book, if accessed | Pending |
| Emails or Text Messages | Direct/group message transport and retention | Pending |
| Photos or Videos | Posts, messages, uploads, camera/photo permissions | Pending |
| Audio Data | Voice messages/call handling | Pending |
| Other User Content | Community posts, reports, attachments | Pending |
| Precise / Coarse Location | Location permission present in baseline | Pending |
| Product Interaction / Other Usage Data | Analytics, activity or SDK telemetry | Pending |
| Crash Data / Performance Data / Other Diagnostic Data | Logs, diagnostics and SDKs | Pending |
| Financial / payment / purchase data | Older source contains wallet features; final behavior unresolved | Pending |
| Other Data | IP addresses, security logs, moderation metadata | Pending |

Do not equate encryption with absence of collection. Do not infer third-party non-collection or no tracking from source alone. Verify privacy policy covers actual processors, purposes, retention/deletion, rights and contact information. Privacy URLs supplied by owner but not opened successfully: https://agorachat.online/privacy and https://agorachat.online/support.

## Privacy manifest implementation checklist
- Inventory final dependency tree and native frameworks; determine third-party manifests and required signatures.
- Inspect final app and SDK PrivacyInfo.xcprivacy, tracking declarations/domains, collected data, required-reason API categories and valid reasons.
- Add only declarations substantiated by final code and SDK documentation. Do not create a dummy empty manifest or choose unsupported reasons.

## Age rating / safety
Made for Kids: proposed No. Final rating determined by Apple questionnaire, not guessed.
- Messaging/chat: inspect direct and group interaction; report actual availability.
- User-generated content: inspect community/feed, moderation, reporting, blocking and contact mechanisms.
- Unrestricted web access: determine whether embedded browser/DApp access is reachable in final build.
- Financial, gambling, advertising, paid features: verify actual availability, do not assume absent.
- Sexual, violent, profanity, substance, fear and other content descriptors: determine from actual app controls and accessible content.
- Age assurance, parental controls, user safety and content moderation capabilities: document actual implementation.
- Verify real account deletion from inside the app, including server-side deletion/retention, confirmation, and any disclosed cancellation period.
References: https://developer.apple.com/app-store/app-privacy-details/
https://developer.apple.com/app-store/review/guidelines/
https://developer.apple.com/help/app-store-connect/reference/app-information/age-ratings-values-and-definitions
