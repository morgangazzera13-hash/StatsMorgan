import re
exec(open('/home/claude/patch29.py').read().replace('/home/claude/v29/','/home/claude/v30/').replace("stats-morgan-v29","stats-morgan-v30").replace('/home/claude/app29.js','/home/claude/app30.js'))
h=open(p,encoding='utf-8').read()
def cut(a,b,s):
    i=s.index(a)+len(a);return s[i:s.index(b,i)]
# ---------- page ----------
i=h.index('<section id="p4"');j=h.index('</section>',i)+10;o=h[i:j];t=open('/home/claude/p4_30.html',encoding='utf-8').read()
say=cut('<h2>Saisir en regardant</h2>','</section>',o);say=say[:say.rindex('</div>')]
reg=cut('<summary>Réglages de la détection</summary>','</details>',o)
t=t.replace('@@VID@@',cut('<div id="vwrap">','</div>\n<div id="vslot"',o)).replace('@@SAY@@',say).replace('@@REG@@',reg);h=h[:i]+t.rstrip()+h[j:]
rep('<header><select id="msel" aria-label="Match affiché"></select></header>','<header><select id="msel" aria-label="Match affiché"></select><select id="vsel" aria-label="Vidéo du match complet ou d’un set"></select></header>')
rep('<section id="p1" class="hide">\n<div class="board">','<section id="p1" class="hide">\n<div class="ca"><div class="board">')
rep('<select class="plsel soft" aria-label="Joueur observé"></select>\n<div class="lines"><button id="lf"','<select class="plsel soft" aria-label="Joueur observé"></select></div>\n<div class="cb"><div class="lines"><button id="lf"')
rep('<div class="headrow"><h2>Dernières actions</h2><button class="link" id="undo">Annuler la dernière</button></div><ul id="last" class="acts"></ul>\n</section>','</div><div class="cc"><div class="headrow"><h2>Dernières actions</h2><button class="link" id="undo">Annuler la dernière</button></div><ul id="last" class="acts"></ul><button class="link hide" id="lall"></button></div>\n</section>')
rep('<section id="p3" class="hide">\n','<section id="p3" class="hide">\n<details class="item"><summary>Nom du match</summary><div class="newrow"><input id="rn" aria-label="Nom du match" enterkeyhint="done"><button class="pri" id="rnok">Renommer</button></div></details>\n')
rep('<p class="note" id="playerStatus" aria-live="polite"></p>','<ul id="pllist" class="pll"></ul><p class="note" id="playerStatus" aria-live="polite"></p>')
rep('Un fichier avec tous tes matchs. Les vidéos n’y sont pas.','Un fichier avec tous tes matchs, tes échanges, ton suivi et ta revue. Sert aussi à passer de l’iPhone à la tablette : importer ajoute les matchs, sans effacer ceux déjà présents. Les vidéos n’y sont pas.')
rep('Copie ce texte dans Excel.','Copie ce texte, puis colle-le dans Excel : chaque information va dans sa colonne.');rep('Erreur directe, Sauvetage, Temps, Joueur.</p>','Erreur directe, Sauvetage, Temps, Joueur, Vidéo.</p>')
rep('<div id="toast" role="status"></div>','''<div id="ed" class="hide" role="dialog" aria-modal="true" aria-labelledby="edt"><div class="sheet"><div class="pkh"><h2 id="edt">Corriger l’action</h2><button class="link" id="edx">Fermer</button></div><div class="g3" id="edg"></div><div class="gr" id="edr"></div><div class="lines" id="edl"></div><div class="seg" id="eds" role="group" aria-label="Set"></div><div class="chips"><button class="chip" id="edh">Erreur directe</button><button class="chip" id="edv">Voir la vidéo</button><button class="chip" id="eddel">Supprimer</button></div><button class="pri wide" id="edok">Enregistrer</button></div></div>
<div id="toast" role="status"></div>''')
# ---------- styles ----------
rep('/* analyse */','''header{display:flex;align-items:center;gap:8px}header #msel{flex:1 1 auto;min-width:0}#vsel{display:none}select#vsel:not(#msel){flex:0 0 auto;width:auto;min-height:44px;border:0;padding:8px 26px 8px 8px;font-size:16px;font-weight:600;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23000' stroke-width='2.4' stroke-linecap='round'%3E%3Cpath d='M6 9l6 6 6-6'/%3E%3C/svg%3E") right 2px center/20px no-repeat}body[data-tab="4"] #vsel{display:block}
#p4{display:block}#vleft{display:contents}#vtl .tlw{margin-top:4px}#vtl .headrow{font-size:15px}#vtl .note{font-size:14px}#vinfo:empty,#pinfo:empty,#trmsg:empty{display:none}
#steps{list-style:none;margin:14px 0 12px;padding:0}#steps li{display:flex;align-items:center;gap:12px;min-height:44px;color:var(--mut)}#steps i{width:28px;height:28px;border-radius:50%;border:1.5px solid #8a8a8a;display:grid;place-items:center;font-style:normal;font-size:14px;font-weight:600}#steps b{font-weight:500}#steps span{margin-left:auto;font-size:15px;font-variant-numeric:tabular-nums}#steps .ok{color:var(--ink)}#steps .ok i{background:var(--ink);border-color:var(--ink);color:#fff}#steps .ok svg{width:18px;height:18px;stroke-width:2.6}#steps .now{color:var(--ink)}#steps .now i{border:2.5px solid var(--ink)}#steps .now b{font-weight:700}#steps .ok span,#steps .now span{color:var(--mut)}
.alt{display:flex;justify-content:space-between;gap:16px;margin-top:6px}#vplus{margin-left:auto}#vmore{margin-top:10px;border-top:1px solid var(--line)}#vmore .lines{margin-top:10px}#vsummary .key{margin-top:14px}
h1{font-size:26px;font-weight:700;letter-spacing:-.02em;margin:0}body.hlist[data-tab="0"] header{display:none}#home .headrow{margin:0 0 6px}#home.l .hd,#home.d .hl{display:none}.hn{display:none}
.mlist,.pll{list-style:none;margin:0;padding:0}.mlist li{border-bottom:1px solid var(--line)}.mlist button{width:100%;display:grid;grid-template-columns:minmax(0,1fr) auto;gap:2px 14px;align-items:center;text-align:left;padding:14px 0}.mn{font-size:18px;font-weight:600;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}.ms{grid-row:1/3;grid-column:2;font-size:30px;font-weight:700;letter-spacing:-.03em;font-variant-numeric:tabular-nums}.mi{display:flex;gap:12px;color:var(--mut);font-size:15px;min-width:0}.mi b{font-weight:600;color:var(--ink)}.mi b.lost,.setline b.lost{color:var(--mut);font-weight:400}.mi em{font-style:normal;margin-left:auto}.mlist .bar2{grid-column:1/3;display:flex;height:6px;gap:2px;margin-top:8px}.mlist .bar2 i{border-radius:3px;min-width:3px}
.back{display:inline-flex;align-items:center;margin:-4px 0 4px}.back::before{content:"";width:8px;height:8px;border-left:2px solid;border-bottom:2px solid;transform:rotate(45deg);margin:0 8px 0 3px}
.pll li{display:flex;align-items:center;justify-content:space-between;min-height:48px;border-bottom:1px solid var(--line)}#last [data-ed]{cursor:pointer}.acts li button.row{display:contents;text-align:left}.acts li .row div{text-align:left}
#ed{position:fixed;inset:0;z-index:20;background:rgba(0,0,0,.45);display:flex;align-items:flex-end;justify-content:center}.sheet{width:100%;max-width:560px;max-height:100%;overflow-y:auto;background:#fff;border-radius:18px 18px 0 0;padding:12px 16px calc(env(safe-area-inset-bottom,0px) + 16px)}.sheet .g3{margin-top:8px}.sheet .g3 button{min-height:52px}.sheet .gr button{min-height:52px;font-size:16px}.sheet .gr .dim{opacity:.38}.sheet .gr .sel{box-shadow:inset 0 0 0 3px #000}.sheet .pri{margin-top:14px}.sheet .pri:disabled{opacity:.4}#edh.on{background:var(--err);border-color:var(--err);color:#fff}
@media (max-width:759px),(max-height:480px){#rv[data-st=res] #rvv,#rv[data-st=edit] #rvv,#rv[data-st=res] #rvl{display:none}#rv .g3 button{min-height:52px}#rv .gr button:not(.big2){min-height:52px}}
/* analyse */''')
i=h.index('@media (min-width:960px) and (orientation:landscape)');j=h.index('\n',i)
h=h[:i]+'''@media (min-width:700px){body{max-width:680px}.court{max-width:560px;margin:0 auto}#ed{align-items:center}.sheet{border-radius:18px}}
@media (min-width:960px) and (orientation:landscape){body.vw{max-width:1180px}
body.vw #p4:not(.hide){display:grid;grid-template-columns:minmax(0,1fr) minmax(0,400px);column-gap:32px;align-items:start}#vleft{display:block;position:sticky;top:env(safe-area-inset-top,0px)}body.vw #vwrap{position:static;margin:0}body.vw #vid{max-height:calc(100vh - 330px)}#p4:has(#vwrap.hide){grid-template-columns:minmax(0,560px)!important;justify-content:center}#p4:has(#vwrap.hide) #vleft{display:none}
body.vw #p1:not(.hide){display:grid;grid-template:"a b" auto "c b" 1fr/minmax(0,1fr) minmax(0,1fr);column-gap:40px}.ca{grid-area:a}.cb{grid-area:b}.cc{grid-area:c}.cb .lines{margin-top:0}.cb .g3 button{min-height:76px}.cb .gr button{min-height:72px}
body.vw #ana.two2{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);column-gap:48px;align-items:start}#ana .an2>.block:first-child{margin-top:0}
body.vw[data-tab="0"] header{display:none}body.vw #home:not(.one){display:grid;grid-template-columns:minmax(0,400px) minmax(0,1fr);column-gap:48px;align-items:start}body.vw #home:not(.one)>div{display:block}body.vw #home:not(.one) .back{display:none}body.vw #home .hn{display:block;margin:4px 0 2px}body.vw #home.one{max-width:760px;margin:auto}.hc{display:grid;grid-template-columns:minmax(0,1fr) 210px;gap:28px;align-items:center}.hc .court{margin:0;max-width:none}.hc .bal{grid-row:1;grid-column:2;margin:0}.hc .key{grid-column:1;margin-top:-14px}.hc .bal .top{display:grid;grid-template-columns:1fr;gap:2px}.hc .bal .top b{order:-1;font-size:72px;line-height:1}.hc .bal .bar2{margin-top:12px}#home .acta{margin-top:18px}body.vw .mlist .here{box-shadow:-14px 0 0 var(--soft),14px 0 0 var(--soft);background:var(--soft)}}'''+h[j:]
# ---------- écran Vidéo ----------
i=h.index('function slotUi(){');j=h.index('// sets dont la vidéo est ouverte')
h=h[:i]+'''function slotUi(){const c=slot(),L=[0,1,2,3,4,5];$('vsel').innerHTML=L.map(n=>`<option value="${n}" ${n===c?'selected':''}>${n?'Set '+n:'Match'}${n!==c&&sHas(n)?' ✓':''}</option>`).join('');
 const F=L.filter(n=>n&&sD(n).vf),cut=s=>s.length>24?s.slice(0,10)+'…'+s.slice(-11):s;
 $('vslots').textContent=F.length>1?F.map(n=>'Set '+n+' : '+cut(String(sD(n).vf.n||'vidéo'))).join('\\n'):!L.some(n=>sD(n).vf||sHas(n))&&!vid.getAttribute('src')?'Filmé set par set ? Choisis toutes tes vidéos d’un coup, elles se rangent dans les sets.':'';
 const q=anTodo();if(!AN)$('pgo').textContent=q.length>1?`Trouver les échanges des ${q.length} sets`:sHas(c)?'Chercher de nouveau':'Trouver les échanges';$('vset').classList.toggle('hide',!!c);stepUi()}
'''+h[j:]
rep("$('vslot').onclick=e=>{const b=e.target.closest('[data-slot]');if(b)slotGo(+b.dataset.slot)};","$('vsel').onchange=async e=>{if(!await slotGo(+e.target.value))slotUi()};")
rep("$('sayv').style.order=VS.segs.length?1:3;","")
i=h.index("$('vinfo').textContent=VS.segs.length?('Échange '");j=h.index("}\nfunction parseCuts(){",i)
h=h[:i]+"$('vinfo').textContent=VS.segs.length&&vid.duration&&VS.segs[VS.segs.length-1].e>vid.duration+5?'Attention : cette liste dépasse la durée de la vidéo. Ce n’est sans doute pas la bonne vidéo.':''"+h[j:]
rep("vurl=URL.createObjectURL(blob);vid.preload='auto';vid.src=vurl;vid.load();","vurl=URL.createObjectURL(blob);vid.preload='auto';vid.src=vurl;vid.load();slotUi();")
# frise toujours sous la vidéo, liste dans les options
rep("const d=vid.duration||M().raw?.d||0;","const d=vid.duration||M().vd||0;")
rep("if(!VS.segs.length){$('vvalidmsg').textContent='';","if(!VS.segs.length){$('vtl').innerHTML='';$('vvalidmsg').textContent='';")
rep(" const od=el.querySelector('details'),op=od&&od.open;\n","")
i=h.index(' el.innerHTML=`<div class="tlw" id="tlw">');j=h.index("$('vlist').scrollTop=st;",i)
h=h[:i]+''' $('vtl').innerHTML=`<div class="tlw" id="tlw"><div class="tl">${bars}</div><div class="cur hide" id="cur" aria-hidden="true"><b></b></div></div><div class="headrow" style="margin-top:0"><b id="segn">${VS.segs.length} échange${VS.segs.length>1?'s':''}</b><span class="note" style="margin:0">${fmt(total)} de jeu${d?' sur '+fmt(d):''}</span></div>`;
 el.innerHTML=`${VS.segs.some(x=>x.review)?'<div class="key"><span><i class="tv"></i>À vérifier</span></div>':''}<div class="chips"><button class="chip" id="vadd">Ajouter ici</button><button class="chip" id="vmerge">Fusionner</button><button class="chip" id="vsplit">Scinder</button><button class="chip" id="vdelete">Supprimer</button></div><p class="note">Coche des échanges, ou change leur début et leur fin : tape 220 pour 2:20.</p><div id="vlist">${rows}</div>`;'''+h[j:]
