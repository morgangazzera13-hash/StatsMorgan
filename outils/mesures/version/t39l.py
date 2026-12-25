import asyncio,re
src=open('/home/claude/na/t31.py').read().replace('/home/claude/v31','/home/claude/v39').replace('/tmp/site31','/tmp/site39l');exec(src[:src.index('async def main')])
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);er=[]
    c=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,has_touch=True,service_workers='block');await c.add_init_script(seed)
    async def opn():
        q=await c.new_page();q.on('pageerror',lambda e:er.append(str(e)[:300]));q.on('dialog',lambda d:(print('    question :',d.message[:100]),asyncio.ensure_future(d.accept())));await q.goto(U);return q
    q=await opn();J=q.evaluate
    await q.click('[data-m="1766480000000"]');await q.click('#t4');await q.set_input_files('#vfile','/home/claude/jaf.webm');await q.wait_for_function('vid.duration>0');await q.wait_for_function('isTmp(VK())')
    # revue normale des 4 échanges : nous, eux, à rejouer, nous
    await q.click('#valt');await q.wait_for_function("RV&&RV.st==='play'")
    for i,(g,r,w) in enumerate([('Attaque','Point','us'),(None,None,'th'),('Block','Faute','x'),(None,None,'us')]):
        await q.wait_for_function(f"RV.i==={i}&&RV.st==='play'&&!vid.seeking")
        if g:
            await q.wait_for_timeout(500);await q.click(f'#rvg [data-rg={g}]');await q.click(f'#rvr [data-r="{r}"]');await q.wait_for_timeout(200)
        await q.click('#rvskip');await q.click('#rvno' if w=='x' else f'[data-rw={w}]')
    await q.wait_for_function("RV.st==='fin'");S="JSON.stringify([M().actions.map(a=>[a.g,a.r,a.set,a.us,a.th,Math.round(a.t)]),M().sc,(M().rv.W||[]).map(x=>[Math.round(x.t),x.w,x.us,x.th]),VS.segs.length,rvIdx()])"
    W=await J("JSON.stringify(M().rv.W)");print('1 revue finie',await J(S));print('  fin :',await q.inner_text('#rvR'))
    # comme une revue faite avec la v30 : pas de gagnants enregistrés
    await J("delete M().rv.W;save()");await q.click('#rvx');print('2 menu',[(await x.inner_text()).replace('\n',' ') for x in await q.query_selector_all('#steps li')],'ouvrables',await J("[...document.querySelectorAll('#steps [data-st]')].map(b=>+b.dataset.st)"),'|',await q.inner_text('#vgo'),'|',await q.inner_text('#valt'));await q.screenshot(path='/home/claude/ui/v33a.png')
    await q.click('#steps [data-st="1"]');print('  gagnants retrouvés',W==await J("JSON.stringify(M().rv.W)"));print('3 liste',(await q.inner_text('#xll')).replace('\n',' '));await q.screenshot(path='/home/claude/ui/v33b.png')
    await q.click('[data-xf=a]');print('  avec action',await J("$('xll').children.length"));await q.click('[data-xf=t]')
    # revoir l'échange 1, corriger l'action, puis le gagnant
    await q.click('[data-xi="0"]');await q.wait_for_function("RV&&RV.one&&RV.st==='play'&&!vid.seeking");await q.wait_for_timeout(600);print('4 échange 1',await q.inner_text('#rvt'),'|',await q.inner_text('#rvs'),'|',(await q.inner_text('#rvl')).replace('\n',' '));await q.screenshot(path='/home/claude/ui/v33c.png')
    await q.click('#rvl [data-re="0"]');await q.click('#rvr [data-r="Faute"]');await q.wait_for_timeout(300);print('  action corrigée',await J(S))
    await J("vid.currentTime=RV.s.e-.6;rvPlay()");await q.wait_for_function("RV.st==='end'");await q.wait_for_timeout(100);print('  fin',await q.inner_text('#rvq'),'|',await J("[...document.querySelectorAll('#rvr button')].map(b=>b.textContent+b.getAttribute('aria-pressed'))"));await q.screenshot(path='/home/claude/ui/v33d.png');await q.click('[data-rw=th]');await q.wait_for_timeout(100);print('  gagnant changé',await J(S),await q.inner_text('#rvs'))
    # échange suivant, action oubliée ajoutée, annulée, remise
    await q.click('#rvnext');await q.wait_for_function("RV.i===1&&RV.st==='play'&&!vid.seeking");await q.wait_for_timeout(400);await q.click('#rvg [data-rg=Réception]');await q.click('#rvr [data-r=Parfaite]') if await q.locator('#rvr [data-r=Parfaite]').count() else await q.locator('#rvr button').first.click();await q.wait_for_timeout(200);print('5 action ajoutée',await J(S));await q.click('#rvundo');await q.wait_for_timeout(700);print('  annulée',await J("M().actions.length"),await q.inner_text('#rvs'))
    # pas un échange
    await q.click('#rvn2');await q.wait_for_function("RV.st==='play'&&!vid.seeking");print('6 retiré',await J(S));await q.wait_for_timeout(300);await q.click('#rvundo');await q.wait_for_timeout(900);print('  remis',await J(S),await q.inner_text('#rvt'))
    # quitter l'app dans la relecture
    await J("Object.defineProperty(document,'hidden',{value:true,configurable:true});document.dispatchEvent(new Event('visibilitychange'))");await q.close();q=await opn();J=q.evaluate;await q.wait_for_timeout(1500);print('7 rouverte : liste',await J("[!$('xl').classList.contains('hide'),!!RV,!!vid.getAttribute('src'),document.body.dataset.tab]"),await J(S))
    await q.click('[data-xi="3"]');await q.wait_for_function("RV&&RV.one");await q.click('#rvx');await q.click('#xlx');print('  menu',await q.inner_text('#vgo'),await J("[cs.set,cs.us,cs.th,document.body.style.overflow]"))
    # revue en cours : relire ne change pas la position
    await J("(()=>{const m=M();m.rv.i=2;m.rv.at=VS.segs[2].s;save();stepUi()})()");await q.click('#steps [data-st="1"]');await q.click('[data-xi="0"]');await q.wait_for_function("RV&&RV.one&&RV.st==='play'");await q.click('#rvx');print('8 en cours : position',await J('rvIdx()'),await q.inner_text('#xlc'));await q.click('#xlc');await q.wait_for_function("RV&&!RV.one&&RV.st==='play'");print('  revue',await q.inner_text('#rvt'),await J("[$('rv').className,$('rvnav').className]"));await q.click('#rvx')
    await q.click('#steps [data-st="1"]');await q.click('#xlm');await q.wait_for_timeout(300);print('9 modifier la liste',await J("[$('dze').open,!$('vmore').classList.contains('hide'),$('xl').className]"));print('erreurs',er);await b.close()
asyncio.run(main())
