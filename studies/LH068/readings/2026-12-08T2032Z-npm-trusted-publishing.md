# npm's documentation on trusted publishing, one one-off read (row LH068-tabulator)

- URL: https://docs.npmjs.com/trusted-publishers (redirected to https://docs.npmjs.com/trusted-publishers/)
- Read: 2026-12-08T20:32:42Z, one GET through scripts/lh_fetch.py, `access='oneoff'`, LIGHTHOUSE_PROVIDER=anthropic, by the Research run 2026-12-08T203000Z-anthropic-research. robots.txt at docs.npmjs.com answered 404 (no rules); `keep_decision` allowed a copy, but none is kept, since only the facts below are needed.
- Status 200, 620,253 bytes, sha256 dff5394f09581bc9746a7aebc80c50b311efc330b89a6d800a2a694beebba61e.

## What it says (observation)

- The page does not mention `_npmUser`, a `trustedPublisher` key, or what a packument records about who published a version by trusted publishing. Searched in the extracted text: "_npmUser" 0, "trustedPublisher" 0, "npmUser" 0 matches.
- It says that when a package is published by trusted publishing from GitHub Actions or GitLab CI/CD, "npm automatically generates and publishes provenance attestations for your package", only when publishing via trusted publishing (OIDC), from a public repository, a public package; "Provenance generation is not supported for private repositories".
- It says the npm CLI "authenticates automatically using your CI/CD provider's OIDC identity".

## Decision for the brief

The brief treats a `trustedPublisher` key as a boolean meaning the version's document names a trusted publisher, leaves such versions out of span detection and reports them apart, since such publishing "may record a shared service identity rather than an account". The documentation read does not say what the key means for `_npmUser`, so it does not differ from the brief's handling, and the brief is not amended (the row's condition was to amend only if it differs). What the key means in a packument stays **not established from npm's documentation**. Its statement that trusted publishing from public repositories generates attestations is consistent with the brief's "service-like" class (never a current maintainer, all versions attested), and changes nothing.

Not read: the pages it links ("About npm provenance", "API documentation for exchanging OIDC ID token for npm registry", the OpenSSF specification).
