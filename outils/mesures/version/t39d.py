src=open('/home/claude/na/t36s.py').read();exec(src[:src.index("async def main")].replace('/tmp/site36s','/tmp/site39dd'))
V=json.load(open('/home/claude/na/tc36.json'))
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);c=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,has_touch=True,service_workers='block');q=await c.new_page();er=[];q.on('pageerror',lambda e:er.append(str(e)[:300]));q.on('dialog',lambda d:asyncio.ensure_future(d.accept()));J=q.evaluate
    await q.goto(U);await q.click('#t3');await q.set_input_files('#backupin','/mnt/user-data/uploads/35d95daf-stats-morgan-sauvegarde-2026-12-24.json');await q.wait_for_function("S.matches.some(m=>m.id===1798046361957)");await q.wait_for_timeout(600)
    # comme un premier passage : ses 28 notes et son score d'avant
    await J("matchGo(1798046361957);tab(4)");await J("(v=>{const m=M();m.actions=m.actions.slice(0,28);delete m.va;m.rv.W=m.rv.W.filter(x=>x.t<1015);m.sc={1:[18,23]};save();TC={k:VK(),v}})",V);await q.set_input_files('#vfile','/home/claude/na/full720.webm');await q.wait_for_function('vid.duration>0');await q.wait_for_timeout(1200)
    print('menu',await q.inner_text('#vgo'),'|',await J("vaTodo().map(p=>p.t+p.g.slice(0,3)).join(' ')"));await q.click('#vgo');n=await J('vaTodo().length');sc=[]
    for i in range(n):
        await q.wait_for_function(f"RV&&RV.val&&RV.q==={i}&&RV.st==='prop'&&!vid.seeking",timeout=20000);sc.append(await q.inner_text('#rvs'))
        if i==1:await q.screenshot(path='/home/claude/ui/v39d.png')
        if i==2:
            await q.click('#rvno');await q.wait_for_function("RV.q===3");await q.click('#rvundo');await q.wait_for_function("RV.q===2&&RV.st==='prop'&&!vid.seeking")
        if i%5==0:await q.click('#rvno')
        else:await q.locator('#rvr button').first.click()
    await q.wait_for_function("RV.st==='fin'");print('fin',n,await q.inner_text('#rvq'),sc[:12]);await q.click('#rvx');A="JSON.stringify([M().actions.length,M().va.D.length,M().sc,vaTodo().length])";print(await J(A),await q.inner_text('#vgo'));
    await J("wRedo()");print('recalcul sans changement',await J(A))
    # un gagnant corrigé à la main n'est jamais écrasé
    print(await J("(()=>{const w=M().rv.W.find(x=>x.a&&x.set===2),i=VS.segs.findIndex(s=>w.t>s.s&&w.t<s.e);delete w.a;const old=w.w;w.w=old==='us'?'th':'us';const z=M().sc[2];wAdj(2,VS.segs[i].e,old==='us'?-1:1,old==='us'?1:-1);w.us+=old==='us'?-1:1;w.th+=old==='us'?1:-1;const a=JSON.stringify(M().sc);wRedo();return[i+1,old,a,JSON.stringify(M().sc),wOf(VS.segs[i]).w,!!wOf(VS.segs[i]).a]})()"))
    # score retouché dans Saisie : plus rien ne bouge
    print(await J("(()=>{M().sc[2]=[9,9];const r=wRedo();return[r,JSON.stringify(M().sc)]})()"),'erreurs',er);await b.close()
asyncio.run(main())
