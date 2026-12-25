import subprocess,sys,json
from PIL import Image,ImageDraw
J=sys.argv.pop(1);V='/mnt/user-data/outputs/CCV_Mongermont_set%s.mp4'%sys.argv.pop(1)
import subprocess as s
W,H=map(int,s.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=width,height','-of','csv=p=0',V],capture_output=True,text=True).stdout.strip().strip(',').split(',')[:2])
o=json.load(open(J));K=1280/W;Y=o['p']['Y'] or 0;pts=[p for r in o['p']['r'] for p in r['P']]
def strip(ts,out,n=8,fps=8,d0=-.5,size=230):
    S=Image.new('RGB',(n*size,len(ts)*size))
    for i,t in enumerate(ts):
        b=min(pts,key=lambda p:abs(p[0]-t));cx=(b[1]+b[3])/2/K;cy=((b[2]+b[4])/2+Y)/K;h=(b[4]-b[2])/K;w=h*1.15;cy-=h*.35
        r=s.run(['ffmpeg','-v','error','-ss',str(t+d0),'-i',V,'-frames:v',str(n),'-vf',f'fps={fps}','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
        for j in range(len(r)//(W*H*3)):
            c=Image.frombytes('RGB',(W,H),r[j*W*H*3:(j+1)*W*H*3]).crop((int(cx-w),int(cy-w),int(cx+w),int(cy+w))).resize((size-2,size-2),Image.LANCZOS)
            if j==0:ImageDraw.Draw(c).text((4,4),str(t),fill='yellow')
            S.paste(c,(j*size,i*size))
    S.save(out,quality=88)
if __name__=='__main__':strip([float(x) for x in sys.argv[2:]],sys.argv[1])
