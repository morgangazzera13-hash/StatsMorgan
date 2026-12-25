src=open('/home/claude/ccv/dump.py').read();exec(src[:src.index("asyncio.run(main())")].replace("exec(src[:src.index(\"async def main\")]","exec(src[:src.index(\"async def main\")]"))
import glob,re
async def main():
  async with async_playwright() as p:
    d=glob.glob('/tmp/prof39t/Default/IndexedDB/*.leveldb');port=int(re.search(r'_(\d+)\.indexeddb',d[0]).group(1));s2=http.server.ThreadingHTTPServer(('127.0.0.1',port),functools.partial(H,directory=R));threading.Thread(target=s2.serve_forever,daemon=True).start()
    c=await p.chromium.launch_persistent_context('/tmp/prof39t',viewport={'width':390,'height':844},device_scale_factor=2,has_touch=True,service_workers='block',args=['--autoplay-policy=no-user-gesture-required']);q=await c.new_page();q.on('pageerror',lambda e:print('ERR',str(e)[:400],flush=True));q.on('dialog',lambda d:asyncio.ensure_future(d.accept()));J=q.evaluate
    await q.goto(f'http://127.0.0.1:{port}/index.html');await q.wait_for_timeout(1200);await J("matchGo(1798196710403);tab(4)");await q.wait_for_timeout(1200);await q.set_input_files('#vfile','/home/claude/ccv/set1.webm');await q.wait_for_function('vid.duration>0');await q.wait_for_timeout(1500)
    print('photos',await J('TR.taps.length'),flush=True);t0=time.time();await J("trFinish(VK())");print('suivi',round(time.time()-t0,1),'s',await J("[trCnt(),TR.res.r.map(r=>r.k==null?'?':'165432'[r.k]).join(''),TR.res.r.map(r=>r.us?'N':'e').join('')]"),flush=True)
    t0=time.time();await J('void tcScan()');await q.wait_for_timeout(3000)
    while await J('TR.on'):
        print(round(time.time()-t0),await J("$('trmsg').textContent+' '+JSON.stringify(BF&&BF.st||{})"),flush=True);await q.wait_for_timeout(60000)
    print('FIN',round(time.time()-t0),await J("[$('trmsg').textContent,$('vgo').textContent]"));o=await J("({p:TR.res,c:TC&&TC.v,todo:vaTodo(),sc:M().sc,W:(M().rv||{}).W,segs:VS.segs})");json.dump(o,open('/home/claude/ccv/r37.json','w'));print(o['c'] and [(x['t'],x['g'][:3],x['p']) for x in o['c']['L']]);await q.screenshot(path='/home/claude/ui/v39c.png');await c.close()
asyncio.run(main())
