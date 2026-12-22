// Mechanical checks of the two editorial files the front page reads
// (site/this-week.md and site/learned.md), and of the conventions the site
// parses from the records (notices, investigation headers), so that editors
// and reviewers spend their attention on meaning, evidence and attribution
// rather than format.
// Each check returns plain messages; the command (site/content-check.mjs)
// reports them and does not block a build or a deploy.
import { headerField, parseHeader } from './header.js';
import { datedNotices } from './updates.js';

const body = (source) => String(source || '').replace(/^﻿/, '').replace(/^\s*<!--[\s\S]*?-->\s*/, '');
// Text a reader sees: link targets and code spans removed.
const visible = (md) => String(md || '').replace(/\]\([^)]*\)/g, ']').replace(/`[^`]*`/g, '');
const CODE = /\b(?:LH\d{3}|[PRL]-\d{4})\b/;
const DASH = /[–—]/;

function sentenceProblems(where, md) {
  const out = [];
  const text = visible(md);
  if (CODE.test(text)) out.push(`${where}: an internal code in the text (${text.match(CODE)[0]})`);
  if (DASH.test(text)) out.push(`${where}: an en or em dash`);
  return out;
}

// site/this-week.md: `today: YYYY-MM-DD | sentence` and items
// `YYYY-MM-DD | reported|lighthouse | [front |] [decision |] sentence`; at most three front
// marks among the items inside the week that ends on `now`.
export function checkThisWeek(source, now = new Date()) {
  const header = parseHeader(body(source));
  if (!header) return ['site/this-week.md: no header (title:, today:, items:)'];
  const out = [];
  const today = headerField(header.fields, 'today')?.value || '';
  if (today) {
    const m = today.match(/^(\d{4}-\d{2}-\d{2})\s*\|\s*([\s\S]+)$/);
    if (!m) out.push('site/this-week.md today: not "YYYY-MM-DD | sentence"');
    else out.push(...sentenceProblems('site/this-week.md today', m[2]));
  }
  const to = now.toISOString().slice(0, 10);
  const from = new Date(Date.parse(`${to}T00:00:00Z`) - 6 * 86400000).toISOString().slice(0, 10);
  let fronts = 0;
  for (const [i, item] of (headerField(header.fields, 'items')?.items || []).entries()) {
    const where = `site/this-week.md item ${i + 1}`;
    const m = item.match(/^(\d{4}-\d{2}-\d{2})\s*\|\s*(reported|lighthouse)\s*\|((?:\s*(?:front|decision)\s*\|)*)([\s\S]+)$/i);
    if (!m) { out.push(`${where}: not "YYYY-MM-DD | reported or lighthouse | [front |] [decision |] sentence"`); continue; }
    if (/front/i.test(m[3]) && m[1] >= from && m[1] <= to) fronts += 1;
    out.push(...sentenceProblems(where, m[4]));
  }
  if (fronts > 3) out.push(`site/this-week.md: ${fronts} items in this week are marked front; only the first three count`);
  return out;
}

// site/learned.md: each item names a released piece or essay, its review
// notes exist, and its date is not older than the latest correction or later
// evidence on a piece it retells (which would need the text checked again).
export function checkLearned(source, repo) {
  const header = parseHeader(body(source));
  if (!header) return ['site/learned.md: no header'];
  const out = [];
  const date = headerField(header.fields, 'date')?.value || '';
  // `checked: YYYY-MM-DD (note)`: the items were read again against notices
  // added since `date` and still hold, with the text unchanged.
  const checked = ((headerField(header.fields, 'checked')?.value || '').match(/^\d{4}-\d{2}-\d{2}/) || [''])[0];
  const since = checked > date ? checked : date;
  if (!/^\d{4}-\d{2}-\d{2}$/.test(date)) out.push('site/learned.md: date is not YYYY-MM-DD');
  for (const note of headerField(header.fields, 'reviews')?.items || []) {
    if (!repo.byPath[note.trim()]) out.push(`site/learned.md: review ${note.trim()} is not in the repository`);
  }
  for (const [i, item] of (headerField(header.fields, 'items')?.items || []).entries()) {
    const [path, headline, ...rest] = item.split('|').map((x) => x.trim());
    const where = `site/learned.md item ${i + 1}`;
    if (!path || !headline || !rest.length) { out.push(`${where}: not "path | headline | sentence"`); continue; }
    const page = repo.byPath[path];
    if (!page) { out.push(`${where}: ${path} is not in the repository`); continue; }
    if (!page.released) out.push(`${where}: ${path} is not released`);
    out.push(...sentenceProblems(where, `${headline} ${rest.join('|')}`));
    const notice = (page.notices || []).map((n) => n.iso).sort().at(-1);
    if (notice && since && notice > since) out.push(`${where}: ${path} has a notice of ${notice}, after this file's date ${since}; check the item still holds, then set checked:`);
  }
  return out;
}

// The records' parsed conventions, over the real files: the repository
// model's own warnings (membership, investigation ids, header paths) and any
// line shaped like a notice that does not parse as one, which would leave a
// correction without its anchor, feed entry and place in corrections.md.
export function checkRecords(repo, read) {
  const problems = [...(repo.warnings || [])];
  const loose = /^>\s*\*\*(?:Correction|Later evidence)\b/gim;
  for (const p of [...(repo.pieces || []), ...(repo.essays || [])]) {
    const text = read(p.path);
    const seen = (text.match(loose) || []).length;
    const parsed = datedNotices(text).length;
    if (seen !== parsed) problems.push(`${p.path}: ${seen} notice lines, ${parsed} parsed as dated notices (expected "> **Correction, 4 December 2026.**")`);
  }
  problems.push(...checkStanding(repo, read));
  return problems;
}

