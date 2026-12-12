import fs from 'node:fs';
import path from 'node:path';

// Each question's card comes from its investigation's own header (title,
// question, attention) and opening; active investigations first, then by title.
const STATES = { active: 'An ongoing investigation', resting: 'Resting: findings to explore' };
export function loadKnowledgeMap(root) {
 const generated=path.join(root,'site/.generated/knowledge-map.json');
 const p=fs.existsSync(generated)?generated:path.join(root,'notes/knowledge-lineage/overview.json');
 if(!fs.existsSync(p))return null;
 const data=JSON.parse(fs.readFileSync(p,'utf8'));
 for(const n of data.nodes)n.mapUrl=n.kind==='investigation'?n.url:'/map/knowledge-lineage/records/'+(n.kind==='study'?n.path.split('/')[1]:n.kind+'-'+path.basename(n.path,'.md'))+'/';
 data.asOf=new Date(data.generated_for+'T00:00:00Z').toLocaleDateString('en-GB',{day:'numeric',month:'long',year:'numeric',timeZone:'UTC'});
 const nodes=new Map(data.nodes.map(n=>[n.id,n]));
 for(const n of data.nodes){
 n.outgoing=[...new Set(data.edges.filter(e=>e.subject===n.id).map(e=>e.object))].map(id=>nodes.get(id));
 n.incoming=[...new Set(data.edges.filter(e=>e.object===n.id).map(e=>e.subject))].map(id=>nodes.get(id));
 }
 const rank=g=>g.attention==='active'?0:1;
 const groups=[...data.groups].sort((a,b)=>rank(a)-rank(b)||a.title.localeCompare(b.title)).map(g=>({
  ...g,state:STATES[g.attention]||'Research to explore',summary:(nodes.get(g.path)?.summary||'').match(/^[\s\S]*?[.?!](?=\s+[A-Z]|$)/)?.[0]||'',start:g.url,
  studyNodes:g.studies.map(id=>nodes.get(id)),pieceNodes:g.pieces.map(id=>nodes.get(id)),
 }));
 return {...data,recordPages:data.nodes.filter(n=>n.kind!=='investigation'),drawings:{wide:fs.readFileSync(path.join(root,'notes/knowledge-lineage/history-wide.svg'),'utf8'),phone:fs.readFileSync(path.join(root,'notes/knowledge-lineage/history-mobile.svg'),'utf8')},groups,unassignedNodes:data.unassigned.map(id=>nodes.get(id))};
}
