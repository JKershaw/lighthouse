// Tests for the repository scan and the HTML rewrites, against a small
// fixture repository with no git history. Run with `npm test` in site/.

import { test } from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { execFileSync } from "node:child_process";
import { scanRepo, bylineDate, longDate, parseRevision, noticeDates, pieceInfo, inShortOf, indexable, sourceUrl } from "../lib/repo.js";
import { atomFeed, feedEntries, escapeXml } from "../lib/feed.js";
import { parseHeader } from "../lib/header.js";
import { markNotices, arrangeOpening, arrangePiece, noticeKind } from "../lib/html.js";

const fixture = path.join(path.dirname(fileURLToPath(import.meta.url)), "fixtures", "repo");

// A copy outside any git checkout, with fixed file times standing in for git.
function scanCopy({ touch = {}, siteJson, extra = {} } = {}) {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), "lighthouse-fixture-"));
  fs.cpSync(fixture, dir, { recursive: true });
  for (const [rel, text] of Object.entries(extra)) {
    fs.mkdirSync(path.dirname(path.join(dir, rel)), { recursive: true });
    fs.writeFileSync(path.join(dir, rel), text);
  }
  const at = (iso) => new Date(iso);
  const walk = (d) =>
    fs.readdirSync(d, { withFileTypes: true }).forEach((e) => {
      const p = path.join(d, e.name);
      if (e.isDirectory()) walk(p);
      else fs.utimesSync(p, at("2026-09-21T12:00:00Z"), at("2026-09-21T12:00:00Z"));
    });
  walk(dir);
  for (const [rel, iso] of Object.entries(touch)) fs.utimesSync(path.join(dir, rel), at(iso), at(iso));
  const siteFile = path.join(dir, "site.json");
  if (siteJson) fs.writeFileSync(siteFile, JSON.stringify(siteJson));
  try {
    return scanRepo(dir, { siteFile });
  } finally {
    fs.rmSync(dir, { recursive: true, force: true });
  }
}

test("a piece header of one known field is read; other single lines are not headers", () => {
  assert.ok(parseHeader("investigation: x\n\n# Title\n"));
  assert.equal(parseHeader("Note: something\n\n# Title\n"), null);
});

test("dates: byline, long dates and revision items", () => {
  assert.equal(longDate("26 September 2026 · Lighthouse").toISOString(), "2026-09-26T00:00:00.000Z");
  assert.equal(longDate("no date"), null);
  assert.equal(bylineDate("# T\n\nOpening.\n\n*3 March 2025 · Lighthouse*\n\nBody.").toISOString().slice(0, 10), "2025-03-03");
  assert.equal(bylineDate("# T\n\nOpening only."), null);
  const r = parseRevision("2026-09-27: A later piece narrows it.");
  assert.equal(r.date, "27 September 2026");
  assert.equal(r.text, "A later piece narrows it.");
});

test("publication date: header, then byline, then file or git time", () => {
  const repo = scanCopy();
  const p = (rel) => repo.byPath[rel];
  assert.equal(p("articles/updated.md").publishedIso, "2026-09-25");
  assert.equal(p("articles/updated.md").publishedFrom, "header");
  assert.equal(p("articles/legacy.md").publishedIso, "2026-09-20");
  assert.equal(p("articles/legacy.md").publishedFrom, "byline");
  assert.equal(p("articles/undated.md").publishedIso, "2026-09-21");
  assert.equal(p("articles/undated.md").publishedFrom, "git");
  // Not a git checkout: no commit, and file times stand in.
  assert.equal(repo.commit, "");
});

test("the fixture inside this repository is not mistaken for its git root", () => {
  const repo = scanRepo(fixture, { siteFile: path.join(fixture, "missing.json") });
  assert.equal(repo.commit, "");
  assert.equal(repo.byPath["articles/legacy.md"].publishedIso, "2026-09-20");
});

