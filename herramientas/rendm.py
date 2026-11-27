import xml.etree.ElementTree as E, numpy as np, sys
from PIL import Image
DOCS='../modelo/'
def load(path):
    r=E.parse(path).getroot(); N='{'+r.tag[1:].split('}')[0]+'}'
    ids={e.get('id'):e for e in r.iter() if e.get('id')}
    imgs={e.get('id'):e.findtext(N+'init_from') for e in r.iter(N+'image')}
    def color(mid):
        m=ids[mid]; fx=ids[m.find(N+'instance_effect').get('url')[1:]]
        d=fx.find('.//'+N+'diffuse'); c=np.array([.85,.85,.85]); a=1.0
        if d is not None:
            col=d.find(N+'color'); tx=d.find(N+'texture')
            if col is not None: c=np.array(col.text.split()[:3],float)
            elif tx is not None:
                from urllib.parse import unquote
                par={p.get('sid'):p for p in fx.iter(N+'newparam')}
                surf=par[tx.get('texture')].findtext('.//'+N+'source'); img=par[surf].findtext('.//'+N+'init_from')
                c=np.array(Image.open(DOCS+unquote(imgs[img])).convert('RGB').resize((1,1),Image.BOX).getpixel((0,0)))/255
        t=fx.find('.//'+N+'transparency/'+N+'float')
        if t is not None: a=float(t.text)
        if 'glass' in (m.get('name') or ''): a=.3
        return c,a
    cache={}
    def geom(gid):
        if gid in cache: return cache[gid]
        mesh=ids[gid].find(N+'mesh'); out=[]
        def src(i):
            e=ids[i]
            if e.tag==N+'vertices': e=ids[e.find(N+"input[@semantic='POSITION']").get('source')[1:]]
            return np.array(e.find(N+'float_array').text.split(),float).reshape(-1,3)
        for t in mesh.findall(N+'triangles'):
            inp=t.findall(N+'input'); step=1+max(int(i.get('offset')) for i in inp)
            v=[i for i in inp if i.get('semantic')=='VERTEX'][0]
            idx=np.array(t.findtext(N+'p').split(),int).reshape(-1,step)[:,int(v.get('offset'))]
            out.append((t.get('material'),src(v.get('source')[1:])[idx].reshape(-1,3,3)))
        cache[gid]=out; return out
    tris=[];cols=[]
    def walk(n,M,binds):
        for ch in n:
            tag=ch.tag[len(N):]
            if tag=='matrix': M=M@np.array(ch.text.split(),float).reshape(4,4)
            elif tag in('translate','rotate','scale'): raise SystemExit('transform '+tag)
        for ch in n:
            tag=ch.tag[len(N):]
            if tag=='node': walk(ch,M,binds)
            elif tag=='instance_node': walk(ids[ch.get('url')[1:]],M,binds)
            elif tag=='instance_geometry':
                b={i.get('symbol'):i.get('target')[1:] for i in ch.iter(N+'instance_material')}
                for sym,T in geom(ch.get('url')[1:]):
                    c,a=color(b[sym]) if sym in b else (np.array([.9,.9,.9]),1)
                    tris.append(T@M[:3,:3].T+M[:3,3]); cols.append(np.tile(np.r_[c,a],(len(T),1)))
    walk(r.find('.//'+N+'visual_scene'),np.eye(4),{})
    return np.concatenate(tris)*0.0254, np.concatenate(cols)

