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
// `YYYY-MM-DD | reported|lighthouse | [front |] sentence`; at most three front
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
    const m = item.match(/^(\d{4}-\d{2}-\d{2})\s*\|\s*(reported|lighthouse)\s*\|(?:\s*(front)\s*\|)?([\s\S]+)$/i);
    if (!m) { out.push(`${where}: not "YYYY-MM-DD | reported or lighthouse | [front |] sentence"`); continue; }
    if (m[3] && m[1] >= from && m[1] <= to) fronts += 1;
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
    if (notice && date && notice > date) out.push(`${where}: ${path} has a notice of ${notice}, after this file's date ${date}; check the item still holds`);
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
  return problems;
}
