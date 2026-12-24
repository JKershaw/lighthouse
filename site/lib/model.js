// The reader's content model (notes/reader-experience-plan-2026-11-13.md):
// every released piece and essay carries a topic label, a one-line summary,
// a status, a home (its investigation, else a section front) and what to read
// next. Templates only display these; site/test/model.test.js checks every
// released piece has them, so a later run fills a field rather than inventing
// layout. Labels and summaries are editorial signposts kept in site/sections.md
// ("labels:" and "summaries:", each "path | text"), never a piece's own prose.

// The three statuses a reader meets, one badge each, the same everywhere.
export const STATUS = {
  reviewed: { label: 'Reviewed', title: 'Its current version has completed its reviews, which AI agents carry out' },
  provisional: { label: 'Provisional', title: 'Its current version has not completed its reviews, and may change' },
  live: { label: 'Live', title: 'Unreviewed, read today or recently, and dated' },
};

// The one publication predicate: a piece or essay is released only when its
// header says `status: released` (repo.js pieceInfo); a missing status is not.
export const isReleased = (p) => Boolean(p && p.released);

// Reviewed needs evidence as well as release: a review note that links or
// names the piece (repo.js reviewEvidence). A released piece without one shows
// no review badge rather than an inferred one; a draft, record or checkpoint is
// provisional.
export function statusOf(p) {
  if (!p) return 'provisional';
  // A study's record is Reviewed when the version it now presents is the one
  // its `reviewed:` line names (repo.js recordStanding); any later version,
  // or none named, is Provisional until its own reviews clear.
  if (p.record) return p.record.reviewed && p.record.reviewed === (String(p.version || '').match(/\d+\.\d+/) || [])[0] ? 'reviewed' : 'provisional';
  if ((p.section === 'articles' || p.essay) && isReleased(p) && (p.reviewEvidence || []).length) return 'reviewed';
  if ((p.section === 'articles' || p.essay) && isReleased(p)) return 'released';
  return 'provisional';
}

const homeFronts = { articles: { title: 'Findings', url: '/articles/' }, essays: { title: 'Essays', url: '/essays/' } };

// Apply the model to the released pieces and essays. `labels` and `summaries`
// are Maps from path to text; `essays` is newest first.
export function applyModel({ pieces = [], essays = [], investigations = [], labels = new Map(), summaries = new Map(), twinOf = new Map(), warnings = null }) {
  const all = [...pieces, ...essays].filter(isReleased);
  for (const p of all) {
    const full = p.short ? twinOf.get(p.path) : p;
    const key = full ? full.path : p.path;
    const ctx = { ...(p.context || {}) };
    // An essay has no piece context; an investigation that lists it is its home,
    // and the next item in that investigation's order follows it.
    if (!ctx.investigation) {
      const inv = investigations.find((i) => (i.pieces || []).some((x) => x.path === key));
      if (inv) {
        const order = inv.pieces.filter((x) => !x.draft);
        const at = order.findIndex((x) => x.path === key);
        ctx.investigation = { title: inv.title, url: inv.url };
        if (at >= 0 && order[at + 1]) ctx.next = order[at + 1];
      }
    }
    const home = ctx.investigation || ctx.section || (p.essay ? homeFronts.essays : homeFronts.articles);
    let next = ctx.next || null;
    if (!next && p.essay && !ctx.investigation) {
      const list = essays.filter(isReleased);
      const at = list.findIndex((e) => e.path === p.path);
      const older = at >= 0 ? list[at + 1] : null;
      if (older) next = { title: older.title, url: older.url };
    }
    if (warnings && !p.short && !labels.get(key) && !labels.get(p.path)) warnings.push(`${key}: no topic label in site/sections.md (labels:); showing "${home.title}"`);
    p.reader = {
      // Without a label in site/sections.md, the piece's home names it, and the
      // build warns, so a new piece never shows a blank label or blocks a deploy.
      label: labels.get(key) || labels.get(p.path) || home.title.replace(/\?$/, ''),
      summary: summaries.get(key) || summaries.get(p.path) || p.summary || '',
      status: statusOf(p),
      home: { title: home.title, url: home.url, investigation: Boolean(ctx.investigation) },
      // When nothing follows in order, the next step is the piece's home.
      next: next ? { title: next.title, url: next.url, kind: 'piece' } : { title: home.title, url: home.url, kind: 'home' },
    };
  }
  return all;
}
