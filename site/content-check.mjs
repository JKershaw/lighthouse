// Reports format problems in site/this-week.md and site/learned.md, and
// notices or investigation headers the site would misread, and the drift checks
// of record standing, release notes, named versions, short-form notices,
// investigation membership and incident notes (lib/content-check.js). Exits 0 whatever it finds, so it never blocks a
// build or deploy; pass --strict to exit 1 when it finds something.
// Run from anywhere: node site/content-check.mjs [--strict]
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { scanRepo } from './lib/repo.js';
import { buildNow } from './lib/clock.js';
import { checkLearned, checkRecords, checkThisWeek } from './lib/content-check.js';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const read = (rel) => (fs.existsSync(path.join(root, rel)) ? fs.readFileSync(path.join(root, rel), 'utf8') : '');
const repo = scanRepo(root);
const incidents = path.join(root, 'notes/incidents');
repo.reviewNotes = fs.readdirSync(path.join(root, 'notes')).filter((f) => /^R-\d{4}-.*\.md$/.test(f));
repo.incidentDirs = fs.existsSync(incidents) ? fs.readdirSync(incidents).filter((d) => fs.statSync(path.join(incidents, d)).isDirectory()) : [];
const problems = [
  ...checkThisWeek(read('site/this-week.md'), buildNow()),
  ...checkLearned(read('site/learned.md'), repo),
  ...checkRecords(repo, read),
];
for (const p of problems) console.log(p);
console.log(problems.length ? `${problems.length} to look at (reported, not enforced)` : 'site/this-week.md, site/learned.md and the records\' notices and headers: nothing to report');
process.exit(problems.length && process.argv.includes('--strict') ? 1 : 0);
