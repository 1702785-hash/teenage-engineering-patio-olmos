from rend import *
B,C=load(DOCS+'SKP_SITIO (1).dae'); B=B+np.array([28.47,7.92,0])
def clip(T,C,ax,val,sg):
    nt=[];nc=[]
    for t,c in zip(T,C):
        s=sg*(t[:,ax]-val); poly=[]
        for i in range(3):
            j=(i+1)%3
            if s[i]>=0: poly.append(t[i])
            if (s[i]>=0)!=(s[j]>=0): poly.append(t[i]+(t[j]-t[i])*(s[i]/(s[i]-s[j])))
        for k in range(1,len(poly)-1): nt.append([poly[0],poly[k],poly[k+1]]);nc.append(c)
    return np.array(nt),np.array(nc)
for ax,val,sg in [(0,2.05,1),(0,4.5,-1),(1,3.5,1),(1,5.6,-1),(2,0.0,1),(2,2.31,-1)]: B,C=clip(B,C,ax,val,sg)
render(B,C,(.3,1,-.8),(0,0,1),W=1920,out='vistas/05_deep_testing.png',pad=.12)
