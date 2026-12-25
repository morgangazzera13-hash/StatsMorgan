src=open('/home/claude/patch34.py').read()
exec(src.replace("'/home/claude/v34/')\"\"\")","'/home/claude/v35/')\"\"\")").replace('\'"stats-morgan-v34"\'','\'"stats-morgan-v35"\'').replace("'/home/claude/app34.js'","'/home/claude/app35.js'").replace("startswith('/home/claude/v34/')\"","startswith('/home/claude/v35/')\"").replace("/home/claude/v34/","/home/claude/v35/"))
h=open(p,encoding='utf-8').read()
i=h.index("async function tcScan(){");j=h.index("const tcOn=()=>TC&&",i)
h=h[:i]+open('/home/claude/scan35.js').read()+h[j:]
a="const tcCv=document.createElement('canvas')";assert h.count(a)==1
h=h.replace(a,open('/home/claude/new35.js').read()+a)
rep('Version 34','Version 35')
# une recherche faite avant la v35 est à refaire, sauf si la validation est commencée
rep("TC=c&&c.L?{k:id,v:c}:null;","TC=c&&c.L&&(c.v>1||(M().va&&M().va.D||[]).length)?{k:id,v:c}:null;")
open(p,'w',encoding='utf-8').write(h)
s=re.search(r'<script>(.*)</script>',h,re.S).group(1);open('/home/claude/app35.js','w').write(s)
w=open('/home/claude/v35/sw.js').read();assert w.count('posture\\.onnx)$/')==1;w=w.replace('posture\\.onnx)$/','posture\\.onnx|ballon\\.onnx|ballon\\.js)$/').replace('(20 Mo)','(21 Mo)');open('/home/claude/v35/sw.js','w').write(w)
import glob
shutil.copy('/home/claude/ballon256.onnx','/home/claude/v35/ballon.onnx');shutil.copy('/home/claude/ballon.js','/home/claude/v35/ballon.js')
