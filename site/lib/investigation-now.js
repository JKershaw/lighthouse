import { isReleased, statusOf } from './model.js';
// Where an investigation stands, for its card on the front page and the top
// of its own page (notes/reader-experience-plan-2026-11-13.md): its current
// answer and that answer's status, what is running, the latest activity and
// the next read due. Built from the repository and the schedule; nothing here
// is written by hand, so a card is never staler than the table.
const long = new Intl.DateTimeFormat('en-GB', { day: 'numeric', month: 'long', timeZone: 'UTC' });
const dayLabel = (iso) => (iso ? long.format(new Date(`${iso.slice(0, 10)}T00:00:00Z`)) : '');
const FINISHED = ['done', 'missed', 'cancelled'];
const WAITING = ['dependency_wait', 'blocked', 'keeper', 'recovery'];

// The one unit of a read, wherever the site says when something was read:
// completed observation work in the schedule (kind observe, done, dated). A
// checkpoint file can be analysis or maintenance, and an untyped historical
// row remains unknown. Newest first; `ids` limits it to some studies.
export function readsOf(rows, repo, ids = null) {
  return (rows || []).filter((r) => (!ids || ids.has(r.study)) && r.kind === 'observe' && r.state === 'done' && /^\d{4}-\d{2}-\d{2}/.test(r.updated || ''))
    .map((r) => {
      const study = (repo.studies || []).find((s) => s.id === r.study);
      const checkpoint = study?.checkpoints?.find((c) => (r.ref || '').includes(c.path || c.key));
      return {
        iso: r.updated.slice(0, 10), id: r.id, study: r.study,
        title: repo.studyLabels?.[r.study] || study?.lead?.title || r.task,
        url: r.href || checkpoint?.url || study?.url || '',
      };
    }).sort((a, b) => b.iso.localeCompare(a.iso) || b.id.localeCompare(a.id));
}

// Studies read in the last `days` days before the build's day, each once, at its newest read.
export function onWatch(repo, schedule, days = 7) {
  const today = (schedule && schedule.today) || new Date().toISOString().slice(0, 10);
  const since = new Date(Date.parse(`${today}T00:00:00Z`) - days * 86400000).toISOString().slice(0, 10);
  const seen = new Set();
  return readsOf(schedule && schedule.rows, repo).filter((r) => r.iso >= since && r.study && !seen.has(r.study) && seen.add(r.study))
    .map((r) => ({ ...r, day: short.format(new Date(`${r.iso}T00:00:00Z`)) }));
}
const short = new Intl.DateTimeFormat('en-GB', { day: 'numeric', month: 'short', timeZone: 'UTC' });

export function investigationNow(inv, repo, schedule) {
  if (!inv) return null;
  const ids = new Set((inv.studies || []).map((s) => s.study).filter(Boolean));
  const studies = (repo.studies || []).filter((s) => ids.has(s.id));
  const rows = (schedule && schedule.rows) || [];
  const today = (schedule && schedule.today) || new Date().toISOString().slice(0, 10);
  const open = rows.filter((r) => ids.has(r.study) && r.readiness !== 'invalid' && !FINISHED.includes(r.state));
  const runningIds = new Set(open.filter((r) => r.state === 'running').map((r) => r.study));
  const pieces = (inv.pieces || []).filter((p) => !p.draft && !p.short).map((p) => repo.byPath[p.path]).filter(Boolean);
  const newestPiece = [...pieces].sort((a, b) => (b.pubTime || 0) - (a.pubTime || 0))[0] || null;

  // Where it stands: the current account if there is a released one, with its
  // own status (Reviewed only on a review note's evidence, lib/model.js);
  // otherwise no reviewed finding yet, shown without a badge, since no version is under review. The newest released piece
  // or essay is shown beside it as reading, never as the investigation's answer.
  const named = inv.current ? repo.byPath[inv.current.path] : null;
  // A record released as the answer counts too, when its current version is reviewed.
  const current = isReleased(named) || (named && named.record && named.record.released && statusOf(named) === 'reviewed') ? named : null;
  const answer = current
    ? { title: current.title, url: current.url, status: statusOf(current), kind: 'Current account' }
    : { title: newestPiece ? 'No reviewed current account yet' : 'No reviewed finding yet; working records only', url: '', status: '', kind: '' };
  const reading = !current && newestPiece ? { title: newestPiece.title, url: newestPiece.url, kind: newestPiece.essay ? 'Latest essay' : 'Latest piece' } : null;

  const reads = readsOf(rows, repo, ids);
  const latestRead = reads[0] || null;
  const next = open.filter((r) => r.kind === 'observe')
    // A read that can go ahead comes before one held by a block or a wait.
    .sort((a, b) => Number(WAITING.includes(a.state)) - Number(WAITING.includes(b.state)) || (a.earliest || '').localeCompare(b.earliest || '') || a.id.localeCompare(b.id))[0] || null;
  const nextWaits = next && WAITING.includes(next.state);
  // Absolute, so the label stays true however long after the build it is read:
  // a read to come gives its not-before date, one already due says since when.
  const nextDay = !next ? '' : !next.earliest ? 'due' : next.earliest > today ? dayLabel(next.earliest) : `due ${dayLabel(next.earliest)}`;
  const waiting = open.filter((r) => WAITING.includes(r.state)).map((r) => ({
    id: r.id, study: r.study, task: r.task, href: r.href,
    reasons: r.reasons || [], unmet_dependencies: r.unmet_dependencies || [],
  }));

  return {
    answer,
    reading,
    running: runningIds.size,
    // Studies with any unfinished row: what a reader means by "running".
    // `running` counts only rows claimed by a run at build time, so it is
    // almost always 0 between runs (front-page cards said "No study running").
    underway: new Set(open.map((r) => r.study)).size,
    studies: studies.length,
    pieces: pieces.length,
    latestRead: latestRead ? { ...latestRead, day: dayLabel(latestRead.iso) } : null,
    next: next ? { id: next.id, day: nextWaits ? (next.earliest && next.earliest > today ? `${nextDay} (waiting)` : 'waiting') : nextDay, study: repo.studyLabels?.[next.study] || '', reasons: next.reasons || [], waiting: nextWaits, reason: nextWaits ? (next.reasons || []).join('; ') : '' } : null,
    waiting,
    // Each study with whether it is running and its latest read, newest first.
    studyList: studies.map((s) => {
      const read = reads.find((r) => r.study === s.id);
      return {
        title: repo.studyLabels?.[s.id] || s.lead.title, url: s.url, id: s.id,
        running: runningIds.has(s.id),
        // Under way: any unfinished row in the schedule (a read to come, a
        // claim, a wait or a block). Shown open on the page; the rest are
        // listed collapsed as earlier studies, so the open list stays short.
        active: open.some((r) => r.study === s.id),
        waiting: waiting.filter((r) => r.study === s.id),
        // Some unfinished row is not waiting on anything: a read or step to come.
        scheduled: open.some((r) => r.study === s.id && !WAITING.includes(r.state)),
        latest: read ? { day: dayLabel(read.iso), url: read.url, recent: Boolean(s.checkpoints?.find((c) => c.key.slice(0, 10) === read.iso)?.recent) } : null,
        key: read?.iso || '',
      };
    }).sort((a, b) => Number(b.running) - Number(a.running) || Number(b.active) - Number(a.active) || b.key.localeCompare(a.key) || b.id.localeCompare(a.id, 'en', { numeric: true })),
  };
}
