# 05 — Reviewer handoff, content rights and eligibility
PUBLIC-SAFE DRAFT. Do not put credentials or personal contact details in Git.

## Publisher eligibility inquiry (English, ready to send)
Hello Shiptavio team,

We would like to publish Agora on iOS. Agora is a Flutter communication app with direct/group messaging, voice/video calls and community features. The existing source also contains a wallet-based identity mechanism and wallet/transaction/exchange-related functionality. We are not requesting financial licensing work at this stage. Could you confirm whether the existing app is eligible, or whether you would accept a separate genuinely communication-only build with financial functions removed and a non-financial sign-in mechanism? Please confirm the exact requirements for supported identity methods, user-generated content, encryption documentation, iPad assets, build handoff and reviewer access before we purchase or submit.

Thank you.

## Reviewer notes — proposed, not verified
The owner reports sign-in through an import/recovery-phrase flow instead of a password. Use a newly created isolated test identity with no real funds or personal data. Provide credentials privately in the publisher's reviewer-access field; never reuse exposed credentials. Include exact navigation and a second test identity if needed for chat and calling. Confirm production-like backend is available to reviewers and that the test flow does not depend on real transactions.
Review paths to document from the actual build: sign in; send/receive message; group chat; voice/video call; report content/user; block/unblock; locate in-app account deletion; find privacy policy/support. Do not assert these paths work until verified.

## Content rights / authorization
Owner must supply the genuine rights holder's name and evidence of ownership/license (including rights to modify, publish through the publisher, use name/logo and third-party content, and publicly distribute source if permitted). Check third-party license notices, fonts, images and SDK obligations. Do not sign a declaration on the owner's behalf or claim that a public repository grants commercial rights.
History: prior App Store record not established; if an existing record exists, confirm ownership, transfer requirements and bundle identifier with publisher.
Private contact fields: legal publisher/customer name, support email, review contact name/email/phone. These must be real and privately supplied.

## Scope
Financial licensing deferred by owner; product eligibility remains unresolved. Do not hide functionality solely during review or misrepresent the existing wallet-enabled build. If publisher rejects it, use a genuinely compliant build or another eligible publisher. No approval, payment, or submission has occurred.
