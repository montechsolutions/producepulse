// Produce Pulse — data access layer.
// Components access data ONLY through this module. Never import a JSON file inside a component.
const cache = {};
async function load(entity){ if(!cache[entity]) cache[entity]=await fetch(`../data/${entity}.json`).then(r=>r.json()); return cache[entity]; }
export const dataLayer = {
  async get(entity,{where={},sort=null,limit=null}={}){ let rows=await load(entity);
    for(const [k,v] of Object.entries(where)) rows=rows.filter(r=>r[k]===v);
    if(sort) rows=[...rows].sort((a,b)=>(a[sort.key]>b[sort.key]?1:-1)*(sort.dir==='desc'?-1:1));
    if(limit) rows=rows.slice(0,limit); return rows; },
  async getOne(entity,id){ return (await load(entity)).find(r=>r.id===id)||null; },
  async related(entity,key,id){ return (await load(entity)).filter(r=>r[key]===id); },
};