test("pieces sort by publication date, each full piece paired with its short form", () => {
  const repo = scanCopy();
  assert.deepEqual(
    repo.pieceGroups.map((g) => [g.lead.path, g.twin ? g.twin.path : null]),
    [
      ["articles/draft.md", null],
      ["articles/current.md", null],
      ["articles/updated.md", "articles/short/updated.md"],
      ["articles/undated.md", null],
      ["articles/legacy.md", "articles/short/legacy.md"],
      ["articles/stray.md", null],
    ],
  );
  assert.deepEqual(repo.pieces.slice(2, 4).map((p) => p.path), ["articles/updated.md", "articles/short/updated.md"]);
  assert.deepEqual(repo.shorts.map((p) => p.path), ["articles/short/updated.md", "articles/short/legacy.md"]);
  assert.equal(repo.byPath["articles/short/legacy.md"].context.twin.url, "/articles/legacy/");
  assert.equal(repo.byPath["articles/legacy.md"].context.twin.url, "/articles/short/legacy/");
});

test("summary: editorial when given, else the opening", () => {
  const repo = scanCopy();
  assert.equal(repo.byPath["articles/updated.md"].summary, "An editorial summary written for listings.");
  assert.equal(repo.byPath["articles/legacy.md"].summary, "The opening paragraph of the legacy piece. It has two sentences.");
  // A piece's header is not shown as a record's facts.
  assert.equal(repo.byPath["articles/updated.md"].header, null);
  assert.equal(repo.byPath["articles/updated.md"].ownH1, true);
});

test("drafts are labelled and left out of the front page and the findings list", () => {
  const repo = scanCopy();
  assert.equal(repo.byPath["articles/draft.md"].draft, true);
  assert.equal(repo.byPath["articles/updated.md"].draft, false);
  assert.notEqual(repo.front.lead?.path, "articles/draft.md");
  assert.ok(!repo.front.sections.find((s) => s.id === "findings").entries.some((p) => p.path === "articles/draft.md"));
});

test("essays: read like pieces, not pieces themselves, drafts not released", () => {
  const repo = scanCopy();
  const essay = repo.byPath["essays/reading.md"];
  assert.equal(essay.section, "essays");
  assert.equal(essay.label, "Essay");
  assert.equal(essay.essay, true);
  assert.equal(essay.publishedIso, "2026-09-27");
  assert.equal(essay.summary, "An essay's editorial summary.");
  // Its header is read by the site, as a piece's is, and it is not a piece.
  assert.equal(essay.header, null);
  assert.equal(essay.ownH1, true);
  assert.ok(!repo.pieces.includes(essay));
  assert.deepEqual(repo.essays.map((p) => p.path), ["essays/unfinished.md", "essays/reading.md"]);
  assert.equal(repo.byPath["essays/unfinished.md"].draft, true);
  assert.deepEqual(repo.releasedEssays.map((p) => p.path), ["essays/reading.md"]);
  // A released essay is listed on the essays front; a draft is not.
  const essaysFront = repo.front.sections.find((s) => s.id === "essays");
  const listed = [essaysFront.lead, ...essaysFront.entries].filter(Boolean).map((p) => p.path);
  assert.ok(listed.includes("essays/reading.md"));
  assert.ok(!listed.includes("essays/unfinished.md"));
  assert.equal(repo.hasEssays, true);
  assert.ok(repo.siteDirs.has("essays"));
});

test("a revision is shown; an incidental edit changes neither publication nor revision", () => {
  const repo = scanCopy({ touch: { "articles/legacy.md": "2026-09-27T09:00:00Z" } });
  const legacy = repo.byPath["articles/legacy.md"];
  assert.equal(legacy.publishedIso, "2026-09-20");
  assert.equal(legacy.revised, "");
  assert.equal(legacy.changed, "27 September 2026");
  const updated = repo.byPath["articles/updated.md"];
  assert.equal(updated.revised, "27 September 2026");
  assert.equal(updated.revisions.length, 1);
});