def render(T,C,d,up,W=2000,cut=None,out='x.png',pad=.05):
    """d: view direction; cut=(axis,value,sign): keep sign*(p-value)>=0"""
    d=np.array(d,float);d/=np.linalg.norm(d); right=np.cross(d,up);right/=np.linalg.norm(right); u=np.cross(right,d)
    keep=C[:,3]>.5; T=T[keep];C=C[keep]; segs=[]
    if cut:
        ax,val,sg=cut; nt=[];nc=[]
        for t,c in zip(T,C):
            s=sg*(t[:,ax]-val)
            if (s>=0).all(): nt.append(t);nc.append(c);continue
            if (s<0).all(): continue
            poly=[];hit=[]
            for i in range(3):
                j=(i+1)%3
                if s[i]>=0: poly.append(t[i])
                if (s[i]>=0)!=(s[j]>=0):
                    p=t[i]+(t[j]-t[i])*(s[i]/(s[i]-s[j]));poly.append(p);hit.append(p)
            for k in range(1,len(poly)-1): nt.append(np.array([poly[0],poly[k],poly[k+1]]));nc.append(c)
            if len(hit)==2: segs.append(hit)
        T=np.array(nt);C=np.array(nc)
    P=np.stack([T@right,-(T@u),T@d],-1)
    lo=P[...,:2].reshape(-1,2).min(0);hi=P[...,:2].reshape(-1,2).max(0)
    SS=2; w=W*SS; m=int(w*pad); k=(w-2*m)/(hi[0]-lo[0]); h=int((hi[1]-lo[1])*k)+2*m
    P[...,:2]=(P[...,:2]-lo)*k+m
    Z=np.full((h,w),np.inf);ID=np.zeros((h,w,3));col=np.ones((h,w,3))*np.array([242,241,237])/255
    nrm=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]); ln=np.linalg.norm(nrm,axis=1,keepdims=True); nrm=nrm/np.maximum(ln,1e-12)
    nrm[(nrm@d)>0]*=-1
    L=-d+u*.7+right*.35; L/=np.linalg.norm(L)
    for p,n,c in zip(P,nrm,C):
        x0,y0=np.floor(p[:,:2].min(0)).astype(int);x1,y1=np.ceil(p[:,:2].max(0)).astype(int)
        x0=max(x0,0);y0=max(y0,0);x1=min(x1,w-1);y1=min(y1,h-1)
        a,b,cc=p
        den=(b[1]-cc[1])*(a[0]-cc[0])+(cc[0]-b[0])*(a[1]-cc[1])
        if abs(den)<1e-9 or x1<x0 or y1<y0: continue
        X,Y=np.meshgrid(np.arange(x0,x1+1)+.5,np.arange(y0,y1+1)+.5)
        l0=((b[1]-cc[1])*(X-cc[0])+(cc[0]-b[0])*(Y-cc[1]))/den
        l1=((cc[1]-a[1])*(X-cc[0])+(a[0]-cc[0])*(Y-cc[1]))/den
        l2=1-l0-l1
        z=l0*a[2]+l1*b[2]+l2*cc[2]
        sl=(slice(y0,y1+1),slice(x0,x1+1))
        ok=(l0>=-1e-6)&(l1>=-1e-6)&(l2>=-1e-6)&(z<Z[sl])
        if not ok.any(): continue
        Z[sl][ok]=z[ok]; ID[sl][ok]=n
        base=c[:3] if (c[:3].max()-c[:3].min())>.15 or c[:3].max()<.5 else np.maximum(c[:3],.82)
        col[sl][ok]=np.clip(base*(.72+.3*max(n@L,0)),0,1)
    # lineas: cambios de normal o saltos de profundidad
    fin=np.isfinite(Z); Zf=np.where(fin,Z,1e4)
    edge=np.zeros((h,w),bool)
    for ax in (0,1):
        dn=np.abs(ID-np.roll(ID,1,ax)).sum(-1)>.25
        d2=np.abs(np.roll(Zf,1,ax)+np.roll(Zf,-1,ax)-2*Zf)>.025
        edge|=dn|d2
    edge|=np.roll(edge,1,1)&False
    col[edge]=np.array([.13,.13,.13])
    img=Image.fromarray((col*255).astype(np.uint8))
    if segs:
        from PIL import ImageDraw
        dr=ImageDraw.Draw(img)
        S=np.array(segs); q=(np.stack([S@right,-(S@u)],-1)-lo)*k+m
        for s in q: dr.line([tuple(s[0]),tuple(s[1])],fill=(16,16,16),width=8)
    img.resize((W,h//SS),Image.LANCZOS).save(out,quality=90)
    print(out,(W,h//SS))
    return lambda p: tuple(((np.array([p@right,-(p@u)])-lo)*k+m)/SS)
