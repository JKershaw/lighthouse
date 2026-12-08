# LH059 first reread, 8 December 2026 (row LH059-read-2026-12-08)

**In short.** Unreviewed. Amazon's post, the flaw's advisory and its CVE record were read again, one GET each. Nothing meaningful changed since the first read of 25 November: the post's text and its published and modified dates are the same, the CVE record is byte-identical, and the advisory was again behind the session proxy's wall, so its dates (E3) stay unread.

Read under [the brief](../../brief.md), protocol 0.1, "Rereads", in the default strict robots mode (recurring collection; `access` is `null` in the log), `LIGHTHOUSE_PROVIDER=anthropic`, by the Watch run 2026-12-08T141000Z-anthropic-watch in Claude Code, 8 December 2026 from 14:12 UTC by the collector's clock. Collector: [collect_reread.py](../../collect_reread.py), which reuses [collect_read1.py](../../collect_read1.py) with the access mode switched to strict. No new document, no search, no link followed. Three GETs (robots.txt fetches not counted).

## Files

- `fetch_log.jsonl`: one line per request, UTC times, URL, status, bytes, sha256 of the bytes received. `robots/`: the gate's answer per document (all three allowed in the strict mode).
- `derived/D1.json`: the comparison with read 1. No body kept at a reread: read 1's retained text ([D1.txt](../read-2026-11-25T1415Z/D1.txt)) is the earliest version.
- `derived/D2.json`: the wall.
- `derived/D3.json`: the brief's fields, extracted by the collector.

## What was found (unreviewed)

- **D1, Amazon's post.** HTTP 200, 1,571,638 bytes, the same length as read 1 but a different sha256 (93642f86... against 4bb11ce7...), so some bytes changed. As extracted text, 191 non-blank lines at both reads; the only two lines that differ are lines 103 and 104, which in read 1's retained text each carry one "[detail withheld by Lighthouse]" marker: the two mechanism passages read 1 withheld by hand. This read applied only the pattern withholding, so those lines differ by construction; that they are otherwise unchanged was not checked word by word, and they are not quoted here. Page dates: `article:published_time` and `article:modified_time` both 2026-11-20T10:30:13-07:00, `Last-Modified` header Fri, 20 Nov 2026 17:30:16 GMT, all as at read 1. Observation: no meaningful text or dated-field change between 25 November 14:16 UTC and 8 December 14:12 UTC, outside the two withheld lines.
- **D2, the advisory.** HTTP 403 from the session's GitHub proxy on api.github.com, the same 249-byte message as read 1 (same sha256). A wall; not retried and no other route tried. E3 stays unread; the before-8-September question stays incomplete for the advisory.
- **D3, the CVE record.** HTTP 200, 3,037 bytes, sha256 6e449c35..., byte-identical to read 1. `datePublished` 2026-11-20T18:31:38Z and `dateUpdated` 2026-11-24T14:43:54Z, unchanged.

## For the next steps

The last reread is due 15 December (row LH059-read-2026-12-15), then the closure. Read 1's open question (whether a reread may try another route to GitHub's advisory, and whether D6 can be read from this container) was not decided by 8 December, so this reread used the brief's first route only.