rep("{const box=$('vsummary'),at=e=>","{const box=$('vtl'),at=e=>")
n=h.count("#vsummary");print('vsummary css',n)
rep("$('trmore').classList.toggle('hide',TR.on||!r);","$('trmore').classList.toggle('hide',TR.on||!r);$('trhere').classList.toggle('hide',!!(r&&r.lite));stepUi();")
rep("const trTodo=()=>!TR.res?[]:","const trTodo=()=>!TR.res||TR.res.lite?[]:")
rep("trMsg(r?(r.spd?","trMsg(r?(r.lite?'Suivi venu d’un autre appareil. Pour le corriger, relance-le ici avec « Changer de joueur ».':r.spd?")
rep("'Touche-toi sur 4 images, l’app te suit ensuite toute seule. Filme depuis votre côté du terrain.'","VS.segs.length?'Touche-toi sur 4 images, l’app te suit ensuite toute seule. Filme depuis votre côté du terrain.':''")
rep("Pour la refaire : Réglages de la détection > Recalculer.","Pour la refaire : Plus d’options > Réglages > Recalculer.")
# ---------- set de la saisie gardé quand on passe par Vidéo ----------
rep("function tab(n){","let keepSet=null;\nfunction tab(n){const was=!$('p4').classList.contains('hide');if(n===4&&!was)keepSet={id:S.cur,set:cs.set};if(n!==4&&was){if(slot()){cs.set=keepSet&&keepSet.id===S.cur?keepSet.set:1;cs.g=null;ldSc()}keepSet=null}document.body.dataset.tab=n;")
rep("document.body.classList.toggle('vw',n===4);","document.body.classList.toggle('vw',n!==3);if(n!==4)ui();")
rep("$('t0').onclick=()=>tab(0);","$('t0').onclick=()=>{HV=S.matches.length>1?'l':'d';tab(0)};")
i=h.index("$('msel').onchange=e=>{");j=h.index('\n',i);h=h[:i]+"$('msel').onchange=e=>matchGo(+e.target.value);"+h[j:]
rep("lcuts();ui();restoreVideoForMatch()};\ndocument.body.addEventListener('click',e=>{const b=e.target.closest('button');","keepSet=null;HV='d';lcuts();ui();restoreVideoForMatch()};\ndocument.body.addEventListener('click',e=>{const b=e.target.closest('button');")
# accueil
i=h.index('function home(){');j=h.index("document.body.addEventListener('click',e=>{const s=e.target.closest('[data-spot]')",i);h=h[:i]+h[j:]
# saisie : liste corrigeable
rep("$('last').innerHTML=actRows(M().actions.slice(-6).reverse(),a=>`Set ${a.set}, ${a.us}–${a.th}`)","{const N=M().actions.length;$('lall').classList.toggle('hide',N<7);$('lall').textContent=allA?'Voir moins':`Voir les ${N} actions`}\n$('last').innerHTML=M().actions.map((a,k)=>[a,k]).slice(allA?0:-6).reverse().map(([a,k])=>`<li data-ed=\"${k}\"><i class=\"c${cat(a)}\"></i><button class=\"row\" aria-label=\"Corriger : ${a.g} ${lab(a)}\"><div>${a.g} <b>${lab(a)}</b>${a.sv?', sauvetage':''}</div><span>Set ${a.set}, ${a.us}–${a.th}</span></button></li>`).join('')")
rep("$('undo').onclick=$('vundo').onclick=()=>{M().actions.pop();save();ui()};","$('undo').onclick=()=>{const a=M().actions.pop();save();ui();if(a)toast(a.g+' '+lab(a).toLowerCase()+' : annulé')};\n// sous la vidéo : la dernière action de cette vidéo, celle qui est affichée\n$('vundo').onclick=()=>{const L=AV().filter(a=>a.t!=null),a=L[L.length-1];if(!a)return;M().actions.splice(M().actions.indexOf(a),1);save();ui();toast(a.g+' '+lab(a).toLowerCase()+' : annulé')};")
# ---------- analyse ----------
rep("eff=T.Attaque.n?(of('Attaque','Point')-of('Attaque','Faute'))/T.Attaque.n:null","eff=T.Attaque.n?(of('Attaque','Point')-T.Attaque.C)/T.Attaque.n:null")
rep("if(eff!==null)(eff>=.25","if(T.Attaque.n>=5)(eff>=.25");rep("if(bps!==null)(bps>=.5","if(T.Block.n>=3)(bps>=.5");rep("if(rc!==null){","if(T.Réception.n>=5){");rep("if(sv!==null){","if(T.Service.n>=5){")
rep("${wk.length||nch?`<p class=\"w\">À travailler : ${wk.length?J(wk)+'.':''}${nch?` ${nch} erreur${nch>1?'s':''}, surtout ${","${!fo.length&&!wk.length&&A.length<15?'<p class=\"few\">Encore trop peu d’actions pour dégager un point fort.</p>':''}${wk.length||nch?`<p class=\"w\">${wk.length?'À travailler : '+J(wk)+'. ':''}${nch?`${nch} erreur${nch>1?'s':''}${nch<3?'':', surtout '+")
rep("Relais:'au relais'}[mg]}.`:''}</p>`","Relais:'au relais'}[mg]}.`:''}</p>`")
rep("-.2,.6,.25,.35,'Zone grise : bon niveau club, 0,25 à 0,35.')","-.2,.6,.25,.35,T.Attaque.n&&T.Attaque.n<5?`Sur ${T.Attaque.n} attaque${T.Attaque.n>1?'s':''} seulement : trop peu pour comparer.`:'Zone grise : bon niveau club, 0,25 à 0,35.')")
rep("Efficacité d’attaque = (points − fautes) ÷ attaques.","Efficacité d’attaque = (points − erreurs) ÷ attaques.")
rep("$('ana').innerHTML=h}","$('ana').className='two2';$('ana').innerHTML='<div class=\"an1\">'+h.replace('<div class=\"block\"><h2>Par geste','</div><div class=\"an2\"><div class=\"block\"><h2>Par geste')+'</div>'}")
rep("function ana(){\n","function ana(){$('ana').className='';\n")
rep('.say p.w::before','.say p.few{padding:0;color:var(--mut)}.say p.few::before{display:none}.say p.w::before')
# ---------- données ----------
rep("const csvq=s=>String(s).replace(/[,\\r\\n]+/g,' ').trim()","const csvq=s=>String(s).replace(/[,;\\t\\r\\n]+/g,' ').trim()")
rep("['Match,Set,Score nous,Score eux,Ligne,Geste,Résultat,Erreur directe,Sauvetage,Temps,Joueur,Vidéo']","['Match,Set,Score nous,Score eux,Ligne,Geste,Résultat,Erreur directe,Sauvetage,Temps,Joueur,Vidéo'.replace(/,/g,'\\t')]")
rep("'Set '+a.v:'Match'].join(','))).join('\\n')}","'Set '+a.v:'Match'].join('\\t'))).join('\\n');$('rn').value=M().name;plList()}")
rep("const c=l.split(/[,;\\t]/).map(x=>x.trim())","const c=l.split(l.includes('\\t')?'\\t':/[,;]/).map(x=>x.trim())")
rep("+'. Choisis le joueur observé dans Saisie ou Vidéo.';","&&'Choisis le joueur observé dans Saisie ou Vidéo.';")
rep("let saveKo=false;\nfunction save(){","// date de dernière vraie modification d'un match, pour choisir la bonne version à l'import\nlet saveKo=false;const upG={};\nfunction save(){try{const m=M();if(m){const g=bkSig(m);if(upG[m.id]!==g){if(upG[m.id]!==undefined||!m.up)m.up=Date.now();upG[m.id]=g}}}catch(e){}\n ")
rep("ensurePl(m);cleanVs(m)});\n if(!S.matches.length)newMatch('Match 1')}","ensurePl(m);cleanVs(m);upG[m.id]=bkSig(m)});\n if(!S.matches.length)newMatch('Match 1')}")
i=h.index("$('backupout').onclick=()=>{");j=h.index("$('backupinbtn').onclick",i)
h=h[:i]+'''$('backupout').onclick=async()=>{const msg=t=>{$('backupmsg').textContent=t},nm='stats-morgan-sauvegarde-'+new Date().toISOString().slice(0,10)+'.json';msg('Préparation…');
 const f=new File([JSON.stringify({format:'stats-morgan-backup',version:2,exportedAt:new Date().toISOString(),data:S,extra:await bkExtra()},bkOut)],nm,{type:'application/json'});
 if(matchMedia('(pointer:coarse)').matches&&navigator.canShare&&navigator.canShare({files:[f]}))try{await navigator.share({files:[f]});msg('Sauvegarde envoyée. Garde ce fichier en lieu sûr.');return}catch(e){if(e&&e.name==='AbortError'){msg('Envoi annulé.');return}}
 const url=URL.createObjectURL(f),a=document.createElement('a');a.href=url;a.download=nm;document.body.appendChild(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(url),5000);msg('Sauvegarde téléchargée. Garde ce fichier en lieu sûr.')};
'''+h[j:]
rep("const r=new FileReader();r.onload=()=>{\n  try{\n   const p=JSON.parse(r.result),d=p&&p.data;","const r=new FileReader();r.onload=async()=>{\n  try{\n   const p=JSON.parse(r.result,bkIn),d=p&&p.data;")
i=h.index("   if(!confirm('Importer cette sauvegarde ?");j=h.index("  }catch(err){$('backupmsg')",i)
h=h[:i]+'''   const L=d.matches.map(m=>{const x={...m,id:+m.id,up:Number.isFinite(+m.up)?+m.up:0,actions:m.actions.map(a=>cleanAct(a,true)).filter(Boolean),sc:cleanSc(m.sc)};ensurePl(x);cleanVs(x);return x});
   if(AN)anSave();$('backupmsg').textContent='Import en cours…';const t=await bkMerge(L,p.extra&&typeof p.extra==='object'?p.extra:{});if(!S.matches.length)newMatch('Match 1');
   if(!S.matches.some(m=>m.id===S.cur))S.cur=S.matches[S.matches.length-1].id;S.matches.forEach(m=>upG[m.id]=bkSig(m));
   save();RAW=null;await rawMove();cs={set:1,us:0,th:0,line:'Avant',g:null,ch:false,sv:false};keepSet=null;ldSc();lcuts();ui();data();restoreVideoForMatch();
   $('backupmsg').textContent=t+'. Les vidéos sont à rechoisir sur cet appareil.';
'''+h[j:]
rep("trTx('readwrite',s=>s.delete('b:'+k)).catch(()=>{})}","['b:','w:'].forEach(x=>trTx('readwrite',s=>s.delete(x+k)).catch(()=>{}));trDel('a:'+k).catch(()=>{})}")
rep("save();ui();tab(1);restoreVideoForMatch()};","keepSet=null;HV=null;save();ui();tab(0);restoreVideoForMatch()};")
# ---------- analyse enregistrée au fur et à mesure ----------
rep(" return{\n  // x : échantillons ;"," return{cut:(a,b)=>[F,P,Tn,Sh].map(x=>x.slice(a,b)),put:(a,L)=>[F,P,Tn,Sh].forEach((x,i)=>{if(a<n)x.set(L[i].subarray(0,n-a),a)}),\n  // x : échantillons ;")
rep("function mkBall(H){const W=BW,N=W*H,st=new Int32Array(N),M=new Uint8Array(N),R=Math.ceil(H/10),hs=[],B=[],bg=new Float32Array(N);let n=0,l=-9;","function mkBall(H,o){const W=BW,N=W*H,st=new Int32Array(N),M=new Uint8Array(N),R=Math.ceil(H/10),hs=o?o.hs:[],B=o?Array.from(o.B):[],bg=new Float32Array(N);let n=o?o.n:0,l=o?o.l:-9,w0=0;")
rep("const feed=(t,g)=>{if(t<=l)return;if(!n){for(let i=0;i<N;i++)bg[i]=g[i]}l=t;n++;const u=n<60?2:.6,","const feed=(t,g)=>{if(!w0)bg.set(g);const u=w0++<60?2:.6;if(t<=l){if(o)for(let i=0;i<N;i++){const e=g[i]-bg[i];bg[i]+=e>u?u:e<-u?-u:e}return}l=t;n++;const ")
rep("return{H,feed,done:()=>({n,hs,B})}}","return{H,feed,len:()=>B.length,cut:a=>Float32Array.from(B.slice(a)),st:()=>({n,l,hs:JSON.parse(JSON.stringify(hs))}),done:()=>({n,hs,B})}}")
rep("async function startAn(){if(TR.on)","async function startAn(){if(TR.on)")
rep("if(AN){stopAn();$('pinfo').textContent=VS.segs.length?'Nouvelle analyse arrêtée. Les échanges déjà trouvés sont conservés.':'Analyse arrêtée avant la fin : aucun échange enregistré.';return}","if(AN){AQ=[];anSave();stopAn();$('pinfo').textContent=VS.segs.length?'Recherche en pause. Les échanges déjà trouvés sont gardés.':'Recherche en pause. Tu pourras reprendre ici.';return}")
rep("wh:mkWh(sr,d,rate),clk:null,bl:null,bt:-9};","wh:mkWh(sr,d,rate),clk:null,bl:null,bt:-9,key:VK(),size:vblob?vblob.size:0,from:0,sv:null};const me=AN,pt=await anLoad(me.key,me.size,d);if(AN!==me)return;if(pt){const p=pt.h;me.from=p.t;det.hits.push(...p.det[0]);det.rs.push(...p.det[1]);p.m.forEach((v,i)=>{if(i<me.m.length)me.m[i]=v});pt.L.forEach(c=>me.wh.put(c.q,c.w))}\nsetTimeout(trWarm,8000);")
rep("det.feed(ev,tc-(x.length-i)/sr*rate);acc=0;cnt=0}","if(tc>=AN.from)det.feed(ev,tc-(x.length-i)/sr*rate);acc=0;cnt=0}")
rep("AN.bl=mkBall(bh);","AN.bl=mkBall(bh,pt&&{...pt.h.ball,B:pt.B});AN.sv=pt?{t:pt.h.t,q:pt.L.reduce((a,c)=>Math.max(a,c.q+c.w[0].length),0),b:pt.B.length,n:pt.h.n}:{t:0,q:0,b:0,n:0};")
rep("vid.currentTime=0;vid.muted=false;vid.playbackRate=rate;","vid.currentTime=pt?Math.max(0,pt.h.t-3):0;vid.muted=false;vid.playbackRate=rate;")
rep("setProg(t/d);$('pinfo')","if(t-AN.sv.t>=40)anSave();setProg(t/d);const st2=$('steps').children[1];if(st2)st2.lastElementChild.textContent=Math.round(100*t/d)+' %';$('pinfo')")
rep("$('pgo').textContent='Arrêter l’analyse';","$('pgo').textContent='Arrêter la recherche';stepUi();")
rep("$('pgo').onclick=()=>{AQd=[];AQ=AN?[]:anTodo().slice(1);startAn()};$('pre').onclick=regroup;","$('pgo').onclick=()=>anGo();$('pre').onclick=async()=>{await rawGet();regroup()};")
rep("const raw=M().raw;if(!raw||!raw.h)","const raw=RAW&&RAW.k===VK()?RAW.v:null;if(!raw||!raw.h)")
rep("stopAn();M().raw=raw;save();if(bPath)","{const k=AN.key;trDel('a:'+k).catch(()=>{})}PT=null;stopAn();M().vd=raw.d;rawSet(VK(),raw).catch(()=>{});save();if(bPath)")
rep("if(AN){stopAn();$('pinfo').textContent='Analyse arrêtée : le match a changé.'}else","if(AN){anSave();stopAn();$('pinfo').textContent='Recherche en pause : le match a changé.'}else")
rep("disarm();const token=++videoLoadToken;","disarm();RAW=null;rawGet().then(()=>ptLoad());const token=++videoLoadToken;")
rep("if(F.length>5)toast('5 vidéos au maximum');F=vOrder(F.slice(0,5));if(AN)stopAn();","if(F.length>5)toast('5 vidéos au maximum');F=vOrder(F.slice(0,5));if(AN){anSave();stopAn()}")
rep("const PF=['cuts','raw','rv','cutsValidated','cutsEdited','vf']","const PF=['cuts','raw','rv','cutsValidated','cutsEdited','vf','vd']")
# ---------- revue repérée par le temps ----------
rep("let i=m.rv&&m.rv.i||0;","let i=rvIdx();")
rep("m.rv={i,H:m.rv&&m.rv.H||[]};rvKeep();","m.rv={i,at:VS.segs[i]?+VS.segs[i].s.toFixed(1):1e9,H:m.rv&&m.rv.H||[]};rvKeep();")
rep("const rvSig=()=>{const m=M();return[m.actions.length,VS.segs.length,","const rvSig=()=>{const m=M();return[m.actions.length,VS.segs.length,Math.round(VS.segs.reduce((a,s)=>a+s.s,0)),")
rep("ri=M().rv&&M().rv.i||0;","ri=rvIdx();")
rep("(TR.res||M().rv&&(M().rv.i||(M().rv.H||[]).length))","(TR.res||M().rv&&(rvIdx()||(M().rv.H||[]).length))")
rep("function rvUi(){if(!RV)return;const s=RV.st,","function rvUi(){if(!RV)return;$('rv').dataset.st=RV.st;const s=RV.st,")
rep("pense à les effacer dans Saisie pour éviter les doublons","pense à les supprimer dans Saisie pour éviter les doublons");rep("tu peux d’abord les effacer dans Saisie","tu peux d’abord les supprimer dans Saisie, en touchant chaque action")
# la revue gère ses propres boutons : pas de double enregistrement (action fantôme de la v29)
rep("document.body.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;const d=b.dataset;","document.body.addEventListener('click',e=>{const b=e.target.closest('button');if(!b||RV||ED)return;const d=b.dataset;")
# ---------- démarrage ----------
a="// ===== Revue des actions";assert h.count(a)==1
h=h.replace("load();S.cur=M().id;ldSc();",open('/home/claude/new30.js').read()+"load();S.cur=M().id;ldSc();")
rep("restoreVideoForMatch();checkHash();\n","restoreVideoForMatch();rawMove();checkHash();\n")
rep('Version 29','Version 30')
open(p,'w',encoding='utf-8').write(h)
s=re.search(r'<script>(.*)</script>',h,re.S).group(1);open('/home/claude/app30.js','w').write(s)
ids=re.findall(r'\bid=\\?"([^"\\$]+)"',re.sub(r'<script>.*</script>','',h,flags=re.S));print('doublons',[x for x in set(ids) if ids.count(x)>1]);allid=set(re.findall(r'id=\\?"([^"\\]+)',h));print('manquants',sorted(set(re.findall(r"\$\('(\w+)'\)",s))-allid))
