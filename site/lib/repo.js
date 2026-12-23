// Reads the repository once per build: which Markdown files become pages,
// their titles, headers and git dates, which images are copied, and the
// indexes built from them. Nothing here is a registry; it is all found.

import { applyModel } from "./model.js";
import { withoutCode } from "./schedule.js";
import fs from "node:fs";
import path from "node:path";
import { execFileSync } from "node:child_process";
import { parseHeader, headerField } from "./header.js";
import { frontInfo, thisWeek, linkWeekItems, todayLine, learnedInfo, leadFigure, latestFor, cardKicker } from "./front.js";
import { buildStories } from "./stories.js";
import { datedNotices } from "./updates.js";
import { feedCatalog } from "./feed.js";
import { revisionInfo } from "./revisions.js";
import { buildNow } from "./clock.js";

export const REPO_URL = "https://github.com/JKershaw/lighthouse";
export const REPO_BRANCH = "main";

// Paths the site never reads, relative to the repository root.
export const IGNORED_DIRS = ["harbour", "site", "node_modules", ".claude", ".github", ".git"];
export const IGNORED_FILES = ["CLAUDE.md"];
export const THIS_WEEK = "site/this-week.md";
export const IMAGE_EXT = [".svg", ".png", ".jpg", ".jpeg", ".gif", ".webp", ".avif"];

// Directories that get an index page of their own.
const SECTION_DIRS = ["articles", "articles/short", "essays", "investigations", "studies", "notes"];

// Root files with a label of their own. When about.md exists it is the About
// page and AGENTS.md is labelled as the operating manual it is.
const ROOT_LABELS = {
  "about.md": "About",
  "AGENTS.md": "About",
  "observations.md": "Observations",
  "charter.md": "Charter",
  "design.md": "Research design",
  "programme.md": "Programme",
  "proposals.md": "Proposals",
  "releases.md": "Releases",
  "sources.md": "Sources",
  "glossary.md": "Glossary",
  "corrections.md": "Corrections",
  "data-and-replay.md": "Data and replay",
};

const dateFormat = new Intl.DateTimeFormat("en-GB", {
  day: "numeric",
  month: "long",
  year: "numeric",
  timeZone: "UTC",
});

export function formatDate(value) {
  if (value === undefined || value === null || value === "") return "";
  const d = value instanceof Date ? value : new Date(value);
  return Number.isNaN(d.getTime()) ? "" : dateFormat.format(d);
}

// "2026-09-26; corrected the same day" gives 26 September 2026.
export function headerDate(value) {
  const m = String(value || "").match(/\b(\d{4}-\d{2}-\d{2})\b/);
  const d = m ? new Date(m[1] + "T00:00:00Z") : null;
  return d && !Number.isNaN(d.getTime()) ? d : null;
}

export function isIgnored(rel) {
  const parts = rel.split("/");
  if (parts.some((p) => p === "node_modules")) return true;
  if (IGNORED_DIRS.includes(parts[0])) return true;
  return IGNORED_FILES.includes(rel);
}

export function pageUrl(rel) {
  if (rel === "README.md") return "/";
  const noExt = rel.replace(/\.md$/i, "");
  if (path.posix.basename(noExt) === "index") {
    const dir = path.posix.dirname(noExt);
    return dir === "." ? "/" : `/${dir}/`;
  }
  return `/${noExt}/`;
}

// A file or folder on GitHub, at a commit when one is given (provenance that
// does not move), else on the main branch.
export function sourceUrl(rel, isDir = false, rev = "") {
  const clean = rel.replace(/\/$/, "");
  return `${REPO_URL}/${isDir ? "tree" : "blob"}/${rev || REPO_BRANCH}/${clean}${isDir && clean ? "/" : ""}`;
}

function walk(root) {
  const files = [];
  const dirs = [];
  const visit = (dir) => {
    for (const entry of fs.readdirSync(path.join(root, dir), { withFileTypes: true })) {
      const rel = dir ? `${dir}/${entry.name}` : entry.name;
      if (isIgnored(rel)) continue;
      if (entry.isDirectory()) {
        dirs.push(rel);
        visit(rel);
      } else if (entry.isFile()) {
        files.push(rel);
      }
    }
  };
  visit("");
  return { files: files.sort(), dirs: dirs.sort() };
}

// True when root is the top of a git checkout, so that git's paths are
// relative to it (a fixture directory inside this repository is not).
function isGitRoot(root) {
  try {
    const top = execFileSync("git", ["rev-parse", "--show-toplevel"], {
      cwd: root,
      encoding: "utf8",
      stdio: ["ignore", "pipe", "ignore"],
    }).trim();
    return fs.realpathSync(top) === fs.realpathSync(root);
  } catch {
    return false;
  }
}

// One `git log` for the whole repository: the newest commit that touched each
// path (its time and hash), and the oldest, when it was added.
function gitDates(root) {
  const dates = new Map();
  const added = new Map();
  const commits = new Map();
  if (!isGitRoot(root)) return { dates, added, commits };
  try {
    const out = execFileSync("git", ["log", "--format=%x1e%ct %H", "--name-only", "--no-renames"], {
      cwd: root,
      encoding: "utf8",
      maxBuffer: 64 * 1024 * 1024,
      stdio: ["ignore", "pipe", "ignore"],
    });
    for (const chunk of out.split("\x1e")) {
      const lines = chunk.split("\n").filter(Boolean);
      if (!lines.length) continue;
      const [seconds, hash] = lines[0].split(" ");
      const time = Number(seconds) * 1000;
      for (const file of lines.slice(1)) {
        if (!dates.has(file)) { dates.set(file, time); commits.set(file, hash); }
        added.set(file, time);
      }
    }
  } catch {
    // Not a git checkout: fall back to file times below.
  }
  return { dates, added, commits };
}

