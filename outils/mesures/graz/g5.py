import asyncio,http.server,threading,functools,json,shutil,sys,os,time
from playwright.async_api import async_playwright
V=os.environ.get('V','v34');OPP=int(os.environ.get('OPP','0'));PORT=int(os.environ.get('PORT','8765'));R='/tmp/siteG'+V+'';shutil.rmtree(R,ignore_errors=True);shutil.copytree(f'/home/claude/{V}',R)
_t=open(R+'/index.html').read();open(R+'/index.html','w').write(_t.replace('/*DBG*/','(window.DBG=window.DBG||[]).push({t:c.t,b,f:{...f},pr,q:[c.q.x,c.q.y,c.q.r],trk:c.b0,R:RV.map(o=>({b:o.b,f:{...bfP(c.q,o.b,o.Z)}}))});'))
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
H.extensions_map={**H.extensions_map,'.js':'text/javascript','.wasm':'application/wasm'}
http.server.ThreadingHTTPServer.allow_reuse_address=True
s=http.server.ThreadingHTTPServer(('127.0.0.1',PORT),functools.partial(H,directory=R));threading.Thread(target=s.serve_forever,daemon=True).start();U=f'http://127.0.0.1:{PORT}/index.html'
st="({pas:[...document.querySelectorAll('#steps li')].map(l=>l.innerText.replace(/\\n/g,' ')),bouton:$('vgo').textContent,info:$('vinfo').textContent,p:$('pinfo').textContent,msg:$('trmsg').textContent})"
ACT=[x for x in json.load(open('/home/claude/graz/actions.json'))]
async def boot(p,clip,prof):
    c=await p.chromium.launch_persistent_context(prof,args=['--autoplay-policy=no-user-gesture-required'],viewport={'width':390,'height':844},service_workers='block');q=c.pages[0] if c.pages else await c.new_page();q.on('pageerror',lambda e:print('ERR',str(e)[:300],flush=True));q.on('console',lambda m:print(m.text[:120],flush=True) if 'échange' in m.text else None);q.on('dialog',lambda d:asyncio.ensure_future(d.accept()));await q.goto(U);await q.wait_for_timeout(800);await q.evaluate('tab(4)');await q.set_input_files('#vfile',clip);await q.wait_for_function('vid.duration>0',timeout=60000);await q.wait_for_timeout(1500);return c,q
async def echanges(q):
    if await q.evaluate('VS.segs.length')==0:
        await q.evaluate('void anGo()');t=time.time()
        while True:
            await q.wait_for_timeout(15000);z=await q.evaluate("[!!AN,VS.segs.length,vid.currentTime]")
            if not z[0] and z[1]:break
            if time.time()-t>1500:print('trop long',z);break
        await q.wait_for_timeout(2000)
        while await q.evaluate('!!AN'):await q.wait_for_timeout(3000)
    r=await q.evaluate("({segs:VS.segs.map(s=>[s.s,s.e,s.review]),how:howOf(RAW.v),bf:RAW.v.bf,w:RAW.v.w,gap:gapL(RAW.v,1)})");r['b']=await q.evaluate("trGet('b:'+VK())");return r
async def touchers(q,v,n,k=4):
    # 4 touchers sur le bon joueur, à des moments où l'annotation dit où il est
    S=await q.evaluate('VS.segs.map(s=>[s.s,s.e])')
    import numpy as np
    ann=np.loadtxt('/home/claude/graz/code/x/info/annotations.txt');ann=ann[(ann[:,0]==v)&(ann[:,9]==n)&(ann[:,10]==OPP)];ts=sorted({round(f/25,2) for f in ann[:,1]});W=[]
    # des moments éloignés d'au moins 20 s, dans un échange trouvé, comme les photos proposées par l'app
    for t in ts:
        if any(a+.5<t<b-.5 for a,b in S) and (not W or t-W[-1]>20):W.append(t)
    pick=[(W[int(i*(len(W)-1)/(max(1,min(len(W)-1,k+4))))],None) for i in range(min(len(W),k+5))];pick=pick[::2]+pick[1::2];print('  moments',len(W),flush=True)
    out=[]
    for t,x in pick:
        if len(out)>=k:break
        r=ann[np.argmin(abs(ann[:,1]-t*25))];b=[z/1.5 for z in r[3:7]]
        z=await q.evaluate("""async([t,b])=>{await seekVideo(t);await trPaint();const f=await trGrab(0),B=[b[0],b[1]-f.Y,b[2],b[3]-f.Y];let j=-1,m=0;f.b.forEach((q,i)=>{const w=Math.max(0,Math.min(q[2],B[2])-Math.max(q[0],B[0])),h=Math.max(0,Math.min(q[3],B[3])-Math.max(q[1],B[1])),u=(q[2]-q[0])*(q[3]-q[1])+(B[2]-B[0])*(B[3]-B[1])-w*h;if(w*h/u>m){m=w*h/u;j=i}});const o=j>=0&&Math.abs((f.b[j][0]+f.b[j][2])-(B[0]+B[2]))/2<30&&m>.25;m=o?m+1:0;if(o){(window.__T=window.__T||[]).push({t:+vid.currentTime.toFixed(2),b:f.b,D:f.D,I:f.I,j});}return[t,m,j,f.b.length]}""",[t,b]);out.append(z) if z[1]>1 else None;print('  toucher',[round(q,2) for q in z],flush=True)
    await q.evaluate("async()=>{TR.taps=window.__T;window.__T=[];TR.res=null;TR.ext=[];await trPut(VK()+'/t',TR.taps);await tcOff(VK())}")
