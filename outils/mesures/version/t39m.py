import asyncio
src=open('/home/claude/na/t31.py').read().replace('/home/claude/v31','/home/claude/v39').replace('/tmp/site31','/tmp/site39m');exec(src[:src.index('async def main')])
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
    for nm,w,hh in (('ipad',1180,820),('petit',320,568),('debout',820,1180)):
        c=await b.new_context(viewport={'width':w,'height':hh},has_touch=True,service_workers='block');await c.add_init_script(seed);q=await c.new_page();q.on('pageerror',lambda e:print('ERR',e));q.on('dialog',lambda d:asyncio.ensure_future(d.accept()));await q.goto(U);J=q.evaluate
        await q.click('[data-m="1766480000000"]');await q.click('#t4');await q.set_input_files('#vfile','/home/claude/jaf.webm');await q.wait_for_function('vid.duration>0');await q.wait_for_function('isTmp(VK())')
        await J("(()=>{const m=M();VS.segs.forEach((s,i)=>{const w=i%2?'th':'us';m.actions.push({set:1,us:cs.us,th:cs.th,line:'Avant',g:'Attaque',r:'Point',ch:false,sv:false,t:s.s+3,playerId:m.player},{set:1,us:cs.us,th:cs.th,line:'Avant',g:'Défense',r:'Faute',ch:false,sv:false,t:s.s+5,playerId:m.player});cs[w]++;m.rv={i:4,at:1e9,H:[],W:m.rv&&m.rv.W||[]};wPut(s,w)});svSc();vinfo();renderVideoSummary()})()")
        await q.click('#steps [data-st="3"]');await q.screenshot(path=f'/home/claude/ui/m_{nm}1.png');await q.click('[data-xi="1"]');await q.wait_for_function("RV&&RV.st==='play'&&!vid.seeking");await q.wait_for_timeout(500);await q.screenshot(path=f'/home/claude/ui/m_{nm}2.png');print(nm,'débord',await J("[document.documentElement.scrollWidth-innerWidth,$('rv').scrollWidth-$('rv').clientWidth,$('xl').scrollWidth-$('xl').clientWidth,$('rv').scrollHeight-$('rv').clientHeight,$('rvR').scrollHeight-$('rvR').clientHeight]"),'petits',await J("[...document.querySelectorAll('#rv button,#xl button')].filter(b=>b.offsetParent&&b.offsetHeight<44).map(b=>b.textContent)"))
        if nm=='petit':
            await q.click('#rvx');await J("tmpSet(VK(),{...tmpG()[VK()],done:Date.now()-1.8e8,t:Date.now()-1.8e8})");await q.close();q=await c.new_page();await q.goto(U);await q.wait_for_timeout(900);print('copie après 50 h',await q.evaluate("getVideo(VK()).then(b=>!!b)"),await q.evaluate("[!$('xl').classList.contains('hide'),!$('xlv').classList.contains('hide')]"))
        await c.close()
    await b.close()
asyncio.run(main())
