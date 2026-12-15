# LH059 last reread, 15 December 2026 (row LH059-read-2026-12-15)

**In short.** Unreviewed. Amazon's post, the flaw's advisory and its CVE record were read a last time, one GET each, and collection ends here. Nothing meaningful changed since the first read of 25 November: the post's text and its published and modified dates are the same, the CVE record is byte-identical, and the advisory was again behind the session proxy's wall, so its dates (E3) stay unread for the whole study.

Read under [the brief](../../brief.md), protocol 0.1, "Rereads", in the default strict robots mode (recurring collection; `access` is `null` in the log), `LIGHTHOUSE_PROVIDER=anthropic`, by the Watch run 2026-12-15T141000Z-anthropic-watch in Claude Code, 15 December 2026 from 14:11 UTC by the collector's clock. Collector: [collect_reread.py](../../collect_reread.py), unchanged since the 8 December reread. No new document, no search, no link followed. Three GETs (robots.txt fetches not counted). The local copy of D1 used for the comparison was deleted after the derived file was written.

## Files

- `fetch_log.jsonl`: one line per request, UTC times, URL, status, bytes, sha256 of the bytes received. `robots/`: the gate's answer per document (all three allowed in the strict mode).
- `derived/D1.json`: the comparison with read 1. No body kept at a reread: read 1's retained text ([D1.txt](../read-2026-11-25T1415Z/D1.txt)) is the earliest version.
- `derived/D2.json`: the wall, written by the driver from the log in the form of the 8 December reread's (the collector writes no D2 file).
- `derived/D3.json`: the brief's fields, extracted by the collector.

## What was found (unreviewed)

- **D1, Amazon's post.** HTTP 200, 1,571,638 bytes, the same length as at read 1 and at the 8 December reread, with a third sha256 (ac952e57..., against 4bb11ce7... and 93642f86...), so some bytes changed again. As extracted text, 191 non-blank lines at both reads; the only lines that differ from read 1's retained text are lines 103 and 104, the two passages read 1 withheld by hand, with the same lengths as at the 8 December reread (428 and 346 characters against 405 and 138). Whether those lines are otherwise unchanged was not checked word by word, and they are not quoted. Page dates: `article:published_time` and `article:modified_time` both 2026-11-20T10:30:13-07:00, `Last-Modified` header Fri, 20 Nov 2026 17:30:16 GMT, all as at read 1. Observation: no meaningful text or dated-field change between 25 November 14:16 UTC and 15 December 14:11 UTC, outside the two withheld lines; what changed in the bytes was not located.
- **D2, the advisory.** HTTP 403 from the session's GitHub proxy on api.github.com, the same 249-byte message as at read 1 and on 8 December (same sha256). A wall; not retried and no other route tried. E3 stays unread at all three reads.
- **D3, the CVE record.** HTTP 200, 3,037 bytes, sha256 6e449c35..., byte-identical to read 1. `datePublished` 2026-11-20T18:31:38Z and `dateUpdated` 2026-11-24T14:43:54Z, unchanged.

## For the next steps

Collection ends with this read. The closure (LH059-closure) and the record (LH059-record, not before 16 December, by 18 December) are Research's. The advisory's dates were never read from this container; the record says so.