// The full hash of HEAD, for links that pin to what was built; "" outside git.
export function headRevision(root) {
  if (!isGitRoot(root)) return "";
  try {
    return execFileSync("git", ["rev-parse", "HEAD"], { cwd: root, encoding: "utf8", stdio: ["ignore", "pipe", "ignore"] }).trim();
  } catch {
    return "";
  }
}

function gitCommit(root) {
  if (!isGitRoot(root)) return "";
  try {
    const git = (args) => execFileSync("git", args, { cwd: root, encoding: "utf8", stdio: ["ignore", "pipe", "ignore"] }).trim();
    // A build from a tree with uncommitted changes says so, rather than naming a
    // commit whose text it does not show (the deployed build is always clean).
    return git(["rev-parse", "--short", "HEAD"]) + (git(["status", "--porcelain"]) ? " with uncommitted changes" : "");
  } catch {
    return "";
  }
}

// Markdown inline syntax reduced to plain words, for titles and summaries.
export function plainText(md) {
  return String(md || "")
    .replace(/!\[([^\]]*)\]\([^)]*\)/g, "$1")
    .replace(/\[([^\]]*)\]\([^)]*\)/g, "$1")
    .replace(/`([^`]*)`/g, "$1")
    .replace(/(\*\*|__)(.*?)\1/g, "$2")
    .replace(/(^|[^\w*])[*_]([^*_]+)[*_](?=[^\w*]|$)/g, "$1$2")
    .replace(/\s+/g, " ")
    .trim();
}

function firstHeading(body) {
  let fenced = false;
  for (const line of body.split("\n")) {
    if (/^(```|~~~)/.test(line)) fenced = !fenced;
    if (fenced) continue;
    const m = line.match(/^(#{1,6})\s+(.*?)\s*#*\s*$/);
    if (m) return { level: m[1].length, text: plainText(m[2]) };
  }
  return null;
}