test("a dated notice in the text counts as a substantive update in listings", () => {
  const repo = scanCopy();
  // The short form has a Correction notice and no header.
  const short = repo.byPath["articles/short/updated.md"];
  assert.equal(short.revised, "26 September 2026");
  assert.equal(short.revisedLabel, "Corrected");
  assert.equal(short.revisions.length, 0);
  // The full piece's header item and its Later evidence notice fall on the same day: the notice names it.
  assert.equal(repo.byPath["articles/updated.md"].revisedLabel, "Later evidence");
  assert.deepEqual(noticeDates("> **Later evidence, 1 May 2026.** X\n\n> A plain quotation.\n\n> **Note, 2 May 2026.** Y").map((n) => n.kind), ["later-evidence"]);
  // An unreadable header date is ignored rather than breaking the build.
  const bad = pieceInfo({ fields: [{ key: "published", value: "2026-13-45", items: [] }] }, "# T\n\nOpening.\n\n*3 March 2025 · Lighthouse*\n", 0);
  assert.equal(bad.publishedIso, "2025-03-03");
  assert.equal(bad.publishedFrom, "byline");
});

test("without a header or byline, the publication date is the day the file was added to git, not its last change", () => {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), "lighthouse-git-"));
  const git = (args, env = {}) =>
    execFileSync("git", args, { cwd: dir, encoding: "utf8", stdio: ["ignore", "pipe", "ignore"], env: { ...process.env, ...env } });
  const at = (iso) => ({ GIT_AUTHOR_DATE: iso, GIT_COMMITTER_DATE: iso, GIT_AUTHOR_NAME: "t", GIT_AUTHOR_EMAIL: "t@t", GIT_COMMITTER_NAME: "t", GIT_COMMITTER_EMAIL: "t@t" });
  try {
    git(["init", "-q"]);
    fs.mkdirSync(path.join(dir, "articles"));
    fs.writeFileSync(path.join(dir, "articles/undated.md"), "# A piece\n\nOnly an opening.\n");
    git(["add", "."]);
    git(["commit", "-q", "-m", "add"], at("2026-09-20T12:00:00Z"));
    fs.appendFileSync(path.join(dir, "articles/undated.md"), "\nA later edit.\n");
    git(["commit", "-q", "-am", "edit"], at("2026-09-27T12:00:00Z"));
    const repo = scanRepo(dir, { siteFile: path.join(dir, "missing.json") });
    const p = repo.byPath["articles/undated.md"];
    assert.equal(p.publishedIso, "2026-09-20");
    assert.equal(p.publishedFrom, "git");
    assert.equal(p.changed, "27 September 2026");
    assert.equal(p.revised, "");
  } finally {
    fs.rmSync(dir, { recursive: true, force: true });
  }
});

