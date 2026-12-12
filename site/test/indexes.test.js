// The generated reference pages (lib/indexes.js): notices, revisions,
// the publication record and the study index come from the records.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { noticeIndex, revisionIndex, releaseIndex, observationIndex, noticeLead, beforeFirstH2 } from '../lib/indexes.js';
import { datedNotices } from '../lib/updates.js';

const notices = datedNotices('> **Correction, 4 December 2026.** The figure was wrong. It is now right.\n\n> **Later evidence, 27 September 2026.** A later read.\n');
const full = { path: 'articles/a.md', url: '/articles/a/', title: 'Is it so?', released: true, publishedIso: '2026-09-20', notices,
  revisions: [{ iso: '2026-09-28', date: '28 September 2026', time: Date.UTC(2026, 8, 28), text: 'Retitled.' }] };
const short = { path: 'articles/short/a.md', url: '/articles/short/a/', title: 'Is it so, short', short: true, released: true, publishedIso: '2026-09-20', notices: notices.slice(0, 1),
  revisions: [{ iso: '2026-09-28', time: Date.UTC(2026, 8, 28), text: 'Retitled.' }] };
const essay = { path: 'essays/e.md', url: '/essays/e/', title: 'A reading', essay: true, released: true, publishedIso: '2026-10-01', notices: [], revisions: [] };
const draft = { path: 'articles/d.md', url: '/articles/d/', title: 'Draft', released: false, draft: true, publishedIso: '2026-10-02', notices, revisions: [] };
const repo = { pieces: [full, short, draft], releasedEssays: [essay], pieceGroups: [{ lead: full, twin: short }, { lead: draft, twin: null }] };

test('notices: every notice on a released piece, newest first, with its own opening sentence and anchor', () => {
  const ix = noticeIndex(repo);
  assert.deepEqual(ix.main.map((n) => [n.iso, n.label, n.url, n.lead, n.stop]), [
    ['2026-12-04', 'Correction', '/articles/a/#notice-2026-12-04-correction', 'The figure was wrong.', ''],
    ['2026-09-27', 'Later evidence', '/articles/a/#notice-2026-09-27-later-evidence', 'A later read.', ''],
  ]);
  assert.equal(ix.shorts.length, 1);
  assert.deepEqual(ix.counts, { all: 2, corrections: 1, later: 1, pieces: 1, essays: 0 });
  assert.equal(noticeLead('**Correction, 1 May 2026.** One [linked](x.md) thing. Then more.\nOn a new line.'), 'One linked thing.');
});

test('revisions and the publication record come from the headers; drafts are left out', () => {
  assert.deepEqual(revisionIndex(repo).map((r) => [r.iso, r.title, r.withShort]), [['2026-09-28', 'Is it so?', true]]);
  const days = releaseIndex(repo);
  assert.deepEqual(days.map((d) => [d.iso, d.events.map((e) => e.what)]), [
    ['2026-12-04', ['Correction']], ['2026-10-01', ['Essay']], ['2026-09-28', ['Revised']],
    ['2026-09-27', ['Later evidence']], ['2026-09-20', ['Finding']],
  ]);
  assert.equal(days.at(-1).events[0].note, 'with its short form');
  assert.ok(!JSON.stringify(days).includes('Draft'));
});

test('the study index counts completed observation reads from the schedule, blank where none are recorded', () => {
  const studies = [{ id: 'LH002', url: '/studies/LH002/', checkpoints: [{ url: '/c/', key: '2026-11-03T' }] }, { id: 'LH010', url: '/studies/LH010/', checkpoints: [] }];
  const row = (id, study, updated, extra = {}) => ({ id, study, updated, kind: 'observe', state: 'done', ...extra });
  const rows = [row('a', 'LH002', '2026-11-01'), row('b', 'LH002', '2026-11-03T10:00Z'), row('c', 'LH002', '2026-11-04', { kind: 'analyse' })];
  const ix = observationIndex({ studies, studyLabels: { LH002: 'Two' }, studyHome: { LH002: { title: 'Inv', url: '/i/' } } }, { rows });
  assert.deepEqual(ix.map((r) => [r.id, r.title, r.reads, r.first, r.last, r.checkpoint?.key, r.home?.title]), [
    ['LH010', 'LH010', 0, '', '', undefined, undefined],
    ['LH002', 'Two', 2, '1 November 2026', '3 November 2026', '2026-11-03', 'Inv'],
  ]);
});

test('the generated part goes before the first section heading', () => {
  assert.equal(beforeFirstH2('<h1>T</h1><p>Intro.</p><h2 id="x">X</h2>', '<G>'), '<h1>T</h1><p>Intro.</p><G><h2 id="x">X</h2>');
  assert.equal(beforeFirstH2('<p>Only.</p>', '<G>'), '<p>Only.</p><G>');
});
