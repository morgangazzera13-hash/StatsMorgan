# CCV set 1 : sauvegarde du 25/12, image figée comme sur l'iPhone, puis tout le parcours
import asyncio,http.server,threading,functools,shutil,json,time,sys
from playwright.async_api import async_playwright
R='/tmp/site39a';shutil.rmtree(R,ignore_errors=True);shutil.copytree('/home/claude/v39',R)
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
H.extensions_map={**H.extensions_map,'.js':'text/javascript','.wasm':'application/wasm'}
s=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=R));threading.Thread(target=s.serve_forever,daemon=True).start();U=f'http://127.0.0.1:{s.server_address[1]}/index.html'
BK='/mnt/user-data/uploads/22aefc48-stats-morgan-sauvegarde-2026-12-25.json'
STALE="""()=>{const z=document.createElement('canvas');z.width=1280;z.height=720;const o=CanvasRenderingContext2D.prototype.drawImage;o.call(z.getContext('2d'),vid,0,0,1280,720);window.STALE=true;let Q=[];const rv=HTMLVideoElement.prototype.requestVideoFrameCallback;
 CanvasRenderingContext2D.prototype.drawImage=function(s,...a){if(s===vid&&window.STALE){if(a.length===8){const kx=1280/vid.videoWidth,ky=720/vid.videoHeight;return o.call(this,z,a[0]*kx,a[1]*ky,a[2]*kx,a[3]*ky,...a.slice(4))}return o.call(this,z,...a)}return o.call(this,s,...a)};
 vid.requestVideoFrameCallback=f=>{if(window.STALE){Q.push(f);return 0}return rv.call(vid,f)};
 vid.addEventListener('playing',()=>setTimeout(()=>{if(!window.STALE)return;window.STALE=false;const q=Q;Q=[];q.forEach(f=>rv.call(vid,f))},60))}"""
async def main():
  async with async_playwright() as p:
    c=await p.chromium.launch_persistent_context('/tmp/prof39t',viewport={'width':390,'height':844},device_scale_factor=2,has_touch=True,service_workers='block',args=['--autoplay-policy=no-user-gesture-required']);q=await c.new_page();q.on('pageerror',lambda e:print('ERR',str(e)[:300],flush=True));q.on('dialog',lambda d:asyncio.ensure_future(d.accept()));J=q.evaluate
    await q.goto(U);await q.wait_for_timeout(800)
    if not await J("S.matches.some(m=>m.id===1798196710403)"):
        await q.click('#t3');await q.set_input_files('#backupin',BK);await q.wait_for_function("S.matches.some(m=>m.id===1798196710403)");await q.wait_for_timeout(800)
    await J("matchGo(1798196710403);tab(4)");await q.wait_for_timeout(1500);await q.set_input_files('#vfile','/home/claude/ccv/set1.webm');await q.wait_for_function('vid.duration>0');await q.wait_for_timeout(1500)
    print('ouverture',await J("[TR.taps.length,!!TR.res,!!TC,$('vgo').textContent,$('valt').textContent,$('trmsg').textContent]"),flush=True);await q.screenshot(path='/home/claude/ui/v39a.png')
    X={107.7:650,1048.2:860,683.7:473,166.2:544,458.7:633}
    if await J('trOwn()')<4:
        await J("()=>new Promise(r=>{vid.currentTime=vid.duration-.1;vid.onseeked=()=>{vid.onseeked=null;setTimeout(r,500)}})");await J(STALE);await q.click('#vgo')
        for i in range(13):
            await q.wait_for_function("trPick&&trPick.f",timeout=30000);t=await J('trPick.f.t');b=await J('trPick.f.b');k=[v for a,v in X.items() if abs(a-t)<.3]
            if i==0:await q.screenshot(path='/home/claude/ui/v39b.png')
            if not k:print('autre image',round(t,1));await q.click('#pkno');await q.wait_for_timeout(300);continue
            j=min(range(len(b)),key=lambda j:abs((b[j][0]+b[j][2])/2-k[0]));print('photo',round(t,1),[round(z) for z in b[j]],flush=True);await J(f'(()=>{{const p=trPick;trPick=null;p.end({{j:{j}}})}})()')
            if await J('TR.on'):break
            await q.wait_for_timeout(400)
            if await J('TR.taps.length')>=4:break
        print('photos différentes',await J("new Set(TR.taps.map(t=>JSON.stringify(t.b))).size"),'figée',await J('window.STALE'),flush=True)
    else:await J('void trStart()')
    t0=time.time();await q.wait_for_timeout(3000)
    while await J('TR.on')or not await J('!!TR.res'):
        print(round(time.time()-t0),await J("$('trmsg').textContent+' '+JSON.stringify(BF&&BF.st||{})"),flush=True);await q.wait_for_timeout(60000)
        if time.time()-t0>7000:break
    await q.wait_for_timeout(1500);print('FIN',round(time.time()-t0),await J("[$('trmsg').textContent,$('vgo').textContent,trCnt()]"));o=await J("({p:TR.res,c:TC&&TC.v,todo:vaTodo(),sc:M().sc,segs:VS.segs})");json.dump(o,open('/home/claude/ccv/r37.json','w'));print([(r['s'],r['st'],r['c'],round(r['cov'],2)) for r in o['p']['r']]);print(o['c'] and [(x['t'],x['g'],x['p']) for x in o['c']['L']]);await c.close()
asyncio.run(main())
