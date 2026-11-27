import numpy as np, json, os
src=open('rend.py').read()
# desempate estable entre caras coplanares, lineas legibles al imprimir y devolver la extension
src=src.replace("&(z<Z[sl])","&(z<Z[sl]-2e-4)")
src=src.replace("col[edge]=np.array([.13,.13,.13])","edge|=np.roll(edge,1,0)|np.roll(edge,1,1)\n    col[edge]=np.array([.2,.2,.2])")
src=src.replace("print(out,(W,h//SS))","print(out,(W,h//SS),flush=True)\n    return [float(v) for v in lo],[float(v) for v in hi]")
exec(src)
A,CA=load(DOCS+'SKP_SITIO.dae'); B,CB=load(DOCS+'SKP_SITIO (1).dae'); B=B+np.array([28.47,7.92,0])
furn=~((CB[:,0]>.6)&(CB[:,1]>.25)&(CB[:,1]<.65)&(CB[:,2]<.35))
T=np.concatenate([A,B[furn]]); C=np.concatenate([CA,CB[furn]])
def clip(T,C,ax,val,sg):
    s=sg*(T[:,:,ax]-val); inside=(s>=0).all(1); cross=(~inside)&(s>=0).any(1)
    nt=[];nc=[]
    for t,c,d in zip(T[cross],C[cross],s[cross]):
        poly=[]
        for i in range(3):
            j=(i+1)%3
            if d[i]>=0: poly.append(t[i])
            if (d[i]>=0)!=(d[j]>=0): poly.append(t[i]+(t[j]-t[i])*(d[i]/(d[i]-d[j])))
        for k in range(1,len(poly)-1): nt.append([poly[0],poly[k],poly[k+1]]);nc.append(c)
    if not nt: return T[inside],C[inside]
    return np.concatenate([T[inside],np.array(nt)]),np.concatenate([C[inside],np.array(nc)])
T,C=clip(T,C,0,14.45,-1)
PPM=236.22   # 300 dpi a escala 1:50
os.makedirs('esc',exist_ok=True); meta={}
def view(name,T,C,d,up,cut=None,ppm=PPM):
    d_=np.array(d,float)/np.linalg.norm(d); r=np.cross(d_,up); r=r/np.linalg.norm(r); u=np.cross(r,d_)
    P=T[C[:,3]>.5].reshape(-1,3)
    if cut: P=P[cut[2]*(P[:,cut[0]]-cut[1])>=-1e-6]
    W=int(round((np.ptp(P@r))*ppm))
    lo,hi=render(T,C,d,up,W=W,cut=cut,out=f'esc/{name}.png',pad=0)
    meta[name]=dict(lo=lo,hi=hi,r=r.tolist(),u=u.tolist())
    json.dump(meta,open('esc/meta.json','w'))
view('planta',T,C,(0,0,-1),(0,1,0),cut=(2,1.8,-1))
view('corteBB',T,C,(0,1,0),(0,0,1),cut=(1,3.6,1))
view('corteAA',T,C,(0,-1,0),(0,0,1),cut=(1,3.6,-1))
view('corteCC',T,C,(-1,0,0),(0,0,1),cut=(0,10.0,-1))
view('fachada',T,C,(-1,0,0),(0,0,1))
Tc,Cc=clip(A,CA,2,3.75,-1); Tc,Cc=clip(Tc,Cc,0,14.45,-1)
view('techos',Tc,Cc,(0,0,1),(0,1,0),cut=(2,2.6,1))
view('axo',T,C,(-1,1,-1.15),(0,0,1),cut=(2,2.9,-1),ppm=230)
print('listo')
