import asyncio,shutil,json,sys
from playwright.async_api import async_playwright
SRC,URL,OUT=sys.argv[1:4]
async def main():
  async with async_playwright() as p:
    D='/tmp/profX';shutil.rmtree(D,ignore_errors=True);shutil.copytree(SRC,D,ignore=shutil.ignore_patterns('Cache','Code Cache','Singleton*','LOCK'))
    c=await p.chromium.launch_persistent_context(D,service_workers='block');q=c.pages[0] if c.pages else await c.new_page();await q.goto(URL);await q.wait_for_timeout(1500)
    o=await q.evaluate("(async()=>{const o={ids:S.matches.map(m=>m.id),r:{}};const db=await trDb();const ks=await new Promise(r=>{const q=db.transaction('s').objectStore('s').getAllKeys();q.onsuccess=()=>r(q.result)});for(const k of ks){const g=/\\/r\\/(.+)$/.exec(k);if(!g)continue;const F=await trGet(k);o.r[g[1]]=F.map(f=>({t:f.t,b:f.b,D:bkOut('',f.D),I:f.I&&bkOut('',f.I)}))}return o})()")
    json.dump(o,open(OUT,'w'));print(o['ids'],len(o['r']),sum(len(v) for v in o['r'].values()));await c.close()
asyncio.run(main())
