src=open('/home/claude/na/t36s.py').read();exec(src[:src.index("async def main")].replace('/home/claude/v36','/home/claude/v39').replace('/tmp/site36s','/tmp/site39s'))
BK='/mnt/user-data/uploads/22aefc48-stats-morgan-sauvegarde-2026-12-25.json'
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();c=await b.new_context(viewport={'width':390,'height':844},service_workers='block');q=await c.new_page();q.on('pageerror',lambda e:print('ERR',str(e)[:300]));q.on('dialog',lambda d:asyncio.ensure_future(d.accept()));J=q.evaluate
    await q.goto(U);await q.click('#t3');await q.set_input_files('#backupin',BK);await q.wait_for_function("S.matches.some(m=>m.id===1798196710403)");await q.wait_for_timeout(600);await J("matchGo(1798046361957);tab(4)");await q.wait_for_timeout(1800)
    S1="M().rv.W.slice().sort((a,b)=>a.t-b.t).slice(40).map(x=>Math.round(x.t)+x.w+x.set+':'+x.us+'-'+x.th+(x.a?x.a===2?'?':'a':'')).join(' ')"
    print(await J(S1),await J("JSON.stringify(M().sc)"));print('refait',await J('wRedo()'))
    # corriger un gagnant depuis la liste
    await J("(()=>{const i=VS.segs.findIndex(s=>s.s>1115);RV=null;window.X1=i})()");n=await J("M().actions.length")
    await J("matchGo(1798196710403);tab(4)");await q.wait_for_timeout(1500);print('ccv',await J("[TR.taps.length,!!TR.res,!!TC,M().tb,$('vgo').textContent,M().actions.length]"));await q.reload();await q.wait_for_timeout(1500);print('rechargé',await J("[M().name,TR.taps.length,M().tb]"));await b.close()
asyncio.run(main())
