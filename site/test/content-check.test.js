// The mechanical checks of site/this-week.md and site/learned.md.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { checkThisWeek, checkLearned, checkRecords, checkStanding } from '../lib/content-check.js';

test('this week: format, internal codes, dashes and the front-page three are checked', () => {
  const now = new Date('2026-11-18T12:00:00Z');
  const ok = ['title: This week', 'today: 2026-11-18 | We read [the record](studies/LH055/LH055.md).', 'items:',
    '- 2026-11-18 | lighthouse | front | A.', '- 2026-11-17 | reported | B.'].join('\n');
  assert.deepEqual(checkThisWeek(ok, now), []);
  const bad = ['title: This week', 'today: soon | x', 'items:',
    '- 2026-11-18 | rumour | A.', '- 2026-11-18 | lighthouse | Study LH055 found it.', '- 2026-11-17 | lighthouse | One — two.',
    ...['a', 'b', 'c', 'd'].map((x) => `- 2026-11-16 | reported | front | ${x}.`), '- 2026-11-01 | reported | front | Outside the week.'].join('\n');
  const problems = checkThisWeek(bad, now);
  assert.ok(problems.some((p) => p.includes('today: not')));
  assert.ok(problems.some((p) => p.includes('item 1: not')));
  assert.ok(problems.some((p) => p.includes('internal code in the text (LH055)')));
  assert.ok(problems.some((p) => p.includes('en or em dash')));
  assert.ok(problems.some((p) => p.includes('4 items in this week are marked front')));
});

test('learned: items name released pieces, reviews exist, and a later notice asks for a recheck', () => {
  const repo = { byPath: {
    'articles/a.md': { released: true, notices: [{ iso: '2026-11-20' }] },
    'articles/b.md': { released: false, notices: [] },
    'notes/R-0001.md': {},
  } };
  const source = ['date: 2026-11-18', 'status: reviewed', 'reviews:', '- notes/R-0001.md', '- notes/R-9999.md', 'items:',
    '- articles/a.md | A headline | A sentence.', '- articles/b.md | B | Not released.', '- articles/c.md | C | Missing.', '- just text'].join('\n');
  const problems = checkLearned(source, repo);
  assert.deepEqual(problems, [
    'site/learned.md: review notes/R-9999.md is not in the repository',
    'site/learned.md item 1: articles/a.md has a notice of 2026-11-20, after this file\'s date 2026-11-18; check the item still holds, then set checked:',
    'site/learned.md item 2: articles/b.md is not released',
    'site/learned.md item 3: articles/c.md is not in the repository',
    'site/learned.md item 4: not "path | headline | sentence"',
  ]);
});

test('records: model warnings and notice lines that do not parse are reported', () => {
  const files = {
    'articles/a.md': '# A\n\n> **Correction, 4 December 2026.** Fixed.\n',
    'articles/b.md': '# B\n\n> **Correction 4 December.** No comma, no year.\n',
  };
  const repo = { warnings: ['investigations/x.md: lists articles/c.md, whose header does not name investigation x; not shown as a member'],
    pieces: [{ path: 'articles/a.md' }, { path: 'articles/b.md' }], essays: [] };
  const problems = checkRecords(repo, (rel) => files[rel]);
  assert.equal(problems.length, 2);
  assert.ok(problems[0].includes('not shown as a member'));
  assert.ok(problems[1].startsWith('articles/b.md: 1 notice lines, 0 parsed'));
});

test('standing: record headers, release notes, named versions, membership and incidents are checked', () => {
  const head = (v, reviewed, status) => `title: Q\nversion: ${v}\ndate: 2026-12-01\nreviewed: ${reviewed}\nstatus: ${status}\n\n# Q\n`;
  const files = {
    'studies/LH001/LH001.md': head('0.3', '0.3 (R-0001)', 'released 2026-12-02 (as a reviewed record, no piece)') + '\n**In short.** A finding; it is not yet released.\n',
    'studies/LH002/LH002.md': 'title: Q\nversion: 0.2\n\n# Q\n',
    'releases.md': '- 2 December 2026. [Q](studies/LH009/LH009.md)\n',
    'programme.md': 'The [record](studies/LH001/LH001.md) is version 0.2, after review.\n\n### Checkpoint, 1 December 2026\n\n[LH001](studies/LH001/LH001.md), at version 0.1, then.\n',
    'investigations/x.md': 'title: X\nstudies:\n- studies/LH001/LH001.md\n\nSee [LH002](../studies/LH002/LH002.md).\n',
    'corrections.md': '- [incident](notes/incidents/2026-11-08-a/)\n',
  };
  const repo = { studies: [{ id: 'LH001' }, { id: 'LH002' }], investigations: [{ path: 'investigations/x.md', studies: [{ study: 'LH001' }] }],
    incidentDirs: ['2026-11-08-a', '2026-11-20-b'], reviewNotes: ['R-0001-a.md', 'R-0002-b.md', 'R-0002-c.md', 'R-0003-d.md'] };
  const problems = checkStanding(repo, (rel) => files[rel]);
  assert.ok(problems.some((p) => p.startsWith('studies/LH002/LH002.md: header lacks date')));
  assert.ok(problems.some((p) => p.startsWith('programme.md:1: names LH001 version 0.2; the record is at 0.3')));
  assert.ok(!problems.some((p) => p.startsWith('programme.md:5')), 'a dated checkpoint is history');
  assert.ok(problems.some((p) => p.startsWith('investigations/x.md: links LH002')));
  assert.ok(problems.some((p) => p === 'corrections.md: does not link notes/incidents/2026-11-20-b'));
  assert.ok(problems.some((p) => p.startsWith('studies/LH001/LH001.md: header says released 2026-12-02, but the In short says')));
  assert.ok(problems.some((p) => p.startsWith('notes/: R-0002 names 2 reviews')));
  assert.equal(problems.length, 6);
});

import { inShortOf } from '../lib/repo.js';
test('in short: an opening may run to a second plain paragraph, but not into provenance', () => {
  const two = 'title: Q\n\n**In short.** First half.\n\nBy 14 December the second half.\n\n## Answer\n\nA.';
  assert.equal(inShortOf(two).inShort, 'First half. By 14 December the second half.');
  const prov = '**In short.** Only this.\n\nVersion 0.1, 8 November 2026. Read by an agent.\n';
  assert.equal(inShortOf(prov).inShort, 'Only this.');
});
