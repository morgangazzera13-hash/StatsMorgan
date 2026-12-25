src=open('/home/claude/patch32.py').read()
exec(src.replace("replace('/home/claude/v31/','/home/claude/v32/')","replace('/home/claude/v31/','/home/claude/v33/')").replace('"stats-morgan-v32"','"stats-morgan-v33"').replace("'/home/claude/app32.js'","'/home/claude/app33.js'"))
assert p.startswith('/home/claude/v33/')
h=open(p,encoding='utf-8').read()
a="// ===== v32 : une recherche ne continue plus";assert h.count(a)==1
h=h.replace(a,open('/home/claude/new33.js').read()+a)
# étapes ouvrables
rep("$('steps').innerHTML=['Vidéo','Échanges','Suivi','Revue'].map((t,k)=>`<li class=","const op=k=>trOK()&&(k===0?hasV||!!sD(slot()).vf:k===1?n>0:k===2?hasV&&!!r:n>0&&(hasV||dv));$('steps').innerHTML=['Vidéo','Échanges','Suivi','Revue'].map((t,k)=>`<li class=")
rep("</i><b>${t}</b><span>${T[k]}</span></li>`","</i>${op(k)?`<button data-st=\"${k}\">`:''}<b>${t}</b><span>${T[k]}</span>${op(k)?'<svg class=\"ic\" viewBox=\"0 0 24 24\" aria-hidden=\"true\"><path d=\"M9 5.5l6.5 6.5L9 18.5\"/></svg></button>':''}</li>`")
rep("()=>slotGo(k),'Rouvrir la revue',()=>rvOpen())","()=>slotGo(k),'Revoir les échanges',()=>xlOpen())")
rep("()=>tab(2),'Rouvrir la revue',()=>rvOpen())","()=>tab(2),'Revoir les échanges',()=>xlOpen())")
# revue normale : on retient qui gagne chaque point
rep(" if(m.rv&&m.rv.H&&m.rv.q!==rvSig())m.rv.H=[];"," wInit();if(m.rv&&m.rv.H&&m.rv.q!==rvSig())m.rv.H=[];$('rv').classList.remove('one');")
rep("const m=M();m.rv={i,at:VS.segs[i]?+VS.segs[i].s.toFixed(1):1e9,H:m.rv&&m.rv.H||[]};rvKeep();setTimeout(whereSave,0);","const m=M();if(RV.one)oneCtx(i);else{m.rv={i,at:VS.segs[i]?+VS.segs[i].s.toFixed(1):1e9,H:m.rv&&m.rv.H||[],W:m.rv&&m.rv.W||[]};rvKeep()}setTimeout(whereSave,0);")
rep("RV.props=h&&h.p?h.p.slice():r?","RV.props=RV.one?[]:h&&h.p?h.p.slice():r?")
rep("function rvKeep(){const m=M();","function rvKeep(){const m=M();if(RV&&RV.one){save();return}")
rep("function rvSnap(x){","function rvSnap(x){if(RV.one){oneSnap();return}")
rep("async function rvUndo(){","async function rvUndo(){if(RV&&RV.one){vid.pause();return oneUndo()}")
rep("if(h.w)msg='Point annulé';","if(h.w)msg='Point annulé';if(m.rv.W&&VS.segs[h.i])m.rv.W=m.rv.W.filter(x=>x.t<VS.segs[h.i].s);")
rep("else if(w){rvSnap({w:1});cs[w.dataset.rw]++;svSc();","else if(w&&RV.one)oneWin(w.dataset.rw);else if(w){rvSnap({w:1});cs[w.dataset.rw]++;svSc();wPut(RV.s,w.dataset.rw);")
rep("if(RV.st==='end'){rvSnap({w:1});rvGo(RV.i+1);return}","if(RV.one&&RV.st==='end'){rvGo(RV.i);return}if(RV.st==='end'){rvSnap({w:1});wPut(RV.s,'x');rvGo(RV.i+1);return}")
rep("function rvDrop(){","function rvDrop(){if(RV.one){oneDrop();return}")
rep("if(!RV)return;$('rv').dataset.st=RV.st;","if(!RV)return;$('rv').dataset.st=RV.st;setTimeout(()=>RV&&oneUi(),0);")
rep("function rvClose(){if(!RV)return;","function rvClose(){if(!RV)return;if(RV.one){cancelAnimationFrame(RV.raf);const c=RV.c0;RV=null;vid.pause();vid.playbackRate=1;$('rv').classList.add('hide');$('rv').classList.remove('one');cs.set=c.set;cs.line=c.line;cs.g=null;cs.t=undefined;ldSc();ui();trUi();xlDraw();whereSave();return}")
# écran de fin : revoir plutôt que tout recommencer
rep("fin?'Recommencer la revue':''","fin?'Revoir les échanges':''")
rep(":run||s==='end'?'Pas un échange':''",":run||s==='end'?'Pas un échange':fin?'Recommencer la revue':''")
i=h.index("if(RV.st==='fin'){if(confirm('Recommencer la revue");j=h.index("return}",i)+7;blk=h[i:j];assert 'rvGo(0)' in blk
h=h[:i]+"if(RV.st==='fin'){rvClose();xlOpen();return}"+h[j:]
rep("$('rvn2').onclick=()=>{if(!RV)return;","$('rvn2').onclick=()=>{if(!RV)return;const m=M();"+blk)
# reprise après fermeture : la liste se rouvre
rep("if(RV&&RV.st!=='fin'&&RV.s){","if(RV&&RV.one||!$('xl').classList.contains('hide'))o.xl=1;else if(RV&&RV.st!=='fin'&&RV.s){")
rep("tab(o.tab);if(o.tab===4&&o.rv&&o.rv.k===VK())","tab(o.tab);if(o.tab===4&&o.xl)xlOpen();if(o.tab===4&&o.rv&&o.rv.k===VK())")
# la copie temporaire reste deux jours après la revue
rep("x.done||now-x.t>12096e5","x.done&&now-Math.max(x.done,x.t)>1728e5||now-x.t>12096e5")
rep("{...tmpG()[VK()],done:1}","{...tmpG()[VK()],done:Date.now()}")
rep("Elle s’efface toute seule après la revue.","Elle s’efface toute seule deux jours après la revue.")
# écran
rep('<div id="rvn"><button','<div id="rvnav" class="hide"><button class="chip" id="rvprev">Précédent</button><button class="chip" id="rvnext">Suivant</button></div><div id="rvn"><button')
rep('<div id="ed" class="hide"','<div id="xl" class="hide" role="dialog" aria-modal="true" aria-labelledby="xlt"><div class="pkh" id="xlh"><h2 id="xlt"></h2><button class="link" id="xlx">Fermer</button></div><div id="xlf" class="seg" role="group" aria-label="Filtre"></div><button class="pri wide hide" id="xlc"></button><button class="pri wide hide" id="xlv">Rechoisir la vidéo pour les revoir</button><ul id="xll"></ul><button class="link" id="xlm">Ajouter, fusionner ou scinder des échanges</button></div>\n<div id="ed" class="hide"')
i=h.index('</style>')
h=h[:i]+"""/* liste des échanges */
#xl{position:fixed;inset:0;z-index:19;background:#fff;overflow-y:auto;overscroll-behavior:contain;padding:0 max(16px,calc(50vw - 360px)) calc(env(safe-area-inset-bottom,0px) + 24px)}
#xlh{position:sticky;top:0;z-index:2;background:#fff;padding:calc(env(safe-area-inset-top,0px) + 6px) 0 4px}
#xlf{margin:4px 0 6px}#xlf span{font-weight:400;font-variant-numeric:tabular-nums}
#xl .pri{margin:8px 0}
#xll{list-style:none;margin:0 0 10px;padding:0}#xll li{border-bottom:1px solid var(--line)}
#xll button{display:grid;grid-template-columns:34px minmax(0,1fr) auto;gap:10px;align-items:center;width:100%;min-height:60px;padding:8px 0;text-align:left}
#xll b{font-weight:600;font-variant-numeric:tabular-nums}
.xa{display:grid;gap:3px;font-size:16px}.xa em{font-style:normal;color:var(--mut)}.xa i{display:inline-block;width:11px;height:11px;border-radius:50%;margin-right:7px;vertical-align:-1px}
.xs{text-align:right;font-weight:600;font-variant-numeric:tabular-nums}.xs small{display:block;font-weight:400;font-size:14px;color:var(--mut)}
#steps li button{flex:1;display:flex;align-items:center;gap:10px;min-height:48px;text-align:left;color:inherit;font:inherit}#steps button svg{width:18px;height:18px;margin-right:-4px;stroke:#5c5c5c}
#steps .ok button svg{stroke-width:2}
#rvnav.hide{display:none}#rvnav:not(.hide){display:grid;grid-template-columns:1fr 1fr;gap:8px;margin:12px 0 8px}#rvnav .chip:disabled{opacity:.35}
#rv.one #rvR{display:flex;flex-direction:column}#rv.one #rvR>*{flex:none}#rv.one #rvl{order:-1;margin:6px 0 8px}#rv.one #rvskip{display:none}#rv.one[data-st=play] #rvline,#rv.one[data-st=wait] #rvline,#rv.one[data-st=end] #rvline{display:none}
#rvr .big2.off{background:#fff;color:#000;border:1.5px solid #8a8a8a}
"""+h[i:]
rep('Version 32','Version 33')
open(p,'w',encoding='utf-8').write(h)
s=re.search(r'<script>(.*)</script>',h,re.S).group(1);open('/home/claude/app33.js','w').write(s)
allid=set(re.findall(r'id=\\?"([^"\\]+)',h));print('manquants',sorted(set(re.findall(r"\$\('(\w+)'\)",s))-allid))