test("investigations: membership from piece headers, order from the list, current account, neighbours and warnings", () => {
  const repo = scanCopy();
  const inv = repo.investigationsById["fixture-inv"];
  assert.equal(inv.title, "Where does a fixture go?");
  assert.equal(inv.attention, "resting");
  assert.equal(inv.current.url, "/articles/current/");
  // The list orders its members; legacy.md is listed but names no investigation,
  // so it is left out with a warning; the essay names the investigation without
  // being listed, so it follows, oldest unlisted member first.
  assert.deepEqual(inv.pieces.map((p) => p.path), ["articles/updated.md", "articles/current.md", "essays/reading.md"]);
  assert.ok(repo.warnings.some((w) => w.includes("lists articles/legacy.md, whose header does not name investigation fixture-inv")));
  assert.equal(inv.pieces[0].twin.url, "/articles/short/updated/");
  assert.equal(inv.studies[0].study, "LH001");

  const updated = repo.byPath["articles/updated.md"].context;
  assert.equal(updated.investigation.url, "/investigations/fixture-inv/");
  assert.equal(updated.current.url, "/articles/current/");
  assert.equal(updated.prev, null);
  assert.equal(updated.next.url, "/articles/current/");

  // The current account does not point at itself.
  const current = repo.byPath["articles/current.md"].context;
  assert.equal(current.current, null);
  assert.equal(current.prev.url, "/articles/updated/");

  // A short form follows its full piece's investigation.
  const short = repo.byPath["articles/short/updated.md"].context;
  assert.equal(short.investigation.url, "/investigations/fixture-inv/");
  assert.equal(short.twin.url, "/articles/updated/");

  // A piece that names no investigation gets only its twin link, listed or not.
  assert.equal(repo.byPath["articles/legacy.md"].context.investigation, null);
  assert.equal(repo.byPath["articles/legacy.md"].context.twin.url, "/articles/short/legacy/");

  // The essay's home is the investigation that its header names.
  assert.equal(repo.byPath["essays/reading.md"].reader.home.url, "/investigations/fixture-inv/");

  assert.ok(repo.warnings.some((w) => w.includes("no-such-investigation")));
  assert.equal(repo.byPath["articles/stray.md"].context.investigation, null);
  assert.equal(repo.byPath["investigations/fixture-inv.md"].section, "investigations");
  assert.equal(repo.hasInvestigations, true);
});

test("publication fails closed, and Reviewed rests on a review note", () => {
  const repo = scanCopy();
  const p = (rel) => repo.byPath[rel];
  // No status line: not released, whatever else the page has.
  assert.equal(p("articles/undated.md").released, false);
  assert.equal(p("articles/undated.md").draft, true);
  assert.ok(!repo.pieces.filter((x) => x.released).some((x) => x.path === "articles/undated.md"));
  // Linked review notes, and a note that names the short form by its draft path.
  assert.deepEqual(p("articles/updated.md").reviewEvidence, ["notes/R-0001-fixture.md", "notes/R-0002.md"]);
  assert.deepEqual(p("articles/short/updated.md").reviewEvidence, ["notes/R-0002.md"]);
  assert.equal(p("articles/updated.md").reader.status, "reviewed");
  assert.equal(p("articles/short/updated.md").reader.status, "reviewed");
  // Released with no review note linking or naming it: no review badge.
  assert.deepEqual(p("articles/current.md").reviewEvidence, []);
  assert.equal(p("articles/current.md").reader.status, "released");
  // A draft's links to review notes are not evidence of release.
  assert.deepEqual(p("articles/draft.md").reviewEvidence, []);
});

test("about.md makes AGENTS.md the operating manual; the description falls back to AGENTS.md", () => {
  const repo = scanCopy();
  assert.equal(repo.byPath["about.md"].section, "about");
  assert.equal(repo.byPath["AGENTS.md"].label, "Operating manual");
  assert.equal(repo.byPath["AGENTS.md"].listTitle, "Operating manual");
  assert.equal(repo.strap, "The fixture watches a small made-up repository.");
  assert.equal(scanCopy({ siteJson: { description: "From site.json." } }).strap, "From site.json.");
});

test("notices: Correction and Later evidence blockquotes, not others", () => {
  const later = '<blockquote>\n<p><strong>Later evidence, 27 September 2026.</strong> Text.</p>\n</blockquote>\n';
  const plain = "<blockquote>\n<p>A quotation.</p>\n</blockquote>\n";
  assert.equal(noticeKind(later), "later-evidence");
  assert.equal(noticeKind("<blockquote><p><strong>Correction, 1 May.</strong></p></blockquote>"), "correction");
  assert.equal(noticeKind(plain), "");
  assert.match(markNotices(later), /^<aside class="notice notice-later-evidence" aria-label="Later evidence" id="notice-2026-09-27-later-evidence">/);
  assert.equal(markNotices(plain), plain);
});