// The first paragraph after the first heading: a piece's standfirst.
function firstParagraph(body) {
  const lines = body.split("\n");
  let i = lines.findIndex((l) => /^#\s/.test(l));
  i = i < 0 ? 0 : i + 1;
  while (i < lines.length && lines[i].trim() === "") i++;
  const para = [];
  for (; i < lines.length && lines[i].trim() !== ""; i++) para.push(lines[i]);
  const text = para.join(" ");
  if (!text || /^([#|>!]|---)/.test(text.trim())) return "";
  // At most two sentences, so that an index entry stays short.
  const sentences = plainText(text).split(/(?<=[.?!])\s+(?=["'A-Z0-9])/);
  const first = sentences[0] || "";
  return first.split(" ").length >= 30 || sentences.length < 2 ? first : `${first} ${sentences[1]}`;
}

const MONTHS = ["january", "february", "march", "april", "may", "june", "july", "august", "september", "october", "november", "december"];

// "26 September 2026" as a date at midnight UTC, or null.
export function longDate(text) {
  const m = String(text || "").match(/\b(\d{1,2}) ([A-Za-z]+) (\d{4})\b/);
  if (!m) return null;
  const month = MONTHS.indexOf(m[2].toLowerCase());
  return month < 0 ? null : new Date(Date.UTC(Number(m[3]), month, Number(m[1])));
}

// A piece's italic date line, `*26 September 2026 · Lighthouse*`, among the
// first few paragraphs after its title: the day it was published.
export function bylineDate(body) {
  const blocks = body.split(/\n\s*\n/);
  let start = blocks.findIndex((b) => /^#\s/.test(b.trim()));
  start = start < 0 ? 0 : start + 1;
  for (const block of blocks.slice(start, start + 6)) {
    const m = block.trim().match(/^[*_]([^*_\n]+)[*_]$/);
    if (m && longDate(m[1])) return longDate(m[1]);
  }
  return null;
}

// A `revised` item, `2026-09-27: sentence`: a substantive revision.
export function parseRevision(item) {
  const m = String(item || "").match(/^(\d{4}-\d{2}-\d{2})\s*:?\s*([\s\S]*)$/);
  const date = m ? headerDate(m[1]) : null;
  return { date: formatDate(date), iso: m ? m[1] : "", time: date ? date.getTime() : 0, text: m ? m[2].trim() : String(item || "").trim() };
}

// Dated notices in a piece's text, `> **Later evidence, 27 September 2026.**`
// or `> **Correction, ...**`: substantive updates, shown in listings as such.
export function noticeDates(body) {
  return datedNotices(body).map((n) => ({ kind: n.kind, time: n.time }));
}

const UPDATE_LABELS = { revised: "Revised", correction: "Corrected", "later-evidence": "Later evidence" };

// What the site reads from a piece: its header if it has one, else its byline
// and first paragraph, else git (the day the file was added, so that a later
// edit does not move it).
export function pieceInfo(header, body, time, added = time) {
  const field = (name) => headerField(header && header.fields, name);
  const value = (name) => (field(name) ? field(name).value.trim() : "");
  const fromHeader = headerDate(value("published"));
  const fromByline = fromHeader ? null : bylineDate(body);
  const published = fromHeader || fromByline || new Date(added);
  const revisions = (field("revised") ? field("revised").items : []).map(parseRevision);
  // The latest substantive update: a `revised` item or a dated notice.
  const updates = [...revisions.filter((r) => r.time).map((r) => ({ kind: "revised", time: r.time })), ...noticeDates(body)];
  const strength = { correction: 3, "later-evidence": 2, revised: 1 };
  const latestRevision = updates.sort((a, b) => b.time - a.time || strength[b.kind] - strength[a.kind])[0] || null;
  // Fail closed: only an explicit `status: released` publishes a piece.
  const status = value("status").toLowerCase();
  const released = status === "released";
  return {
    pubTime: published.getTime(),
    published: formatDate(published),
    publishedIso: published.toISOString().slice(0, 10),
    publishedFrom: fromHeader ? "header" : fromByline ? "byline" : "git",
    summary: plainText(value("summary")) || firstParagraph(body),
    status,
    released,
    draft: !released,
    investigationId: value("investigation"),
    revisions,
    revised: latestRevision ? formatDate(latestRevision.time) : "",
    revisedTime: latestRevision ? latestRevision.time : 0,
    revisedLabel: latestRevision ? UPDATE_LABELS[latestRevision.kind] : "",
    ...revisionInfo(header, body, revisions, !released),
  };
}

function titleFromName(rel) {
  const base = path.posix.basename(rel, ".md").replace(/[-_]+/g, " ");
  return base.charAt(0).toUpperCase() + base.slice(1);
}

function describe(rel, { hasAbout = false } = {}) {
  if (rel.startsWith("articles/short/")) return { section: "articles", label: "Short form", short: true };
  if (rel.startsWith("articles/")) return { section: "articles", label: "Piece", short: false };
  // An essay is interpretation, kept apart from the pieces but read like one.
  if (/^essays\/[^/]+\.md$/.test(rel)) return { section: "essays", label: "Essay", essay: true };
  if (rel.startsWith("studies/")) {
    const id = rel.split("/")[1];
    return { section: "studies", label: rel.split("/").length > 2 ? `Study ${id}` : "Studies", study: id };
  }
  if (rel.startsWith("notes/")) return { section: "notes", label: "Note" };
  if (/^investigations\/[^/]+\.md$/.test(rel)) return { section: "investigations", label: "Investigation" };
  if (rel === "AGENTS.md") return { section: "about", label: hasAbout ? "Operating manual" : ROOT_LABELS[rel] };
  if (rel === "about.md") return { section: "about", label: ROOT_LABELS[rel] };
  if (ROOT_LABELS[rel]) return { section: rel.replace(/\.md$/, ""), label: ROOT_LABELS[rel] };
  return { section: "", label: "" };
}

// A path named in an investigation's header, from the root (articles/x.md) or
// from the investigation (../articles/x.md), or written as a Markdown link.
function namedPath(text, from) {
  let t = String(text || "").trim();
  const link = t.match(/\]\(([^)\s]+)\)/);
  if (link) t = link[1];
  t = t.replace(/^`|`$/g, "").split(/\s/)[0].replace(/[#?].*$/, "");
  if (!t) return "";
  const joined = /^\.\.?\//.test(t) ? path.posix.join(path.posix.dirname(from), t) : t.replace(/^\/+/, "");
  return path.posix.normalize(joined).replace(/\/$/, "");
}

const link = (p) => (p ? { title: p.title, url: p.url, path: p.path } : null);

// A working document's opening for people (AGENTS.md, Writing): a paragraph
// beginning "In short" among its first few, else the first paragraph of its
// "Answer" section (a record) or "Question" section (a brief).
export function inShortOf(body) {
  const text = String(body || "").replace(/\r\n?/g, "\n");
  const paras = text.split(/\n\s*\n/).map((p) => p.trim()).filter((p) => p && !p.startsWith("#"));
  const OPEN = /^(?:\*\*)?In short(?:[.:](?:\*\*)?|(?:\*\*)?(?: \([^)]*\))?[.:])\s+/;
  const at = paras.slice(0, 6).findIndex((p) => OPEN.test(p));
  if (at >= 0) {
    // An opening may run to a second paragraph of plain prose (LH036's, split
    // after a review), up to the next heading or labelled paragraph.
    const raw = text.split(/\n\s*\n/).map((p) => p.trim()).filter(Boolean);
    const from = raw.indexOf(paras[at]);
    const more = [];
    for (const p of raw.slice(from + 1)) {
      if (!/^[A-Z]/.test(p) || /^[A-Z][\w ]{0,40}:\s/.test(p) || /:$/.test(p)) break;
      if (/^(?:Version|Replay|Reads?|Written|Decided|Row|Protocol|Unreviewed|Collected|Dated note|This opening|The opening)\b/.test(p)) break;
      more.push(p);
      if (more.length === 2) break;
    }
    return { inShort: plainText([paras[at].replace(OPEN, ""), ...more].join(" ")), inShortFrom: "in short" };
  }
  for (const [name, from] of [["Answer", "answer"], ["Question", "question"]]) {
    const m = text.match(new RegExp(`^##\\s+${name}\\b[^\\n]*\\n+([\\s\\S]*?)(?:\\n\\s*\\n|$)`, "m"));
    if (m && m[1].trim() && !m[1].trim().startsWith("|")) return { inShort: plainText(m[1].trim()), inShortFrom: from };
  }
  return { inShort: "", inShortFrom: "" };
}

export function recordStanding(header) {
  const value = (name) => (headerField(header && header.fields, name)?.value || "").trim();
  const reviewed = (value("reviewed").match(/^(\d+\.\d+)/) || [])[1] || "";
  const status = value("status");
  const releasedOn = /^released\b/i.test(status) ? headerDate((status.match(/(\d{4}-\d{2}-\d{2})/) || [])[1]) : null;
  return { reviewed, released: /^released\b/i.test(status), releasedOn: formatDate(releasedOn), releasedIso: releasedOn ? releasedOn.toISOString().slice(0, 10) : "", status };
}

// When a checkpoint was written: the date and time in its file name
// (2026-11-05.md, 2026-11-02T1530Z.md, interim-2026-10-30.md), else the day
// the file last changed. `key` sorts them.
export function checkpointWhen(page) {
  const m = path.posix.basename(page.path).match(/(\d{4}-\d{2}-\d{2})(?:T(\d{2})(\d{2})Z)?/);
  if (!m) {
    const d = new Date(page.time || 0);
    return { key: d.toISOString().slice(0, 16), date: formatDate(d), time: "" };
  }
  return { key: `${m[1]}T${m[2] ? m[2] + ":" + m[3] : ""}`, date: formatDate(headerDate(m[1])), time: m[2] ? `${m[2]}:${m[3]} UTC` : "" };
}

// Which way a page reads: a reviewed finding, an essay, or a working record
// (a study's files, a note, or any document whose header is shown as facts).
export function registerOf(page) {
  if (page.section === "articles") return "finding";
  if (page.essay) return "essay";
  if (page.section === "studies" || page.section === "notes") return "record";
  return page.header && page.section !== "investigations" ? "record" : "";
}

// The review notes a piece links to, notes/R-*.md, in the order it first
// names them. Only notes that exist count; nothing is guessed.
export function reviewNotes(body, from, byPath) {
  const out = [];
  for (const m of String(body || "").matchAll(/\]\(([^)\s]+)\)/g)) {
    const target = m[1].replace(/[#?].*$/, "");
    const rel = path.posix.normalize(target.startsWith("/") ? target.slice(1) : path.posix.join(path.posix.dirname(from), target));
    if (!/^notes\/R-[^/]+\.md$/.test(rel) || !byPath[rel] || out.some((n) => n.path === rel)) continue;
    out.push({ ...link(byPath[rel]), id: path.posix.basename(rel, ".md").match(/^R-\d+/)[0] });
  }
  return out;
}

// Which repository pages search engines may index (the keeper, 12 December
// 2026): Lighthouse's publications and reference documents. Working material,
// retained evidence and copies of others' documents stay public at their URLs
// but carry noindex; being public is not the same as being published.
export const INDEXED_DOCUMENTS = new Set(["README.md", "about.md", "charter.md", "design.md", "glossary.md", "corrections.md", "releases.md", "observations.md", "data-and-replay.md", "sources.md"]);
export function indexable(rel, page = {}) {
  if (INDEXED_DOCUMENTS.has(rel)) return true;
  if (/^investigations\/[^/]+\.md$/.test(rel)) return true;
  if ((/^articles\/(short\/)?[^/]+\.md$/.test(rel) || /^essays\/[^/]+\.md$/.test(rel))) return Boolean(page.released);
  if (/^watch\/[^/]+\.md$/.test(rel)) return !page.draft;
  return false;
}

// Whether a review note's text names a piece: by its path, or by the path it
// had as a draft (articles/drafts/<name>, articles/drafts/short/<name> or
// articles/drafts/short-<name> for a short form, essays/drafts/<name>).
export function reviewNames(text, rel) {
  const name = path.posix.basename(rel);
  const dir = path.posix.dirname(rel);
  const forms = dir === "articles/short" ? [rel, `articles/drafts/short/${name}`, `articles/drafts/short-${name}`]
    : dir === "articles" ? [rel, `articles/drafts/${name}`]
    : dir === "essays" ? [rel, `essays/drafts/${name}`] : [rel];
  return forms.some((f) => new RegExp(`(?<![\\w./-])${f.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")}(?![\\w/-])`).test(String(text || "")));
}

// Options: `siteFile`, the JSON file holding the site's description
// (site/site.json by default).
export function scanRepo(root, { siteFile = path.join(root, "site", "site.json") } = {}) {
  const { files, dirs } = walk(root);
  const { dates, added, commits } = gitDates(root);
  const commit = gitCommit(root);
  const revision = headRevision(root);
  const buildDate = buildNow();
  const hasAbout = files.includes("about.md");
  const warnings = [];

  const pages = [];
  const byPath = {};
  const bodies = new Map();
  for (const rel of files.filter((f) => f.toLowerCase().endsWith(".md"))) {
    const raw = fs.readFileSync(path.join(root, rel), "utf8");
    const header = parseHeader(raw);
    const body = header ? header.body : raw.replace(/\r\n?/g, "\n");
    const heading = firstHeading(body);
    const info = headerField(header?.fields, "kind")?.value === "developing story" ? { section: "watch", label: "Developing story", story: true, draft: headerField(header?.fields, "status")?.value.toLowerCase() === "draft" } : describe(rel, { hasAbout });
    // An essay takes a piece's header and dates, and is read the same way.
    const isPiece = info.section === "articles" || Boolean(info.essay);
    let time = dates.get(rel);
    if (!time) time = fs.statSync(path.join(root, rel)).mtimeMs;
    const title = plainText(header && header.title) || (heading && heading.text) || titleFromName(rel);
    const startsWithH1 = Boolean(heading && heading.level === 1 && /^\s*#\s/.test(body.trimStart().split("\n")[0]));
    const page = {
      path: rel,
      url: pageUrl(rel),
      // The commit that last changed the file, so the link shows what the page shows.
      source: sourceUrl(rel, false, commits.get(rel) || revision),
      title,
      // A piece's header is read by the site, not shown as a record's facts.
      header: header && !isPiece ? header.fields.filter((f) => f.key.toLowerCase() !== "title") : null,
      kind: header ? header.kind : "",
      version: header ? header.version : "",
      docDate: header ? formatDate(headerDate(header.date)) : "",
      docIso: header && headerDate(header.date) ? headerDate(header.date).toISOString().slice(0, 10) : "",
      ownH1: (!header || isPiece) && startsWithH1,
      ...inShortOf(body),
      summary: "",
      time,
      added: added.get(rel) || time,
      changed: formatDate(time),
      ...info,
      ...(isPiece ? pieceInfo(header, body, time, added.get(rel) || time) : {}),
    };
    page.indexable = indexable(rel, page);
    page.retainedFor = (rel.match(/^studies\/([^/]+)\/data\//) || [])[1] || "";
    // In lists, AGENTS.md (titled "Lighthouse") reads as its label.
    page.listTitle = title === "Lighthouse" && page.label ? page.label : title;
    page.showLabel = Boolean(page.label) && page.listTitle.toLowerCase().replace(/^the /, "") !== page.label.toLowerCase();
    if (info.section === "investigations" && header) {
      page.fields = header.fields;
    }
    page.frontFigure = headerField(header?.fields, "front figure")?.value.trim() || "";
    // A study's record states its own standing in two header lines that the
    // publish and review rows set: `reviewed: <version> (<notes>)` and
    // `status: released <date>` (or `reviewed, not released`, `unreviewed`).
    // Every surface that shows a record's standing reads it from here.
    if (/^studies\/(LH\d{3})\/\1\.md$/.test(rel)) page.record = recordStanding(header);
    pages.push(page);
    byPath[rel] = page;
    bodies.set(rel, body);
  }
  for (const page of pages) {
    page.register = registerOf(page);
    page.notices = ((page.section === "articles" || page.essay) && page.released) ? datedNotices(bodies.get(page.path)).map((n) => ({ ...n, day: formatDate(new Date(n.time)) })) : [];
  }

  // A released finding links its review notes; a draft shows none.
  for (const page of pages.filter((p) => p.section === "articles")) {
    page.reviews = page.draft ? [] : reviewNotes(bodies.get(page.path), page.path, byPath);
    page.hasColophon = /^\*\*Colophon\.\*\*/m.test(bodies.get(page.path));
  }
  // The evidence behind a Reviewed label: the review notes (notes/R-*) a piece
  // or essay links, and those that name it by path, as it stands or as the
  // draft it was reviewed as. Without any, a released piece shows no review badge.
  const reviewTexts = pages.filter((p) => /^notes\/R-\d+/.test(p.path)).map((p) => [p.path, bodies.get(p.path)]);
  for (const page of pages.filter((p) => p.section === "articles" || p.essay)) {
    if (page.draft) { page.reviewEvidence = []; continue; }
    const linked = reviewNotes(bodies.get(page.path), page.path, byPath).map((n) => n.path);
    const named = reviewTexts.filter(([, text]) => reviewNames(text, page.path)).map(([p]) => p);
    page.reviewEvidence = [...new Set([...linked, ...named])].sort();
  }

  const images = files.filter((f) => IMAGE_EXT.includes(path.posix.extname(f).toLowerCase()));

  // Pieces by publication date, newest first (on the same day, the one added
  // to the repository last); each full piece is paired with the short form of
  // the same file name.
  const byPublished = (a, b) => b.pubTime - a.pubTime || b.added - a.added || a.path.localeCompare(b.path);
  const shorts = pages.filter((p) => p.short).sort(byPublished);
  const fulls = pages.filter((p) => p.section === "articles" && !p.short).sort(byPublished);
  const twinOf = new Map();
  for (const full of fulls) {
    const twin = shorts.find((s) => path.posix.basename(s.path) === path.posix.basename(full.path));
    if (twin) {
      twinOf.set(full.path, twin);
      twinOf.set(twin.path, full);
    }
  }
  const pieceGroups = [
    ...fulls.map((full) => ({ lead: full, twin: twinOf.get(full.path) || null })),
    ...shorts.filter((s) => !twinOf.has(s.path)).map((s) => ({ lead: s, twin: null })),
  ].sort((a, b) => byPublished(a.lead, b.lead));
  // The flat list, each full piece followed by its short form.
  const pieces = pieceGroups.flatMap((g) => (g.twin ? [g.lead, g.twin] : [g.lead]));

  // Investigations: investigations/<id>.md with a header naming its question,
  // current account, pieces in reading order and studies.
  const investigations = [];
  const investigationsById = {};
  // Membership is the piece's own `investigation:` header (a short form follows
  // its full form). The investigation's `pieces:` list only orders its members;
  // members it does not list follow, oldest first, and a listed page that does
  // not name the investigation is left out with a warning.
  const membersOf = (id, from, listed) => {
    const members = pages.filter((p) => (p.essay || (p.section === "articles" && !p.short)) && p.investigationId === id);
    for (const p of listed) if (!members.includes(p)) warnings.push(`${from}: lists ${p.path}, whose header does not name investigation ${id}; not shown as a member`);
    const unlisted = members.filter((p) => !listed.includes(p)).sort((a, b) => a.pubTime - b.pubTime || a.path.localeCompare(b.path));
    return [...listed.filter((p) => members.includes(p)), ...unlisted];
  };
  for (const page of pages.filter((p) => p.section === "investigations" && p.fields)) {
    const field = (name) => headerField(page.fields, name);
    const value = (name) => (field(name) ? field(name).value.trim() : "");
    const resolve = (text, what) => {
      const rel = namedPath(text, page.path);
      const found = byPath[rel];
      if (!found) warnings.push(`${page.path}: ${what} ${text} is not a page in the repository`);
      return found || null;
    };
    const id = value("id") || path.posix.basename(page.path, ".md");
    const current = value("current") ? resolve(value("current"), "current account") : null;
    const inv = {
      id,
      path: page.path,
      url: page.url,
      title: page.title,
      question: value("question"),
      attention: value("attention").toLowerCase(),
      started: formatDate(headerDate(value("started"))),
      current: link(current),
      pieces: membersOf(id, page.path, (field("pieces") ? field("pieces").items : []).map((item) => resolve(item, "piece")).filter(Boolean))
        .map((p) => ({ ...link(p), short: p.short, draft: p.draft, published: p.published, twin: link(twinOf.get(p.path)) })),
      studies: (field("studies") ? field("studies").items : [])
        .map((item) => resolve(item, "study"))
        .filter(Boolean)
        .map((p) => ({ ...link(p), study: p.study || "" })),
    };
    page.investigation = inv;
    page.summary = plainText(inv.question);
    if (investigationsById[id]) warnings.push(`${page.path}: investigation id ${id} is also used by ${investigationsById[id].path}`);
    else {
      investigationsById[id] = inv;
      investigations.push(inv);
    }
  }
  investigations.sort((a, b) => a.title.localeCompare(b.title));
  // Each study's home, for the "you are here" line: the first investigation that lists it.
  const studyHome = {};
  for (const inv of investigations) for (const s of inv.studies) if (s.study && !studyHome[s.study]) studyHome[s.study] = { title: inv.title, url: inv.url };

  // What a piece shows around its text: its twin, and, when it or its full
  // form names an investigation, the investigation, its current account and
  // the pieces before and after it in the investigation's order.
  for (const p of pieces) {
    const twin = twinOf.get(p.path) || null;
    const full = p.short ? twin : p;
    const id = (full && full.investigationId) || p.investigationId || "";
    if (p.short && full && p.investigationId && p.investigationId !== full.investigationId) warnings.push(`${p.path}: names investigation ${p.investigationId} but its full form ${full.path} names ${full.investigationId || "none"}; following the full form`);
    const context = { twin: twin ? { ...link(twin), short: twin.short } : null, investigation: null };
    if (id && !investigationsById[id]) {
      if (p.investigationId) warnings.push(`${p.path}: investigation ${id} has no investigations/${id}.md with a header`);
    } else if (id) {
      const inv = investigationsById[id];
      const order = inv.pieces.map((x) => x.path);
      const at = order.indexOf(full ? full.path : p.path);
      // A short form's neighbours are the other short forms where they exist.
      const near = (x) => (x ? (p.short && x.twin ? x.twin : link(x)) : null);
      const isCurrent = inv.current && (inv.current.path === p.path || (full && inv.current.path === full.path));
      context.investigation = { title: inv.title, url: inv.url };
      context.current = isCurrent ? null : inv.current;
      context.prev = at > 0 ? near(inv.pieces[at - 1]) : null;
      context.next = at >= 0 && at < order.length - 1 ? near(inv.pieces[at + 1]) : null;
    }
    // A short form shows, as links, the dated notices its full form carries
    // and it does not, so a correction made to one is never missing from the other.
    if (p.short && twin) {
      const own = new Set((p.notices || []).map((n) => `${n.iso} ${n.kind}`));
      context.fullNotices = (twin.notices || []).filter((n) => !own.has(`${n.iso} ${n.kind}`))
        .map((n) => ({ label: n.label, date: n.day, iso: n.iso, url: `${twin.url}#${n.id}` }));
    }
    p.context = context;
  }

  // One entry per study directory: the write-up first, then the other files.
  const studies = dirs
    .filter((d) => /^studies\/[^/]+$/.test(d))
    .map((d) => {
      const id = d.split("/")[1];
      const inDir = pages.filter((p) => path.posix.dirname(p.path) === d);
      const writeup =
        inDir.find((p) => path.posix.basename(p.path, ".md") === id) || inDir.find((p) => p.header) || null;
      const sorted = inDir.sort((a, b) => a.path.localeCompare(b.path));
      // Without a write-up yet, the study is led by its brief or first file.
      const lead = writeup || sorted.find((p) => path.posix.basename(p.path) === "brief.md") || sorted[0];
      const others = sorted.filter((p) => p !== lead);
      // The working notes written at each read, newest first, and the study's
      // last change counted over the whole folder, so a read moves the date.
      const below = pages.filter((p) => p.path.startsWith(`${d}/`));
      const checkpoints = below
        .filter((p) => [`${d}/checkpoints`, `${d}/readings`].includes(path.posix.dirname(p.path)))
        .map((p) => ({ ...link(p), ...checkpointWhen(p), inShort: p.inShortFrom === "in short" ? p.inShort : "" }))
        .sort((a, b) => b.key.localeCompare(a.key) || b.path.localeCompare(a.path));
      let time = Math.max(0, ...below.map((p) => p.time));
      for (const [file, t] of dates) if (file.startsWith(`${d}/`) && t > time) time = t;
      // Without a record, the page shows the brief's question, not its In short,
      // whose plan ("nothing has been read yet") goes stale once reads begin.
      const qm = !writeup && lead ? (bodies.get(lead.path) || "").match(/^##\s+(?:The )?[Qq]uestion\b[^\n]*\n+([\s\S]*?)(?:\n\s*\n|$)/m) : null;
      const question = qm && !qm[1].trim().startsWith("|") && !qm[1].trim().endsWith(":") ? plainText(qm[1].trim()) : "";
      return { id, dir: d, url: `/${d}/`, source: sourceUrl(d, true, revision), writeup, lead, others, checkpoints, time, changed: formatDate(time), inShort: lead ? lead.inShort : "", inShortFrom: lead ? lead.inShortFrom : "", question,
        // The record's dated notices: its In short can be out of date without them.
        notices: writeup ? datedNotices(bodies.get(writeup.path)).map((n) => ({ iso: n.iso, kind: n.kind, markdown: n.markdown })) : [] };
    })
    .filter((s) => s.lead)
    .sort((a, b) => b.id.localeCompare(a.id, "en", { numeric: true }));

  // A study's newest checkpoint is live for seven days after its read, then provisional.
  for (const s of studies) if (s.checkpoints[0]) s.checkpoints[0].recent = buildDate.getTime() - new Date(`${s.checkpoints[0].key.slice(0, 10)}T00:00:00Z`).getTime() <= 7 * 86400000;
  const notes = pages
    .filter((p) => p.section === "notes")
    .map((p) => {
      // By the day the note gives in its header, else the day it last changed.
      const day = headerDate(p.header && p.header.find((f) => f.key.toLowerCase() === "date")?.value) || new Date(p.time);
      return { ...p, sortDay: Math.floor(day.getTime() / 86400000) };
    })
    .sort((a, b) => b.sortDay - a.sortDay || b.time - a.time || b.path.localeCompare(a.path));

  // Essays by publication date, newest first, as pieces are.
  const essays = pages.filter((p) => p.essay).sort(byPublished);
  const releasedEssays = essays.filter((p) => !p.draft);

  // Directories with an index page, so that links to them resolve.
  const siteDirs = new Set(SECTION_DIRS.filter((d) => dirs.includes(d)));
  for (const s of studies) siteDirs.add(s.dir);

  // The site's description, from site/site.json; else the first sentence of
  // AGENTS.md's first paragraph.
  let strap = "";
  let siteUrl = "";
  try {
    const site = JSON.parse(fs.readFileSync(siteFile, "utf8"));
    strap = String(site.description || "").trim();
    siteUrl = String(site.url || "").trim().replace(/\/+$/, "");
  } catch {
    // No site.json: fall back to AGENTS.md below.
  }
  if (!strap && byPath["AGENTS.md"]) {
    const agents = fs.readFileSync(path.join(root, "AGENTS.md"), "utf8").replace(/\r\n?/g, "\n");
    const para = agents.split(/\n\s*\n/).find((b) => b.trim() && !/^#/.test(b.trim())) || "";
    const m = plainText(para).match(/^(.+?[.!?])(\s|$)/);
    strap = m ? m[1] : plainText(para);
  }

  const stories = buildStories(pages, byPath, bodies);
  for (const story of stories) siteDirs.add(story.url.replace(/^\/|\/$/g, ""));
  siteDirs.add("follow");
  siteDirs.add("working");
  siteDirs.add("this-week");
  const front = frontInfo({ source: files.includes("README.md") ? fs.readFileSync(path.join(root, "README.md"), "utf8") : "",
    config: fs.existsSync(path.join(root, "site/sections.md")) ? fs.readFileSync(path.join(root, "site/sections.md"), "utf8") : "",
    byPath, bodies, images, pieces: fulls, essays: releasedEssays, investigations, logs: stories.map((s) => s.log.path), now: buildDate });
  for (const section of front.sections) siteDirs.add(section.url.replace(/^\/|\/$/g, ""));
  // A piece in no investigation that leads a section front says it belongs
  // there, so a reader can tell where the map piece, for one, sits.
  for (const p of pieces) {
    if (!p.context || p.context.investigation) continue;
    const home = front.sections.find((section) => section.lead && (section.lead.path === p.path || (twinOf.get(p.path) && section.lead.path === twinOf.get(p.path).path)));
    if (home) p.context.section = { title: home.title, url: home.url };
  }
  // The reader's content model: label, summary, status, home and next.
  applyModel({ pieces, essays: releasedEssays, investigations, labels: front.topicLabels, summaries: front.summaries, twinOf, warnings });
  // A study's plain name for the "you are here" line: its label in site/sections.md, else its title without the code.
  const studyLabels = Object.fromEntries(studies.map((st) => [st.id, front.labels[st.dir] || front.labels[`${st.dir}/`] || (withoutCode(st.lead.title).length <= 70 ? withoutCode(st.lead.title) : "This study")]));
  const watchSection = front.sections.find(section => section.id === "watch");
  watchSection.entries.unshift(...stories.map(story => ({ title: story.title, url: story.url, path: story.path, compactSummary: story.ended ? "Reviewed notices and unreviewed watch logs in one dated thread, now ended." : "Reviewed notices and unreviewed watch logs in one dated thread.", entryKind: story.ended ? "Developing story, ended" : "Developing story", entryDate: (story.ended && story.ended.label) || (story.entries.length ? story.entries.map((e) => e.iso).sort().at(-1) && formatDate(new Date(`${story.entries.map((e) => e.iso).sort().at(-1)}T00:00:00Z`)) : "") || story.account.revised || story.account.published })));

  const repo = {
    root,
    front,
    stories,
    pages,
    byPath,
    images,
    fileSet: new Set(files),
    dirSet: new Set(dirs),
    siteDirs,
    pieces,
    pieceGroups,
    shorts,
    essays,
    releasedEssays,
    hasEssays: dirs.includes("essays"),
    investigations,
    investigationsById,
    studyHome,
    studyLabels,
    hasInvestigations: dirs.includes("investigations"),
    hasAbout,
    studies,
    notes,
    strap,
    siteUrl,
    warnings,
    commit,
    revision,
    commitUrl: commit ? `${REPO_URL}/commit/${commit.split(" ")[0]}` : "",
    repoUrl: REPO_URL,
    buildDate: formatDate(buildDate),
    buildIso: buildDate.toISOString(),
    // The front page's dated "This week" block, kept in one file the scheduled run updates.
    thisWeek: linkWeekItems(thisWeek(fs.existsSync(path.join(root, THIS_WEEK)) ? fs.readFileSync(path.join(root, THIS_WEEK), "utf8") : "", buildDate), { studyHome, siteDirs }),
    // The day's line (Live) and what we've learned (shown once reviewed), both from site/ files.
    today: todayLine(fs.existsSync(path.join(root, THIS_WEEK)) ? fs.readFileSync(path.join(root, THIS_WEEK), "utf8") : "", buildDate),
    learned: learnedInfo(fs.existsSync(path.join(root, "site/learned.md")) ? fs.readFileSync(path.join(root, "site/learned.md"), "utf8") : "", process.env.LIGHTHOUSE_PREVIEW === "drafts"),
  };
  // The front page's cards, all from released material: each "What we've
  // learned" item gets its piece's illustration and kind, status and date,
  // and each investigation gets its newest This week item, by the item's
  // "More in" link or a direct link to the investigation page.
  if (repo.learned) repo.learned.cards = repo.learned.items.map((it) => {
    const p = byPath[it.path];
    return p ? { ...it, url: p.url, label: p.reader?.label || '', kicker: cardKicker(p), figure: leadFigure(it.path, bodies.get(it.path) || '', images, p.frontFigure) } : null;
  }).filter(Boolean);
  // The lead story's kicker, and its headline: the short one site/learned.md
  // gives it where it is there, else its title.
  if (front.lead) {
    front.lead.kicker = cardKicker(byPath[front.lead.path]);
    front.lead.topic = byPath[front.lead.path].reader?.label || '';
    front.lead.headline = repo.learned?.cards.find((c) => c.path === front.lead.path)?.headline || front.lead.listTitle || front.lead.title;
  }
  for (const inv of front.investigations) {
    inv.latest = latestFor(inv, repo.thisWeek?.items);
  }
  // The front page's Explore list: the rest of Lighthouse, each with a count
  // where the build can count it exactly, so the breadth shows and stays true.
  const has = (d) => siteDirs.has(d) || Boolean(byPath[`${d}.md`]);
  const n = (k, one, many) => `${k} ${k === 1 ? one : many}`;
  repo.explore = [
    has("studies") && { url: "/studies/", title: "Studies", note: `${n(studies.length, "study", "studies")}, each with its question, its data and its record` },
    has("articles") && { url: "/articles/", title: "Findings", note: `${n(fulls.filter((p) => p.released).length, "finding", "findings")}, each reviewed against its sources` },
    releasedEssays.length && { url: "/essays/", title: "Essays", note: `${n(releasedEssays.length, "essay", "essays")}: readings of the evidence, marked as readings` },
    byPath["observations.md"] && { url: byPath["observations.md"].url, title: "What we've observed", note: "every study and the reads the schedule records for it, then an earlier hand-kept account of whose instruments we relied on" },
    files.includes("notes/knowledge-lineage/graph.json") && { url: "/map/knowledge-lineage/", title: "A map of what we know", note: "how each finding rests on its studies and sources" },
    has("map") && { url: "/map/", title: "Who watches the internet", note: "the public instruments we rely on, and where each one stops" },
    byPath["data-and-replay.md"] && { url: byPath["data-and-replay.md"].url, title: "Data and replay", note: "the data we keep, and how to rerun a study" },
    byPath["corrections.md"] && { url: byPath["corrections.md"].url, title: "Corrections", note: "every correction we've made, and why" },
    files.includes("schedule/due.csv") && { url: "/schedule/", title: "The schedule", note: "what each run did, and what comes next" },
    byPath["glossary.md"] && { url: byPath["glossary.md"].url, title: "Glossary", note: "the terms we use, in plain words" },
  ].filter(Boolean);
  // The full This week page puts the day's line under its own day when that day has items.
  repo.todayInWeek = Boolean(repo.today && repo.thisWeek && repo.thisWeek.days.some((d) => d.iso === repo.today.iso));
  repo.feeds = feedCatalog(repo);
  return repo;
}
