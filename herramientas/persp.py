from rend import *
def merged():
    A,CA=load(DOCS+'SKP_SITIO.dae'); B,CB=load(DOCS+'SKP_SITIO (1).dae')
    def orange(T,C):
        m=(C[:,0]>.6)&(C[:,1]>.25)&(C[:,1]<.65)&(C[:,2]<.35)
        P=T[m].reshape(-1,3); return P.min(0),P.max(0)
    a=orange(A,CA); b=orange(B,CB); off=a[0]-b[0]
    print('isla A',a[0].round(2),a[1].round(2),'tam B',(b[1]-b[0]).round(2),'offset',off.round(3))
    return np.concatenate([A,B+off]),np.concatenate([CA,CB])
def persp(T,C,eye,target,fov=75,W=2400,H=1350,out='v.png'):
    SS=2;w,h=W*SS,H*SS; eye=np.array(eye,float)
    d=np.array(target,float)-eye; d/=np.linalg.norm(d)
    r=np.cross(d,(0,0,1)); r/=np.linalg.norm(r); u=np.cross(r,d)
    k=C[:,3]>.5; T=T[k]; C=C[k]
    n=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]); n/=np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-12)
    n[((T[:,0]-eye)*n).sum(1)>0]*=-1
    V=(T-eye)@np.stack([r,u,d],1)
    f=(w/2)/np.tan(np.radians(fov)/2)
    Z=np.zeros((h,w)); ID=np.zeros((h,w,3)); col=np.ones((h,w,3))*np.array([242,241,237])/255
    L=np.array([.35,.25,.9]); L/=np.linalg.norm(L); near=.05
    for v,nn,c in zip(V,n,C):
        poly=[]
        for i in range(3):
            a,b=v[i],v[(i+1)%3]
            if a[2]>=near: poly.append(a)
            if (a[2]>=near)!=(b[2]>=near): poly.append(a+(b-a)*(near-a[2])/(b[2]-a[2]))
        if len(poly)<3: continue
        p=np.array(poly); iz=1/p[:,2]
        sx=w/2+f*p[:,0]*iz; sy=h/2-f*p[:,1]*iz
        neutral=(c[:3].max()-c[:3].min())<=.15 and c[:3].max()>=.5
        base=np.maximum(c[:3],.82) if neutral else c[:3]
        shade=np.clip(base*(.66+.2*max(nn@L,0)+.14*abs(nn@d)),0,1)
        for j in range(1,len(p)-1):
            q=[0,j,j+1]; X3=sx[q];Y3=sy[q];I3=iz[q]
            x0=max(int(np.floor(X3.min())),0);x1=min(int(np.ceil(X3.max())),w-1)
            y0=max(int(np.floor(Y3.min())),0);y1=min(int(np.ceil(Y3.max())),h-1)
            den=(Y3[1]-Y3[2])*(X3[0]-X3[2])+(X3[2]-X3[1])*(Y3[0]-Y3[2])
            if x1<x0 or y1<y0 or abs(den)<1e-9: continue
            X,Y=np.meshgrid(np.arange(x0,x1+1)+.5,np.arange(y0,y1+1)+.5)
            l0=((Y3[1]-Y3[2])*(X-X3[2])+(X3[2]-X3[1])*(Y-Y3[2]))/den
            l1=((Y3[2]-Y3[0])*(X-X3[2])+(X3[0]-X3[2])*(Y-Y3[2]))/den
            l2=1-l0-l1
            z=l0*I3[0]+l1*I3[1]+l2*I3[2]
            sl=(slice(y0,y1+1),slice(x0,x1+1))
            ok=(l0>=-1e-6)&(l1>=-1e-6)&(l2>=-1e-6)&(z>Z[sl]*(1+2e-4))
            Z[sl][ok]=z[ok];ID[sl][ok]=nn;col[sl][ok]=shade
    edge=np.zeros((h,w),bool)
    for ax in (0,1):
        edge|=np.abs(ID-np.roll(ID,1,ax)).sum(-1)>.25
        edge|=np.abs(np.roll(Z,1,ax)+np.roll(Z,-1,ax)-2*Z)>.004*np.maximum(Z,.05)
    col[edge]=.16
    Image.fromarray((col*255).astype(np.uint8)).resize((W,H),Image.LANCZOS).save(out)
    print(out)