const page = (between) =>
  `<h1 id="t">T</h1>\n<p>Opening one.</p>\n<p>Opening two.</p>\n${between}<h2>Body</h2>\n<p>Text.</p>\n<hr>\n<p>Colophon.</p>`;
const notice = '<blockquote>\n<p><strong>Correction, 1 May 2026.</strong> Fixed.</p>\n</blockquote>\n';
const byline = "<p><em>1 May 2026 · Lighthouse</em></p>\n";

test("the opening and byline are marked with a notice before or after the byline", () => {
  for (const between of [byline + notice, notice + byline, byline]) {
    const out = arrangeOpening(markNotices(page(between))).html;
    assert.equal((out.match(/class="opening"/g) || []).length, 2, between);
    assert.match(out, /<p class="byline"><em>1 May 2026 · Lighthouse<\/em><\/p>/);
    assert.ok(!/<p class="opening"><strong>Correction/.test(out));
  }
  // Without a byline nothing is marked.
  assert.ok(!/class="opening"/.test(arrangeOpening(page("")).html));
});

test("the layout's context goes after the byline and its pager before the colophon rule", () => {
  const html =
    '<article><!--lh:top--><aside class="piece-context">C</aside><!--/lh:top--><div class="prose">' +
    page(byline + notice) +
    '</div><!--lh:end--><nav class="piece-pager">P</nav><!--/lh:end--></article>';
  const out = arrangePiece(html);
  assert.ok(!out.includes("<!--lh:"));
  assert.ok(out.indexOf('class="byline"') < out.indexOf("piece-context"));
  assert.ok(out.indexOf("piece-context") < out.indexOf("notice-correction"));
  assert.ok(out.indexOf("piece-pager") < out.indexOf("<hr>"));
  assert.ok(out.indexOf("<p>Text.</p>") < out.indexOf("piece-pager"));
});

test("registers: findings, essays and records read differently", () => {
  const repo = scanCopy();
  assert.equal(repo.byPath["articles/updated.md"].register, "finding");
  assert.equal(repo.byPath["articles/short/legacy.md"].register, "finding");
  assert.equal(repo.byPath["essays/reading.md"].register, "essay");
  assert.equal(repo.byPath["studies/LH001/LH001.md"].register, "record");
  assert.equal(repo.byPath["notes/R-0002.md"].register, "record");
  assert.equal(repo.byPath["about.md"].register, "");
  assert.equal(repo.byPath["investigations/fixture-inv.md"].register, "");
});

test("a released finding links the review notes it names; a draft shows none", () => {
  const repo = scanCopy();
  const updated = repo.byPath["articles/updated.md"];
  // In the order first named, each once, and only notes that exist.
  assert.deepEqual(updated.reviews.map((r) => [r.id, r.url]), [
    ["R-0001", "/notes/R-0001-fixture/"],
    ["R-0002", "/notes/R-0002/"],
  ]);
  assert.equal(updated.hasColophon, true);
  assert.deepEqual(repo.byPath["articles/draft.md"].reviews, []);
  assert.deepEqual(repo.byPath["articles/legacy.md"].reviews, []);
  assert.equal(repo.byPath["essays/reading.md"].reviews, undefined);
});

test("the colophon gets an anchor for the review badge", () => {
  const html = '<div class="prose"><h1>T</h1>\n<p>One.</p>\n<hr>\n<p><strong>Colophon.</strong> Reviewed.</p></div>';
  assert.match(arrangePiece(html), /<p id="colophon"><strong>Colophon\.<\/strong>/);
});


// Well-formed: every tag closed in order, every ampersand an entity.
function wellFormed(xml) {
  const body = xml.replace(/^<\?xml[^>]*\?>\s*/, "");
  if (/&(?!(amp|lt|gt|quot|apos);)/.test(body)) return false;
  const stack = [];
  for (const m of body.matchAll(/<(\/?)([A-Za-z][\w:.-]*)[^>]*?(\/?)>/g)) {
    if (m[3]) continue;
    if (!m[1]) stack.push(m[2]);
    else if (stack.pop() !== m[2]) return false;
  }
  return stack.length === 0 && !/<(?![\/A-Za-z?])/.test(body);
}

