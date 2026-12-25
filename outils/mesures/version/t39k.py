import asyncio,http.server,threading,functools,json,shutil
from playwright.async_api import async_playwright
R='/tmp/site39k';shutil.rmtree(R,ignore_errors=True);shutil.copytree('/home/claude/v39',R)
h=open(R+'/index.html',encoding='utf-8').read();assert h.count('BIG=300*1024*1024')==1;open(R+'/index.html','w',encoding='utf-8').write(h.replace('BIG=300*1024*1024','BIG=1000'))  # toute vidéo devient « lourde »
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
H.extensions_map={**H.extensions_map,'.js':'text/javascript','.wasm':'application/wasm'}
s=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=R));threading.Thread(target=s.serve_forever,daemon=True).start();U=f'http://127.0.0.1:{s.server_address[1]}/index.html'
C='debut_video_s,duree_s,frappes,confiance_pct,a_verifier\n4,10.8,5,80,non\n23.3,13.9,5,80,non\n40.5,20,5,80,non\n62,20,5,80,non'
seed='localStorage.getItem("vb10")||localStorage.setItem("vb10",%s)'%json.dumps(json.dumps(dict(matches=[dict(id=1766480000000,name='Entraînement test',actions=[],players=[],cuts=C),dict(id=1766200000000,name='CCV – JA',actions=[],players=[],cuts=C)],cur=1766480000000)))
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);c=await b.new_context(viewport={'width':390,'height':790},has_touch=True,service_workers='block');await c.add_init_script(seed);er=[]
    async def opn():
        q=await c.new_page();q.on('pageerror',lambda e:er.append(str(e)[:200]));q.on('dialog',lambda d:(print('    question :',d.message[:80]),asyncio.ensure_future(d.accept())));await q.goto(U);return q
    async def kill(q):   # l'iPhone met l'app en arrière-plan puis la ferme
        await q.evaluate("Object.defineProperty(document,'hidden',{value:true,configurable:true});document.dispatchEvent(new Event('visibilitychange'))");await q.close()
    st=lambda q:q.evaluate("({onglet:document.body.dataset.tab,video:!!vid.getAttribute('src'),revue:RV&&[RV.i,RV.st,+vid.currentTime.toFixed(1),vid.paused],pas:[...document.querySelectorAll('#steps li')].map(l=>l.innerText.replace(/\\n/g,' ')),bouton:$('vgo').textContent,info:$('vinfo').textContent,copie:$('vcopy').textContent.slice(0,40),tmp:Object.keys(tmpG())})")
    q=await opn();await q.click('[data-m="1766480000000"]');await q.click('#t4');await q.set_input_files('#vfile','/home/claude/jaf.webm');await q.wait_for_function('vid.duration>0');await q.wait_for_function('isTmp(VK())');print('1 choisie',await st(q))
    await q.click('#valt');await q.wait_for_function("RV&&RV.st==='play'");await q.click('#rvskip');await q.click('[data-rw=us]');await q.wait_for_function("RV.i===1&&RV.st==='play'&&vid.currentTime>28");await q.click('#rvg [data-rg=Réception]');await q.click('#rvr [data-r=Point]');await q.wait_for_timeout(600);x=await st(q);print('2 avant de quitter',x['revue'],await q.evaluate("[M().actions.length,cs.us]"));await kill(q)
    q=await opn();await q.wait_for_function("RV&&RV.st==='play'",timeout=8000);await q.wait_for_timeout(300);x=await st(q);print('3 app rouverte',x['onglet'],x['revue'],await q.inner_text('#rvt'),await q.inner_text('#rvs'),'annuler possible',not await q.evaluate("$('rvundo').disabled"))
    await q.click('#rvc',position={'x':60,'y':60});await q.wait_for_timeout(700);print('  image touchée : pause',await q.evaluate("[vid.paused,!$('rvbig').classList.contains('hide')]"));await q.screenshot(path='/home/claude/ui/n_pause.png');await q.click('#rvbig');await q.wait_for_timeout(500);print('  lecture',await q.evaluate("[vid.paused,$('rvbig').classList.contains('hide')]"))
    await q.click('#rvskip');await q.wait_for_timeout(200);await kill(q);q=await opn();await q.wait_for_function("RV&&RV.st==='end'",timeout=8000);print('4 quittée sur « Qui marque »',(await st(q))['revue'],await q.inner_text('#rvq'))
    # copie perdue ou impossible
    await q.evaluate("removeVideo(VK()).then(()=>tmpSet(VK()))");await kill(q);q=await opn();await q.wait_for_timeout(800);print('5 sans copie',await st(q));await q.screenshot(path='/home/claude/ui/n_sans.png');await q.set_input_files('#vfile','/home/claude/jaf.webm');await q.wait_for_function("RV&&RV.st==='end'",timeout=8000);print('  rechoisie, revue rouverte seule',(await st(q))['revue'])
    # fin de revue : copie effacée à l'ouverture suivante
    await q.click('[data-rw=th]')
    for k in range(2):await q.wait_for_function(f"RV.i==={2+k}&&RV.st==='play'");await q.click('#rvskip');await q.click('[data-rw=us]')
    await q.wait_for_function("RV.st==='fin'");await q.wait_for_function('isTmp(VK())');await q.click('#rvx');print('6 finie',await q.evaluate("tmpG()[VK()].done"),(await st(q))['bouton'],'vidéo encore lisible',await q.evaluate("!!vid.getAttribute('src')"));await kill(q);q=await opn();await q.wait_for_timeout(800);print('  réouverture : copie effacée',await q.evaluate("getVideo(VK()).then(b=>[!!b,Object.keys(tmpG()).length])"),'onglet',await q.evaluate('document.body.dataset.tab'),'revue',await q.evaluate('!!RV'))
    # une seule copie temporaire à la fois
    await q.set_input_files('#vfile','/home/claude/jaf.webm');await q.wait_for_function('isTmp(VK())');await q.select_option('#msel','1766200000000');await q.wait_for_timeout(300);await q.set_input_files('#vfile','/home/claude/jaf.webm');await q.wait_for_function('isTmp(VK())');print('7 copies',await q.evaluate("Promise.all(['1766480000000','1766200000000'].map(k=>getVideo(k).then(b=>!!b)))"),await q.evaluate('Object.keys(tmpG())'))
    # copie coupée deux fois : on n'insiste pas
    for i in range(2):
        await q.evaluate("lsS('vb10-cp',{k:VK(),s:5000})");await kill(q);q=await opn();await q.wait_for_timeout(400)
    await q.click('#t4') if await q.evaluate("document.body.dataset.tab!=='4'") else None
    await q.set_input_files('#vfile','/home/claude/jaf.webm');await q.wait_for_function('vid.duration>0');await q.wait_for_timeout(700);print('8 après deux copies coupées : nouvelle copie ?',await q.evaluate('isTmp(VK())'),(await st(q))['copie'])
    await q.evaluate("lsS('vb10-cpko',null)")
    for i in range(3):
        await q.evaluate("lsS('vb10-cp',{k:VK(),s:5000,h:1})");await kill(q);q=await opn();await q.wait_for_timeout(300)
    print('8b coupée en changeant d’app, trois fois : comptée ?',await q.evaluate("lsG('vb10-cpko',null)"));await q.set_input_files('#vfile','/home/claude/jaf.webm');await q.wait_for_function('isTmp(VK())');print('  nouvelle copie faite')
    # saisie en direct : set gardé
    await q.click('#t1');await q.click('#sets [data-set="3"]');await q.click('#line [data-l=Arrière]') if await q.locator('#line [data-l=Arrière]').count() else await q.click('#lb');await kill(q);q=await opn();await q.wait_for_timeout(400);print('9 saisie retrouvée',await q.evaluate("[document.body.dataset.tab,cs.set,cs.line]"));print('erreurs',er);await b.close()
asyncio.run(main())
