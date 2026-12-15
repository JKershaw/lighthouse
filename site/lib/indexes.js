// Reference pages generated from the canonical records instead of kept by
// hand: the notices on corrections.md, the publication record on releases.md
// and the study index on observations.md. Each page keeps its own authored
// text (an introduction and any history or incidents written there); the
// build places the generated part before the page's first section heading.
import { formatDate, plainText } from './repo.js';
import { readsOf } from './investigation-now.js';
import { firstSentence } from './front.js';

const KIND = { correction: 'Correction', 'later-evidence': 'Later evidence' };
// The full stop after a title, unless the title ends a sentence itself.
const stopAfter = (title) => (/[.?!]["”’)]?$/.test(title) ? '' : '.');
const byNewest = (a, b) => b.iso.localeCompare(a.iso) || a.title.localeCompare(b.title);

// A notice's own opening sentence, after its bold dated lead, as plain text.
export function noticeLead(markdown) {
  const text = String(markdown || '').replace(/^\*\*[^*]*\*\*\s*/, '');
  return plainText(firstSentence(text.split(/\n\s*\n/)[0].replace(/\s*\n\s*/g, ' ')));
}

const released = (repo) => [...(repo.pieces || []), ...(repo.releasedEssays || [])].filter((p) => p.released);

// Every dated notice on a released piece, short form or essay, newest first.
export function noticeIndex(repo) {
  const entries = released(repo).flatMap((p) => (p.notices || []).map((n) => ({
    iso: n.iso, date: formatDate(n.time), kind: n.kind, label: KIND[n.kind],
    title: p.title, stop: stopAfter(p.title), url: `${p.url}#${n.id}`, pieceUrl: p.url, short: Boolean(p.short), essay: Boolean(p.essay),
    lead: noticeLead(n.markdown),
  }))).sort(byNewest);
  const main = entries.filter((e) => !e.short);
  const count = (list, kind) => list.filter((e) => e.kind === kind).length;
  const on = (list, pred) => new Set(list.filter(pred).map((e) => e.pieceUrl)).size;
  return {
    main, shorts: entries.filter((e) => e.short),
    counts: { all: main.length, corrections: count(main, 'correction'), later: count(main, 'later-evidence'),
      pieces: on(main, (e) => !e.essay), essays: on(main, (e) => e.essay) },
  };
}

// Dated revisions in a piece's `revised:` header that no notice of the same
// day on that piece already shows; a short form's revision joins its full
// form's when both have it, and is listed on its own when only it has it.
export function revisionIndex(repo) {
  const groups = (repo.pieceGroups || []).filter((g) => g.twin);
  const twinOf = new Map(groups.map((g) => [g.lead.path, g.twin]));
  const fullOf = new Map(groups.map((g) => [g.twin.path, g.lead]));
  const days = (p) => new Set((p.revisions || []).filter((r) => r.time).map((r) => r.iso));
  return released(repo).flatMap((p) => (p.revisions || []).filter((r) => r.time).filter((r) => {
    if ((p.notices || []).some((n) => n.iso === r.iso)) return false;
    const full = p.short && fullOf.get(p.path);
    return !(full && days(full).has(r.iso));
  }).map((r) => {
    const twin = twinOf.get(p.path);
    return { iso: r.iso, date: r.date, title: p.title + (p.short ? ' (short form)' : ''), url: p.url, text: plainText(r.text),
      withShort: Boolean(twin && (twin.revisions || []).some((t) => t.iso === r.iso)) };
  })).sort(byNewest);
}

// The publication record: each day's first releases, notices and revisions.
export function releaseIndex(repo) {
  const twinOf = new Map((repo.pieceGroups || []).filter((g) => g.twin).map((g) => [g.lead.path, g.twin]));
  const events = [
    ...released(repo).filter((p) => !p.short || ![...twinOf.values()].includes(p)).map((p) => ({
      iso: p.publishedIso, what: p.essay ? 'Essay' : p.short ? 'Short form' : 'Finding', title: p.title, url: p.url,
      note: twinOf.get(p.path) ? 'with its short form' : '' })),
    ...noticeIndex(repo).main.map((n) => ({ iso: n.iso, what: n.label, title: n.title, url: n.url, note: '' })),
    ...revisionIndex(repo).map((r) => ({ iso: r.iso, what: 'Revised', title: r.title, url: r.url, note: r.withShort ? 'with its short form' : '' })),
  ];
  // A short form's own notice, on a day its full form has none of that kind.
  const fullOf = new Map((repo.pieceGroups || []).filter((g) => g.twin).map((g) => [g.twin.url, g.lead.url]));
  const notices = noticeIndex(repo);
  const mainKey = new Set(notices.main.map((n) => `${n.iso} ${n.kind} ${n.pieceUrl}`));
  for (const n of notices.shorts) {
    if (!mainKey.has(`${n.iso} ${n.kind} ${fullOf.get(n.pieceUrl)}`)) events.push({ iso: n.iso, what: n.label, title: n.title, url: n.url, note: 'its short form' });
  }
  // A record released as a reviewed answer on its investigation page, from its own header (status: released YYYY-MM-DD).
  for (const study of repo.studies || []) {
    const w = study.writeup;
    if (w && w.record && w.record.released && w.record.releasedIso) events.push({ iso: w.record.releasedIso, what: 'Record', title: w.title, url: study.url, note: /carried/.test(w.record.status || '') ? 'released as a reviewed record, also carried by a piece' : 'released as a reviewed record, no piece' });
  }
  const days = [];
  for (const e of events.sort((a, b) => b.iso.localeCompare(a.iso))) {
    if (days.at(-1)?.iso !== e.iso) days.push({ iso: e.iso, date: formatDate(new Date(`${e.iso}T00:00:00Z`)), events: [] });
    days.at(-1).events.push(e);
  }
  return days;
}

// One row per study: its plain name, its investigation, the completed
// observation reads the schedule records (how many, first and last), and its
// newest checkpoint. Reads are the schedule's unit (investigation-now.js);
// a study with none recorded says so rather than showing a zero.
export function observationIndex(repo, schedule) {
  const reads = readsOf(schedule && schedule.rows, repo);
  return (repo.studies || []).map((s) => {
    const mine = reads.filter((r) => r.study === s.id);
    const checkpoint = s.checkpoints && s.checkpoints[0];
    return {
      id: s.id, url: s.url, title: (repo.studyLabels || {})[s.id] || s.id,
      home: (repo.studyHome || {})[s.id] || null,
      reads: mine.length, first: mine.at(-1) ? formatDate(new Date(`${mine.at(-1).iso}T00:00:00Z`)) : '',
      last: mine[0] ? formatDate(new Date(`${mine[0].iso}T00:00:00Z`)) : '',
      checkpoint: checkpoint ? { url: checkpoint.url, key: checkpoint.key.slice(0, 10) } : null,
    };
  }).sort((a, b) => b.id.localeCompare(a.id, 'en', { numeric: true }));
}

// The pages that carry a generated part, and the template that renders it.
export const GENERATED = {
  'corrections.md': 'generated-corrections.njk',
  'releases.md': 'generated-releases.njk',
  'observations.md': 'generated-observations.njk',
};

// Places generated HTML before the first section heading of a page's HTML,
// or at its end when it has none.
export function beforeFirstH2(html, generated) {
  const text = String(html || '');
  const at = text.search(/<h2[\s>]/);
  return at < 0 ? text + generated : text.slice(0, at) + generated + text.slice(at);
}