const XY = (v) => (String(v || '').match(/^\s*(\d+)\.(\d+)/) || []).slice(1).map(Number);
const older = (a, b) => a.length && b.length && (a[0] < b[0] || (a[0] === b[0] && a[1] < b[1]));

// The drift checks of 15 December 2026 (notes/site-architecture/04-drift-audit.md):
// a record states its version, review and release in its header; a hand summary that names a record's version names the
// current one (dated checkpoints and notes are history, and are skipped); an
// investigation lists the studies its page links; and each incident note is
// listed. (A short form shows its full form's notices by itself: repo.js.)
export function checkStanding(repo, readFile) {
  const read = (rel) => String((readFile && readFile(rel)) || '');
  const problems = [];
  const versions = new Map();
  for (const study of repo.studies || []) {
    const rel = `studies/${study.id}/${study.id}.md`;
    const text = read(rel);
    if (!text) continue;
    const fields = (parseHeader(text) || {}).fields;
    const value = (name) => (headerField(fields, name)?.value || '').trim();
    const missing = [];
    if (!XY(value('version')).length) missing.push('version: X.Y');
    if (!/^\d{4}-\d{2}-\d{2}/.test(value('date'))) missing.push('date: YYYY-MM-DD');
    if (!/^(\d+\.\d+|none)\b/.test(value('reviewed'))) missing.push('reviewed: X.Y (notes) or none');
    if (!/^(released \d{4}-\d{2}-\d{2}|not released)\b/.test(value('status'))) missing.push('status: released YYYY-MM-DD or not released');
    if (missing.length) problems.push(`${rel}: header lacks ${missing.join(', ')}`);
    versions.set(study.id, XY(value('version')));
    // A released record's opening must not still call it unreleased.
    const opening = (text.match(/^\*\*In short\.\*\*[^\n]*/m) || [''])[0];
    if (/^released\b/.test(value('status')) && /\bnot (yet )?released\b/i.test(opening)) problems.push(`${rel}: header says ${value('status').split(/[;(]/)[0].trim()}, but the In short says "not released"`);
  }
  // Hand summaries: "[...](studies/LH047/LH047.md) is version 0.6", "record version 0.4", "(record 0.3".
  const summaries = ['programme.md', 'README.md', 'about.md', 'site/this-week.md', 'site/learned.md', ...(repo.investigations || []).map((i) => i.path)];
  const named = /studies\/(LH\d{3})\/\1\.md\)[^.\n]{0,40}?\b(?:is |at )?(?:record |version |record version )(\d+\.\d+)/g;
  for (const rel of summaries) {
    let dated = false;
    for (const [line, n] of read(rel).split('\n').map((l, i) => [l, i + 1])) {
      const day = /\b\d{1,2} [A-Z][a-z]+ \d{4}\b/;
      if (/^#{1,6} /.test(line)) dated = day.test(line);
      if (dated || /^(\*\*[^*]*|Dated note, )/.test(line) && day.test(line.slice(0, 80))) continue;
      for (const m of line.matchAll(named)) {
        const current = versions.get(m[1]);
        if (current && older(XY(m[2]), current)) problems.push(`${rel}:${n}: names ${m[1]} version ${m[2]}; the record is at ${current.join('.')}`);
      }
    }
  }
  // programme.md's Answered entries ("**LHnnn Title.** ...") each name their
  // record's version, so a record that moves on is flagged above until its
  // answer here is read again.
  const programme = read('programme.md');
  const answered = (programme.split(/^## Answered\b/m)[1] || '').split(/^## /m)[0];
  for (const m of answered.matchAll(/^\*\*(LH\d{3}) [^\n]*/gm)) {
    const id = m[1];
    if (!versions.has(id)) continue;
    const named = new RegExp(`studies/${id}/${id}\\.md\\)[^.\\n]{0,40}?\\b(?:is |at )?(?:record |version |record version )\\d+\\.\\d+`);
    if (!named.test(m[0])) problems.push(`programme.md: the Answered entry for ${id} names no record version (write "[record](studies/${id}/${id}.md) version X.Y")`);
  }
  for (const inv of repo.investigations || []) {
    const listed = new Set((inv.studies || []).map((s) => s.study || (s.path || '').split('/')[1]));
    const linked = new Set([...read(inv.path).matchAll(/\(\.\.\/studies\/(LH\d{3})\//g)].map((m) => m[1]));
    for (const id of linked) if (!listed.has(id)) problems.push(`${inv.path}: links ${id} but its studies: list does not include it`);
  }
  const corrections = read('corrections.md');
  // Two sessions can pick the same review number; each R-number names one review.
  const byNumber = new Map();
  for (const f of repo.reviewNotes || []) { const k = f.slice(0, 6); byNumber.set(k, new Set([...(byNumber.get(k) || []), f.replace(/\.md$/, '')])); }
  for (const [k, names] of byNumber) if (names.size > 1) problems.push(`notes/: ${k} names ${names.size} reviews (${[...names].join(', ')}); give the later one the next free number`);
  for (const dir of repo.incidentDirs || []) if (!corrections.includes(`notes/incidents/${dir}`)) problems.push(`corrections.md: does not link notes/incidents/${dir}`);
  return problems;
}