async def suivre(q,v,n):
    ro={2:'Réceptionneur-attaquant',9:'Réceptionneur-attaquant',3:'Central',4:'Central',10:'Passeur',14:'Pointu',18:'Libero'}[n];print('poste',ro,await q.evaluate("r=>{const m=M(),p=m.players.find(p=>p.id===m.player);p.position=r;save();return p.position}",ro),flush=True)
    await q.evaluate('window.DBG=[]');await touchers(q,v,n);await q.evaluate('void trStart()');await q.wait_for_timeout(4000)
    k_=0
    while not await q.evaluate('!TR.on&&!!TC'):
        await q.wait_for_timeout(8000);k_+=1
        if k_%15==0:print('   ',await q.evaluate("$('trmsg').textContent+' '+JSON.stringify(TR.spd||{})"),flush=True)
        if 'interromp' in await q.evaluate("$('trmsg').textContent"):print(await q.evaluate(st));break
    return await q.evaluate('({tc:TC&&TC.v,p:TR.res,dbg:window.DBG||[],msg:$("trmsg").textContent})')
if __name__=='__main__':
  async def main():
    v=int(sys.argv[1]);clip=sys.argv[2];pl=[int(x) for x in sys.argv[3].split(',')];tag=sys.argv[4]
    async with async_playwright() as p:
      c,q=await boot(p,clip,'/tmp/profG_'+tag);t=time.time();r=await echanges(q);json.dump(r,open(f'/home/claude/graz/{tag}_ech.json','w'));print('échanges',len(r['segs']),r['how'],'im/s',r['bf'],'trous',r['gap'],round(time.time()-t),'s',flush=True);print(await q.evaluate(st),flush=True)
      if os.environ.get('RAZ'):print('effacés',await q.evaluate("(async()=>{const k=VK();let n=0;for(const s of VS.segs){await trTx('readwrite',x=>{x.delete(k+'/r/'+trKey(s));x.delete(k+'/q/'+trKey(s))});n++}TR.res=null;await trTx('readwrite',x=>x.delete(k+'/p'));return n})()"),flush=True)
      if os.environ.get('DENSE'):
        q.set_default_timeout(0)
        print('dense',await q.evaluate("""(async()=>{const id=VK();let n=0;for(const s of VS.segs){const F=[];for(let t=s.s;t<s.e;t+=.22){if(!await trAt(t))continue;const f=await trGrab(0);F.push({t:+t.toFixed(2),b:f.b.map(b=>b.map(v=>Math.round(v))),D:f.D,I:f.I});n++}await trPut(id+'/r/'+trKey(s),F);console.log('échange',trKey(s),F.length)}return n})()"""),flush=True)
      for n in pl:
        t=time.time();o=await suivre(q,v,n);json.dump(o,open(f'/home/claude/graz/{tag}_n{n}.json','w'));print('n',n,'actions',len(o['tc']['L']),o['tc']['n'],o['tc']['sec'],'s','suivis',sum(r['st'] for r in o['p']['r']),'/',len(o['p']['r']),round(time.time()-t),'s',flush=True)
      o=await q.evaluate("(async()=>{const k=VK(),o={r:{}};for(const s of VS.segs){const F=await trGet(k+'/r/'+trKey(s));if(F)o.r[trKey(s)]=F.map(f=>({t:f.t,b:f.b,D:bkOut('',f.D),I:f.I&&bkOut('',f.I)}))}return o})()");json.dump(o,open(f'/home/claude/graz/{tag}_det.json','w'))
      await c.close()
  asyncio.run(main())
