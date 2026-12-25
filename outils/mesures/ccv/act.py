# bandes d'images autour de chaque action proposée
import json,subprocess,sys,numpy as np
from PIL import Image,ImageDraw
o=json.load(open(sys.argv[1]));L=o['c']['L'];print(L[0]);R=o['p']['r'];V='/mnt/user-data/outputs/CCV_Mongermont_set%s.mp4'%sys.argv[2]
W,H=640,360;K=1280/W
def fr(t0,n,fps):
    b=subprocess.run(['ffmpeg','-v','error','-ss',str(t0),'-i',V,'-frames:v',str(n),'-vf',f'fps={fps},scale={W}:{H}','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    return [Image.frombytes('RGB',(W,H),b[i*W*H*3:(i+1)*W*H*3]) for i in range(len(b)//(W*H*3))]
Y=o['p']['Y'] or 0
def box(t):
    best=None
    for r in R:
        for p in r['P']:
            if best is None or abs(p[0]-t)<abs(best[0]-t):best=p
    return best
rows=[]
for a in [x for x in L if len(sys.argv)<5 or str(x['t']) in sys.argv[4].split(',')]:
    F=fr(a['t']-.8,9,6);b=box(a['t']);cx=(b[1]+b[3])/2/K;cy=((b[2]+b[4])/2+Y)/K;h=max(50,(b[4]-b[2])/K);w=h*1.6
    row=Image.new('RGB',(9*200,200))
    for i,f in enumerate(F):
        c=f.crop((int(cx-w),int(cy-w),int(cx+w),int(cy+w))).resize((198,198));d=ImageDraw.Draw(c)
        if i==0:d.text((3,3),f"{a['t']} {a['g']} {a['p']}",fill='yellow')
        q=box(a['t']-.8+i/6)
        if abs(q[0]-(a['t']-.8+i/6))<.2:
            s=198/(2*w);d.rectangle([(q[1]/K-cx+w)*s,((q[2]+Y)/K-cy+w)*s,(q[3]/K-cx+w)*s,((q[4]+Y)/K-cy+w)*s],outline='cyan')
        row.paste(c,(i*200,0))
    rows.append(row)
for k in range(0,len(rows),8):
    S=Image.new('RGB',(1800,200*len(rows[k:k+8])))
    for i,r in enumerate(rows[k:k+8]):S.paste(r,(0,200*i))
    S.save(f'{sys.argv[3]}{k//8}.jpg',quality=88)
