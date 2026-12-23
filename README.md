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
The Pages workflow repeats lint, Astro checks, build and generated-site validation with
read-only repository permissions, then validates the released archive separately. Only
the final deployment job receives Pages write and identity-token permissions.

Use `pnpm run lint`, `pnpm run check`, `pnpm run build` and
`python3 scripts/validate-generated-site.py dist` to validate locally. The generated-site
check verifies required routes, metadata and local assets referenced by HTML and CSS.
`pnpm run format` uses Biome for supported code and Prettier for Astro and YAML;
code uses tabs, while YAML, Markdown and Python use spaces as defined in `.editorconfig`.
