# 03 — Encryption technical statement (English)
Status: TECHNICAL BASELINE VERIFIED; EXPORT CLASSIFICATION NOT DETERMINED.

Product: Agora; target iOS release 2.1.70 (not yet inspected).
Evidence: original 2.1.68+69 source archive at commit 3b8b65be4a9c258605bda9db82d7cfb84e75b3db.

The inspected source includes application-layer cryptography for communication. The implementation in lib/crypto/e2ee.dart describes ECDH over P-256 for identity/key agreement and AES-256-GCM for authenticated encryption. The code contains HKDF parameter initialization, GCM encryption/decryption and a streaming AES-GCM implementation for large-file processing. pubspec.yaml declares PointyCastle ^3.9.1, flutter_secure_storage ^9.2.2, and web3dart ^2.7.3. The exact deployed dependency versions, all cryptographic use cases, and production protocol scope require final-source verification.

| Algorithm/component | Source evidence | Purpose |
|---|---|---|
| ECDH P-256 | e2ee.dart lines 2,19,73,98 | Key agreement / public key representation |
| HKDF | e2ee.dart line 147 | Derivation; confirm exact digest/configuration in final source |
| AES-256-GCM | e2ee.dart lines 158–188,196–222 | Authenticated encryption/decryption and streaming |
| PointyCastle | pubspec.yaml line 45 | Cryptographic implementation outside Apple OS |
| Secure storage | pubspec.yaml line 49 | Dependency declared; actual key storage paths must be checked |
| Other crypto | web3dart dependency and wallet source present | Inventory final enabled functions; do not omit from declaration |

## App Store questionnaire decision
Uses encryption: YES based on baseline. Do not claim it uses only Apple OS encryption, HTTPS only, no encryption, or exempt encryption before classification. Standard algorithm use is not sufficient by itself to determine whether export documentation is required. Publisher/qualified compliance owner must determine actual applicable exemptions, territories, French declaration or other documentation if required, and Info.plist ITSAppUsesNonExemptEncryption value. Do not set it mechanically. This statement is not a CCATS, filing, government authorization, or signed legal certification.

References: https://developer.apple.com/help/app-store-connect/manage-app-information/overview-of-export-compliance
https://developer.apple.com/help/app-store-connect/reference/app-information/export-compliance-documentation-for-encryption/
