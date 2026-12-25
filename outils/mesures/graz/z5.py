import cv2,json,sys,numpy as np
o=json.load(open(sys.argv[1]));T=[float(x) for x in sys.argv[3:]];V=cv2.VideoCapture('v/arb5.avi');Y=o['p']['Y'];P=[p for r in o['p']['r'] for p in r['P']];R=[]
for t in T:
    b=min(P,key=lambda p:abs(p[0]-t));cx,cy=(b[1]+b[3])/2*1.5,((b[2]+b[4])/2+Y)*1.5;h=(b[4]-b[2])*1.5;w=h*1.1;cy-=h*.35;row=[]
    for d in (-.4,-.24,-.12,0,.12,.24,.4):
        V.set(1,int((t+d)*25));ok,g=V.read();g=cv2.copyMakeBorder(g,400,400,400,400,0);c=cv2.resize(g[int(cy-w)+400:int(cy+w)+400,int(cx-w)+400:int(cx+w)+400],(215,215))
        if d==-.4:cv2.putText(c,str(t),(4,16),0,.5,(0,255,255),1)
        row.append(c)
    R.append(np.hstack(row))
cv2.imwrite(sys.argv[2],np.vstack(R),[1,85])
