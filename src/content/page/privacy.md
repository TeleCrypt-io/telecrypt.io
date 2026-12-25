---
title: Privacy
description: What we collect, why, and who can see it.
---

TeleCrypt.io operates a Matrix service for the `telecrypt.io` domain. Matrix IDs remain `@user:telecrypt.io`; the public service endpoint is `https://backend.telecrypt.io`.

## Who this covers

This policy describes what we collect through that service, why, and who can see it. It does not cover other Matrix homeservers or clients — Matrix is an open protocol, and another server or client has its own practices.

## What we collect, and why

Account data: a Matrix ID (your username), a verified email address, and a password managed by Matrix Authentication Service (MAS). Registration requires email verification in both the browser and the standalone `telecrypt-io` CLI. Email password recovery is currently unavailable.

Billing data: only team owners purchase paid subscriptions. Checkout and self-service billing management run directly on Dodo Payments (static Payment Links and Dodo Customer Portal). When a signed-in owner clicks Buy in Plan (`https://plan.telecrypt.io`), Plan saves a random one-time checkout reference in the owner's private Matrix account data and attaches the owner's Matrix ID and that reference to Dodo's checkout link. If an account is already billing-locked and cannot sign in, Plan also offers a signed-out unlock checkout that sends only the owner's Matrix ID; Cashier then verifies that Dodo's paying customer email matches a verified email address on that user's MAS profile before binding and unlocking. TeleCrypt runs no custom billing database and never sends team member rosters to Dodo: on Dodo's signed webhook, Cashier verifies the reference or verified-email match, stores only the Dodo subscription identifier on the owner's Synapse account, and updates the owner's plan tier. TeleCrypt account removal does not delete records held by Dodo Payments.

Operator reporting: when configured for an environment, Janitor sends the operator a daily signup digest listing Matrix IDs and account creation times from the preceding 24 hours. The digest never includes email addresses, passwords, messages, or files.

Session data: each signed-in device receives a device ID, and standard Matrix session metadata (IP address, user agent, last-active time) is retained so you can manage your devices and mitigate abuse.

Messages and files: every conversation and Storage vault must use end-to-end encryption. Free accounts cannot upload media. Paid teams share their storage allowance across mutually consented members. Each Storage vault is one encrypted Matrix room; official Storage clients encrypt file contents, filenames, and logical paths before upload. The server sees opaque media IDs, room membership, and event relationships. Media is stored on Hetzner Storage Box over encrypted SMB 3.1.1.

## What we don't do

No federation with external Matrix servers.

No bridging to third-party chat networks, and no third-party bots or widgets with standing access to your rooms.

No third-party analytics, tracking cookies, ad tracking, or sale of personal data.

## Security

Public client traffic uses TLS. For encrypted rooms, the homeserver stores and relays ciphertext rather than message plaintext.

## Your data, your control

You can view and manage your account and devices with any compatible Matrix client. For export scope and encrypted-content limits, see [/export.txt](/export.txt).

You can deactivate your own account in MAS account settings, or email support@telecrypt.io for deletion assistance. When an account is deactivated, Janitor automatically purges its remaining uploaded media on its next sweep. Messages you sent to other people may remain visible to them afterward.

## Suspension, removal and retention

Unpaid accounts without an active paid plan or mutual paid team membership are locked after 48 hours. When a paid subscription ends (cancellation at period end, expiry, `on_hold`, or a verified refund), there is no separate TeleCrypt billing grace period beyond Dodo's built-in payment recovery window: the account reverts to Free and unpaid lifecycle rules apply.

An account continuously locked for unpaid status becomes eligible for permanent removal after 90 days (measured from MAS's native lock timestamp). Before permanent removal, fixing payment on an existing subscription in Dodo Customer Portal — or purchasing a paid plan through Plan's signed-out unlock flow using the verified email address registered on your TeleCrypt account — restores the paid tier and clears the billing lock immediately; deliberate operator security locks are separate and are never cleared by payment.

Permanent removal deactivates the MAS identity and deletes remaining uploaded media from Synapse and Storage Box.

Deleting a Storage file removes its encrypted media bytes and thumbnails synchronously through an owner-authenticated endpoint before the client redacts the encrypted attachment event. Because those steps are separate, a partial failure stays visible and retryable with the original identifiers; event redaction alone does not erase stored media bytes.

Account removal does not purge room history already held by other participants or delete external payment records held by Dodo Payments.

## Children

TeleCrypt isn't directed at, and shouldn't be used by, anyone under 18.

## Contact

Questions, deletion requests, or security concerns: support@telecrypt.io.
