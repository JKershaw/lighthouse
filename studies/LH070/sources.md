# LH070 sources

Five of the ten reads the brief allows, all on 22 December 2026, each an anonymous git read of a public repository through the session's git route, held in a scratch directory and not kept here. The robots gate, asked at 15:12 UTC, answered allowed for github.com because its robots.txt answered 403 ("no rules"); that 403 may be this session's network rather than GitHub, so GitHub's own rules were not read. No code was run. Hashes are SHA-256 of the file at the commit.

| Id | Repository | Read (UTC) | Commit (its date) |
| --- | --- | --- | --- |
| R1 | pypi/infra, history since 1 February 2026 | 15:13:11 | 11bcee08588bc5cbf4c6b19efba9e456f19d5a58 (21 December 2026) |
| R2 | pypi/infra, two commits further back | 15:13:43 | to 70ec28174c58449fe86843533e955cf0181392cf (5 December 2025) |
| R3 | pypi/linehaul-cloud-function, history since 1 February 2026 | 15:13:43 | 9889139a44193134ec8bb4a57b4f4b6284d12955 (9 December 2026) |
| R4 | pypi/warehouse, latest commit only | 15:13:52 | 009f42d691cc8b30169f0c95fd4a0cf7dd6a31cd (18 December 2026) |
| R5 | ClickHouse/clickpy, latest commit only | 15:13:57 | 9476c90241dd089327b54c8f37315caf48b7d6df (12 November 2026) |

The brief's items 5 to 7 (PyPI's quarantine post, the deletion proposal, four spare reads) needed no separate read: PyPI's blog and user documentation are files in R4. The deletion proposal was not read.

## Files the record rests on

| Id | File | SHA-256 (first 16) | What it says |
| --- | --- | --- | --- |
| R1a | terraform/file-hosting/vcl/files.vcl | 8de94f0ffb1b95b3 | The logging condition, lines 659 to 696: "Match the three extensions PEP 527 allows for upload instead"; `(req.request == "GET" \|\| req.request == "OPTIONS")`; `http_status_matches(resp.status, "200,206")`. The project, version and type come from the response's `x-pypi-file-*` headers, copied from the stored object's metadata (lines 569 to 574). Lines 129 to 143: an OPTIONS request is answered 204 or 405 |
| R1b | terraform/file-hosting/fastly-service.tf | cd242356a77497e2 | The network's default logging to linehaul is switched off ("We actually never want this to log by default, we'll manually log to it in our VCL") |
| R1c | terraform/config.tf, terraform/main.tf | 40d52b1e1134a7b4, b897f8018dfa991b | The configuration is bound to a hosted Terraform workspace, `pypi-infra`; linehaul logging is on for the production file host |
| R1d | commits 260c044 (24 August 2026, 15:04 UTC) and 35dbb38 (9 October 2026, 16:32 UTC) | | "chore: only count downloads for the actual artifacts (#242)"; "Log HTTP fields for linehaul downloads (#254)" |
| R1e | terraform/file-hosting/main.tf | 1612baaa06ce15c7 | The storage buckets; the one lifecycle rule moves archived files to cheaper storage, and none deletes |
| R3a | main.py, linehaul/events/parser.py, README.md, cloudbuild.yaml | a825a25be7d473a4, 394ddfeddc5faa1f, 7f96d2b4fae96d4e, e12ee98940c4982b | The parser is byte for byte LH013's copy; the loader differs in one monitoring setting. "These functions auto-deploy on merge to the `main` branch" |
| R4a | docs/blog/posts/2026-08-31-download-counts.md (published as a PyPI blog post dated 31 August 2026, by Mike Fiedler) | c4030a45998a75be | See the record |
| R4b | warehouse/utils/project.py | d616466d8559487c | Line 371, in the function that removes a project: "TODO: We don't actually delete files from the data store. We should add some kind of garbage collection at some point." |
| R4c | warehouse/packaging/interfaces.py, services.py | 4dc31fff0063b6b4, e9d849e04d0ce5b6 | The file-storage interface has get, get_metadata, get_size and store, and no way to delete |
| R4d | warehouse/packaging/utils.py | 557db35ae7969604 | The index leaves out quarantined projects' and releases' files |
| R4e | docs/user/using-pypi/pypi-basics.md; docs/user/about/security-and-internals.md | 44b2cad0f27ac046, 2479e59d9a6ce583 | "cannot be installed by package installers ... and is excluded from PyPI's search results and index APIs"; "A quarantined project cannot be downloaded" |
| R4f | docs/blog/posts/2024-12-30-quarantine.md | 1e2b32c372726609 | "Project is not installable (hidden from simple index) while in quarantine" |
| R4g | warehouse/forklift/legacy.py | f23fbbbe1cb26e46 | At upload, the metadata file is stored with the same project, version and type labels as the package file |
| R4h | warehouse/manage/views/\_\_init\_\_.py | 8559cb7ae87c214e | An owner's deletion of a project, release or file removes database rows |
| R5a | scripts/load.sh, day-fix.sh | fafb1aa72e7a1df0, 050326c7b83930d8 | The import turns each source row into one row, with no filter; it doesn't carry a status |

## Reused from the repository

LH013's copies of the parser, loader, packaging guide and ClickPy README (read 2 and 10 November 2026) and its list of ClickPy's columns; LH011's daily totals (data/daily_totals_a.csv and _b.csv, read 28 September 2026); LH056's analysis/m3_index.csv.
