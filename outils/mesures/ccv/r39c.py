# v38 à partir des détections déjà gardées : python3 r38.py <profil> <port> <match> <video> <sortie>
import asyncio,http.server,threading,functools,shutil,json,time,sys
from playwright.async_api import async_playwright
PR,PORT,ID,VID,OUT=sys.argv[1:6];PORT=int(PORT);R='/tmp/site39c'+OUT.split('.')[0];shutil.rmtree(R,ignore_errors=True);shutil.copytree('/home/claude/v39',R);import pathlib;_h=pathlib.Path(R+'/index.html');_t=_h.read_text();_h.write_text(_t.replace('/*DBG*/',"(window.DBG=window.DBG||[]).push({t:c.t,b,f:{...f},pr,q:[c.q.x,c.q.y,c.q.r],trk:c.b0,R:RV.map(o=>({b:o.b,f:{...bfP(c.q,o.b,o.Z)}}))});"))
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
H.extensions_map={**H.extensions_map,'.js':'text/javascript','.wasm':'application/wasm'}
s=http.server.ThreadingHTTPServer(('127.0.0.1',PORT),functools.partial(H,directory=R));threading.Thread(target=s.serve_forever,daemon=True).start()
D='/tmp/pr39c'+OUT.split('.')[0];shutil.rmtree(D,ignore_errors=True);shutil.copytree(PR,D,ignore=shutil.ignore_patterns('Cache','Code Cache','Singleton*'))
async def main():
  async with async_playwright() as p:
    c=await p.chromium.launch_persistent_context(D,viewport={'width':390,'height':844},device_scale_factor=2,has_touch=True,service_workers='block',args=['--autoplay-policy=no-user-gesture-required']);q=await c.new_page();q.on('pageerror',lambda e:print('ERR',str(e)[:300],flush=True));q.on('dialog',lambda d:asyncio.ensure_future(d.accept()));J=q.evaluate
    await q.goto(f'http://127.0.0.1:{PORT}/index.html');await q.wait_for_timeout(1500);print(await J("document.body.textContent.match(/Version \\d+/)[0]"),flush=True)
    await J(f"(()=>{{matchGo({ID});tab(4)}})()");await q.wait_for_timeout(1000);await q.set_input_files('#vfile',VID);await q.wait_for_function('vid.duration>0');await q.wait_for_timeout(2500)
    print('photos',await J('TR.taps.length'),'échanges',await J('VS.segs.length'),flush=True)
    await J("(async()=>{const id=VK();await trTx('readwrite',s=>{s.delete(id+'/p')});await tcOff(id);TR.res=null})()");void=await J('void trStart()');t0=time.time();await q.wait_for_timeout(4000);print(await J("$('trmsg').textContent+' | '+TR.on+' '+(typeof AN)+' '+VS.segs.length"),flush=True)
    while not await J('!!TR.res'):
        print(round(time.time()-t0),await J("$('trmsg').textContent.slice(0,90)"),flush=True);await q.wait_for_timeout(60000)
    await q.wait_for_function('!!TR.res',timeout=3000000);await q.wait_for_timeout(5000)
    while await J('!!(TR.on||AN)'):
        print(round(time.time()-t0),await J("(trPick?'PHOTO ':'')+$('trmsg').textContent.slice(0,90)"),flush=True);await q.wait_for_timeout(20000)
    o=await J("({p:TR.res,c:TC&&TC.v,todo:vaTodo(),sc:M().sc,W:(M().rv||{}).W,segs:VS.segs,acts:AV(),dbg:window.DBG,msg:$('trmsg').textContent})");json.dump(o,open(OUT,'w'));print('FIN',round(time.time()-t0),o['msg'],await J("[trCnt(),TR.res.r.map(r=>r.k==null?'?':'165432'[r.k]).join('')]"),flush=True);print([(x['t'],x['g'][:3],x['p']) for x in o['c']['L']] if o['c'] else None,flush=True);await c.close()
asyncio.run(main())
