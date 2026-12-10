# TeleCrypt.io

The static public website for TeleCrypt.io, published at
[`https://www.telecrypt.io/`](https://www.telecrypt.io/). It includes the landing, pricing,
technology, About, support, privacy and data-export pages, plus the machine-readable
[`llms.txt`](https://www.telecrypt.io/llms.txt).

See [`LICENSE`](./LICENSE) and the files under [`LICENSES/`](./LICENSES/) for the applicable
licenses and attributions.

GitHub Actions runs Astro checks, lint and the build for main pushes and pull requests.
An annotated `www-v<package-version>` tag publishes the tested site archive with a native
GitHub artifact attestation. Dispatch `release.yml` at that tag for an authorized Pages
promotion; it downloads the archive and verifies the attestation before publication.
