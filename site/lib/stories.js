import { headerField } from './header.js';
import { combinedThread } from './updates.js';
export function buildStories(pages,byPath,bodies) {
  return pages.filter(p=>p.story && !p.draft).map(page=>{
    const field=name=>headerField(page.header,name)?.value || '';
    const account=byPath[field('account')],log=byPath[field('log')];
    if(!account || !account.released || account.section!=='articles' || account.short || !log || headerField(log.header, 'status')?.value.toLowerCase() === 'draft') throw new Error(`${page.path}: a developing story needs a released full account and an existing log`);
    const entries=combinedThread(bodies.get(account.path),bodies.get(log.path)).map(entry=>({...entry,
      sourcePath:entry.reviewed?account.path:log.path,sourceUrl:entry.reviewed?account.url:log.url,
      url:page.url+'#'+entry.id,title:`${entry.reviewed ? entry.label : 'Unreviewed watch log'}: ${entry.iso}`,
    }));
    // `ended: YYYY-MM-DD`: the day the watch's scheduled reads stopped; the story stays, as history.
    const endedIso=(field('ended').trim().match(/^(\d{4}-\d{2}-\d{2})\b/)||[])[1]||'';
    const ended=endedIso?{iso:endedIso,label:new Intl.DateTimeFormat('en-GB',{day:'numeric',month:'long',year:'numeric',timeZone:'UTC'}).format(new Date(`${endedIso}T00:00:00Z`))}:null;
    // `outcome:` says, in a sentence, how the story's open questions were settled when it ended.
    const story={path:page.path,url:page.url,title:page.title,account,log,entries,ended,outcome:field('outcome'),investigationId:field('investigation')};
    page.storyData=story;return story;
  }).filter(Boolean);
}
