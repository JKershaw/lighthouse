// The mechanical checks of site/this-week.md and site/learned.md.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { checkThisWeek, checkLearned, checkRecords } from '../lib/content-check.js';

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
    'site/learned.md item 1: articles/a.md has a notice of 2026-11-20, after this file\'s date 2026-11-18; check the item still holds',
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