test("the feed: released pieces and essays, newest first, with kinds and RFC 3339 dates", () => {
  const repo = scanCopy({ siteJson: { description: "A <fixture> & more.", url: "https://example.org/" } });
  const entries = feedEntries(repo);
  const urls = entries.map((e) => e.url);
  assert.ok(!urls.some((u) => u.includes("draft") || u.includes("unfinished")));
  assert.equal(urls[0], "https://example.org/essays/reading/");
  assert.equal(urls[1], "https://example.org/articles/current/");
  assert.ok(urls.includes("https://example.org/articles/short/updated/"));
  const pub = entries.map((e) => e.published);
  assert.deepEqual([...pub].sort().reverse(), pub);
  const kind = (u) => entries.find((e) => e.url.endsWith(u)).kind;
  assert.equal(kind("/essays/reading/"), "essay");
  assert.equal(kind("/articles/short/updated/"), "short-form");
  assert.equal(kind("/articles/updated/"), "piece");
  // Updated is the latest revision or dated notice, else the publication.
  const updated = entries.find((e) => e.url.endsWith("/articles/updated/"));
  assert.equal(updated.published, "2026-09-25T00:00:00Z");
  assert.equal(updated.updated, "2026-09-27T00:00:00Z");
  const rfc3339 = /^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(\.\d+)?(Z|[+-]\d{2}:\d{2})$/;
  const xml = atomFeed(repo);
  for (const m of xml.matchAll(/<(published|updated)>([^<]*)</g)) assert.match(m[2], rfc3339);
  assert.ok(wellFormed(xml));
  assert.match(xml, /<subtitle>A &lt;fixture&gt; &amp; more\.<\/subtitle>/);
  assert.match(xml, /<category term="essay" label="Essay"\/>/);
  assert.equal((xml.match(/<entry>/g) || []).length, entries.length);
  assert.ok(!wellFormed("<feed><entry></feed></entry>"));
  assert.equal(escapeXml(`a & "b" <c>`), "a &amp; &quot;b&quot; &lt;c&gt;");
});

test("a study lists its checkpoints newest first, and a checkpoint moves its last change", () => {
  const repo = scanCopy({
    extra: {
      "studies/LH001/checkpoints/2026-09-22.md": "# LH001 read: 22 September 2026\n\nNo change.\n",
      "studies/LH001/checkpoints/2026-09-24T1530Z.md": "# LH001 read: 24 September 2026\n\nOne change.\n",
      "studies/LH001/checkpoints/interim-2026-09-23.md": "# LH001 interim\n\nInterim.\n",
      "studies/LH001/data/read-2026-09-24/list.md": "# A retained list\n",
    },
    touch: {
      "studies/LH001/checkpoints/2026-09-24T1530Z.md": "2026-09-24T15:40:00Z",
      "studies/LH001/data/read-2026-09-24/list.md": "2026-09-24T15:35:00Z",
    },
  });
  const study = repo.studies.find((s) => s.id === "LH001");
  assert.equal(study.lead.path, "studies/LH001/LH001.md");
  assert.deepEqual(study.others.map((p) => p.path), [], "subfolder files are not listed as the study's own files");
  assert.deepEqual(
    study.checkpoints.map((c) => [c.path, c.date, c.time]),
    [
      ["studies/LH001/checkpoints/2026-09-24T1530Z.md", "24 September 2026", "15:30 UTC"],
      ["studies/LH001/checkpoints/interim-2026-09-23.md", "23 September 2026", ""],
      ["studies/LH001/checkpoints/2026-09-22.md", "22 September 2026", ""],
    ],
  );
  assert.equal(study.checkpoints[0].title, "LH001 read: 24 September 2026");
  assert.equal(study.checkpoints[0].url, "/studies/LH001/checkpoints/2026-09-24T1530Z/");
  assert.equal(study.changed, "24 September 2026");
  assert.equal(scanCopy().studies.find((s) => s.id === "LH001").checkpoints.length, 0);
});

