import asyncio,http.server,threading,functools,json,shutil,sys
from playwright.async_api import async_playwright
R='/tmp/site39e';shutil.rmtree(R,ignore_errors=True);shutil.copytree('/home/claude/v39',R)
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
H.extensions_map={**H.extensions_map,'.js':'text/javascript','.wasm':'application/wasm'}
_t=open(R+'/index.html').read();open(R+'/index.html','w').write(_t.replace('/*DBG*/','(window.DBG=window.DBG||[]).push({t:c.t,b,f:{...f},pr,q:[c.q.x,c.q.y,c.q.r],trk:c.b0,R:RV.map(o=>({b:o.b,f:{...bfP(c.q,o.b,o.Z)}}))});'))
s=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=R));threading.Thread(target=s.serve_forever,daemon=True).start();U=f'http://127.0.0.1:{s.server_address[1]}/index.html'
st="({pas:[...document.querySelectorAll('#steps li')].map(l=>l.innerText.replace(/\\n/g,' ')),bouton:$('vgo').textContent,autre:$('valt').classList.contains('hide')?'':$('valt').textContent,info:$('vinfo').textContent,msg:$('trmsg').textContent})"
async def suivi(q):
    import time;t=time.time()
    while await q.evaluate('TR.on'):
        print(round(time.time()-t),await q.evaluate("$('trmsg').textContent+' '+JSON.stringify(BF&&BF.st||{})"),flush=True);await q.wait_for_timeout(45000)
async def boot(p,prof=None,clip='/home/claude/na/full720.webm'):
    b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);c=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,has_touch=True,service_workers='block');q=await c.new_page();q.on('pageerror',lambda e:print('ERR',str(e)[:300]));q.on('dialog',lambda d:(print('   question :',d.message[:120]),asyncio.ensure_future(d.accept())))
    await q.goto(U);await q.click('#t3');await q.set_input_files('#backupin','/home/claude/na/sauv.json');await q.wait_for_function("S.matches.some(m=>m.id===1798046361957)");await q.wait_for_timeout(800);print(await q.inner_text('#backupmsg'))
    await q.evaluate("matchGo(1798046361957);tab(4)");await q.set_input_files('#vfile',clip);await q.wait_for_function('vid.duration>0',timeout=60000);await q.wait_for_timeout(1500);return b,c,q
if __name__=='__main__':
  async def main():
    async with async_playwright() as p:
      b,c,q=await boot(p);print(await q.evaluate('[TR.taps.length,VS.segs.length,M().players.map(p=>p.position)]'),flush=True)
      await q.evaluate("(async()=>{const id=VK();await trTx('readwrite',s=>{s.delete(id+'/p')});await tcOff(id);TR.res=null})()");await q.evaluate('void trStart()');await q.wait_for_timeout(4000)
      import time;t=time.time()
      while not await q.evaluate('!!TR.res&&!TR.on&&!!TC'):
        print(round(time.time()-t),await q.evaluate("$('trmsg').textContent"),flush=True);await q.wait_for_timeout(60000)
        if 'interromp' in await q.evaluate("$('trmsg').textContent"):break
      o=await q.evaluate("(async()=>{const k=VK(),o={t:TR.taps.map(p=>({...p,D:bkOut('',p.D),I:bkOut('',p.I)})),p:TR.res,c:TC&&TC.v,dbg:window.DBG||[],r:{}};for(const s of VS.segs){const F=await trGet(k+'/r/'+trKey(s));if(F)o.r[trKey(s)]=F.map(f=>({t:f.t,b:f.b,D:bkOut('',f.D),I:f.I&&bkOut('',f.I)}))}return o})()");json.dump(o,open('/home/claude/t39/ent.json','w'));print('FIN',o['c'] and [(x['t'],x['g'][:3],x['p']) for x in o['c']['L']],flush=True)
  asyncio.run(main())
