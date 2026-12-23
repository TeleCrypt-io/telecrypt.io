---
title: Privacy
description: What we collect, why, and who can see it.
---

TeleCrypt.io operates a Matrix service for the `telecrypt.io` domain. Matrix IDs
remain `@user:telecrypt.io`; the public service endpoint is
`https://backend.telecrypt.io`.

## Who this covers

This policy describes what we collect through that service, why, and who can see it. It does not cover other Matrix homeservers or clients -- Matrix is an open protocol, and a different server or client has its own practices.

## What we collect, and why

Account data: a Matrix ID (your username), an email address and a password managed by
Matrix Authentication Service (MAS). Registration requires email verification in both the
browser and the supported `telecrypt-io register` CLI. People set their password in MAS;
the CLI generates one and saves it in a private local file. The CLI keeps OAuth access
and refresh tokens in its private profile. Email password recovery is currently unavailable.

Billing data: paid subscriptions use Dodo Payments. To create checkout, we send Dodo your
billing email, country, account localpart as the customer name, Matrix ID as subscription
metadata, and selected product. Dodo processes the payment and billing details you provide
in its hosted checkout. Cashier retains customer, subscription and payment identifiers,
subscription status and related billing records to manage paid access, refunds and reconciliation.

Operator reporting: Janitor sends the operator a daily signup digest listing Matrix IDs
and account creation times from the preceding 24 hours. It includes accounts without an
email address, such as older accounts; the digest does not include email addresses,
passwords, messages or files. This is a rolling window at each run, so a delayed run can
omit older signups.

Session data: each device you connect gets a device ID, and we log the IP address, user agent, and last-active time for that session. This is standard Matrix homeserver bookkeeping, used to let you manage your own devices and to mitigate abuse.

Messages and files: every conversation is required to use end-to-end encryption (Matrix's
Olm/Megolm protocol). Free accounts cannot upload media. Paid teams share their storage allowance
between their members. Official Storage clients encrypt file and folder names in Matrix room
metadata and encrypt file contents before upload. The server sees opaque media IDs, room membership,
the folder and room hierarchy, and event relationships. Media is stored on Hetzner Storage Box over encrypted SMB3.

## What we don't do

No federation. Most Matrix servers exchange data with thousands of others across the public Matrix network; telecrypt.io doesn't. Federation is fully disabled, so nothing you send is replicated to any other homeserver.

No bridging to third-party chat networks, and no third-party bots or widgets with standing access to your rooms.

No third-party analytics or tracking cookies on our website.

No sale of personal data or ad tracking.

## Security

Public client traffic uses TLS. For encrypted rooms, the homeserver stores and relays ciphertext rather than message plaintext.

## Your data, your control

You can view and manage your account and devices with any compatible Matrix client. For the exact export scope and encrypted-content limits, see [/export.txt](/export.txt).

To request account deletion, email support@telecrypt.io. Messages you sent to other people may remain visible to them afterward.

## Suspension, removal and retention

A never-paid Free account is due for suspension after 48 hours without paid membership.
Loss of paid membership, including a successful refund, gives each former member 14 days
of individual former-plan benefits before suspension is due. Pending or failed refunds
do not start that grace period.

Suspension retains the account and stored files. You can still sign into Plan, read and
download retained content, and delete your own Storage files, but cannot message, join
rooms or upload. Paid recovery before permanent removal starts restores service without
restoring former team memberships; storage limits still apply. Login alone does not
postpone removal.

The unpaid-account policy makes an account eligible for permanent removal after 90 days
of continuous, confirmed suspension, measured from confirmed suspension rather than signup,
departure or a failed suspension attempt. Maintenance runs perform due work rather than
guaranteeing action at an exact deadline.

Permanent removal deactivates the MAS identity. After Cashier observes Synapse account
deactivation, it deletes remaining uploaded media, clears charged storage usage and removes
team membership. Cleanup failures remain pending for retry; MAS deactivation alone does
not mean file cleanup has finished. Accounts already deactivated through MAS enter cleanup
without waiting for the unpaid-suspension interval.

Deleting a Storage file uses a synchronous owner-authenticated operation to remove its
encrypted bytes and thumbnails before the client redacts the attachment event. These
steps are separate: a failure can leave bytes already deleted while metadata or the event
still remains. Retry with the original file identifiers; event redaction alone does not
erase stored media.

Account removal is not a purge of room history, messages held by other participants,
or every account and billing record. Lifecycle and billing records remain for service
administration and payment reconciliation; this policy does not promise a fixed expiry
for those records or deletion of Dodo's records when a TeleCrypt account is removed.

## Children

TeleCrypt isn't directed at, and shouldn't be used by, anyone under 18.

## Contact

Questions, deletion requests, or security concerns: support@telecrypt.io.