test("in short: a document's plain opening, else its answer or question", () => {
  assert.deepEqual(inShortOf("# T\n\n**Study:** x.\n\n**In short.** A plain *summary* with a [link](a.md).\n\n## Answer\n\nDense."), { inShort: "A plain summary with a link.", inShortFrom: "in short" });
  assert.equal(inShortOf("# T\n\nIntro.\n\nIn short: no KEV listing.\n\nMore.").inShort, "no KEV listing. More.");
  assert.equal(inShortOf("# T\n\nIn short: no KEV listing.\n\nRead at 14:00 UTC.").inShort, "no KEV listing.");
  assert.deepEqual(inShortOf("# T\n\n## Answer\n\nThe answer so far.\n\nMore."), { inShort: "The answer so far.", inShortFrom: "answer" });
  assert.equal(inShortOf("# T\n\n## Question\n\nWhat moves?\n").inShortFrom, "question");
  assert.equal(inShortOf("# T\n\n## Answer\n\n| a | b |\n").inShort, "");
  assert.deepEqual(inShortOf("# T\n\n**In short** (added 7 November 2026; not part of the protocol). Plain words.\n\n## Question\n\nDense."), { inShort: "Plain words.", inShortFrom: "in short" });
});

test("the front page's Explore list counts what the build can count", () => {
  const repo = scanCopy();
  const studies = repo.explore.find((e) => e.url === "/studies/");
  assert.ok(studies && studies.note.startsWith(`${repo.studies.length} stud`));
  const essays = repo.explore.find((e) => e.url === "/essays/");
  assert.ok(essays && essays.note.startsWith(`${repo.releasedEssays.length} essay`));
  assert.ok(repo.explore.every((e) => e.url && e.title && e.note));
});

test("indexing: publications and reference documents only; working material and retained evidence stay public with noindex", () => {
  assert.equal(indexable("articles/a.md", { released: true }), true);
  assert.equal(indexable("articles/short/a.md", { released: true }), true);
  assert.equal(indexable("articles/a.md", { released: false }), false);
  assert.equal(indexable("articles/drafts/a.md", { released: true }), false);
  assert.equal(indexable("essays/e.md", { released: true }), true);
  for (const rel of ["investigations/x.md", "charter.md", "corrections.md", "README.md"]) assert.equal(indexable(rel), true, rel);
  for (const rel of ["notes/R-0001.md", "studies/LH001/LH001.md", "studies/LH001/data/copy.md", "programme.md", "proposals.md", "AGENTS.md", "schedule/runner.md"]) assert.equal(indexable(rel), false, rel);
  const repo = scanCopy({ extra: { "studies/LH001/data/source-copy.md": "# Someone else's page\n\nTheir words.\n" } });
  assert.equal(repo.byPath["studies/LH001/data/source-copy.md"].retainedFor, "LH001");
  assert.equal(repo.byPath["studies/LH001/data/source-copy.md"].indexable, false);
  assert.equal(repo.byPath["articles/updated.md"].indexable, true);
  assert.equal(repo.byPath["articles/undated.md"].indexable, false);
});

test("source links pin to a commit when there is one, else the main branch", () => {
  assert.equal(sourceUrl("notes/a.md", false, "abc123"), "https://github.com/JKershaw/lighthouse/blob/abc123/notes/a.md");
  assert.equal(sourceUrl("studies/LH001", true), "https://github.com/JKershaw/lighthouse/tree/main/studies/LH001/");
  // The fixture is not a git checkout, so its links fall back to main.
  assert.match(scanCopy().byPath["articles/updated.md"].source, /\/blob\/main\/articles\/updated\.md$/);
});
