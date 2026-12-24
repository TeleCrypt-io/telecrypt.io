---
title: Technology
description: How the transport works, and why it's secure.
---

## The protocol: Matrix

TeleCrypt runs on Matrix, an open standard for real-time communication. A conversation or storage vault lives in a "room" — a replicated, append-only graph of events. Clients send events to a homeserver; the homeserver orders them, persists them, and delivers them to participants.

TeleCrypt runs unmodified upstream Synapse for the `telecrypt.io` domain. Matrix IDs are `@user:telecrypt.io`; clients reach the public API at `https://backend.telecrypt.io`.

## End-to-end encryption

Every conversation and storage vault is required to use end-to-end encryption (`m.megolm.v1.aes-sha2`). Matrix uses Olm to establish per-device sessions and Megolm to encrypt room events. Keys are generated and held by clients; the homeserver stores and relays ciphertext only.

Each TeleCrypt Storage vault is a single encrypted Matrix room. File contents, filenames, and logical folder paths are encrypted on the client before upload; standard Matrix room metadata such as vault display names, membership lists, and opaque media/event identifiers remain visible to the homeserver. Official Storage clients — Storage Web and the standalone pure-Rust CLI (`telecrypt-io`) — require Decryption Key Safe setup at first use, restrict key delivery to cross-signed devices, and delete physical encrypted media bytes synchronously before redacting the attachment event.

## A closed homeserver

Federation is disabled: TeleCrypt does not exchange room traffic with other Matrix homeservers. Public discovery, MAS registration/authentication, and Matrix client/media APIs remain available; administrative APIs and service health checks stay private.

## Delegated authentication

Login is delegated to the Matrix Authentication Service (MAS, MSC3861). Local Synapse password login and registration are disabled.

Register in a browser at [MAS registration](https://backend.telecrypt.io/register) or headlessly with the standalone pure-Rust `telecrypt-io` CLI from TeleCrypt's GitHub releases:

`telecrypt-io register --homeserver https://backend.telecrypt.io --server-name telecrypt.io --email you@example.com --credentials-file ./account.json`

Both browser and CLI registration require email verification through MAS. The CLI uses a native local SQLite crypto store and OS file locking with no server-side account-factory API.

## Plans, billing and media

Billing checkout and self-service subscription management run directly on Dodo Payments (static Payment Links and Dodo Customer Portal). Standalone static Plan Web (`https://plan.telecrypt.io`) communicates only with standard Matrix and MAS APIs; user browsers never talk directly to the private webhook worker. There is no custom billing database: paid tiers live in native Synapse account state, mutual-consent team membership lives in owner and member Matrix account data, and Synapse's policy module enforces seat caps and live team upload quotas directly on upload.

Uploaded media is stored on Hetzner Storage Box over encrypted SMB 3.1.1 (`seal`). Message rate limits apply uniformly across all plans using Synapse's native controls.
