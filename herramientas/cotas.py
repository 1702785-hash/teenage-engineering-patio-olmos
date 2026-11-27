from rendm import *
from PIL import ImageDraw, ImageFont
A,CA=load(DOCS+'SKP_SITIO.dae'); B,CB=load(DOCS+'SKP_SITIO (1).dae'); B=B+np.array([28.47,7.92,0])
furn=~((CB[:,0]>.6)&(CB[:,1]>.25)&(CB[:,1]<.65)&(CB[:,2]<.35))
T=np.concatenate([A,B[furn]]); C=np.concatenate([CA,CB[furn]])
F=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',28); H=ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf',44)
M=230; INK=(20,20,20); OR=(200,75,10)
def sheet(title,d,up,cut,dims,levels,labels,name):
    P=render(T,C,d,up,W=2400,cut=cut,out='tmp.png',pad=.02)
    im=Image.open('tmp.png').convert('RGB')
    s=Image.new('RGB',(im.width+2*M,im.height+2*M+90),(242,241,237)); s.paste(im,(M,M)); g=ImageDraw.Draw(s)
    pt=lambda p: np.array(P(np.array(p,float)))+M
    def text(xy,t,font=F,fill=INK,rot=0):
        b=font.getbbox(t); t_=Image.new('RGBA',(b[2]+8,b[3]+8),(242,241,237,235)); ImageDraw.Draw(t_).text((4,2),t,font=font,fill=fill)
        if rot: t_=t_.rotate(rot,expand=True)
        s.paste(t_,(int(xy[0]-t_.width/2),int(xy[1]-t_.height/2)),t_)
    # dims: (p1,p2,'h'|'v',posicion de la linea en px)
    for p1,p2,o,pos in dims:
        a=pt(p1);b=pt(p2); val=np.linalg.norm(np.array(p2,float)-np.array(p1,float))
        i=1 if o=='h' else 0
        line=pos if pos>=0 else (s.height if i==1 else s.width)+pos
        a2=a.copy();b2=b.copy();a2[i]=b2[i]=line
        for q,q2 in ((a,a2),(b,b2)):
            g.line([tuple(q),tuple(q2)],fill=(170,170,165),width=1)
            g.line([(q2[0]-9,q2[1]+9),(q2[0]+9,q2[1]-9)],fill=OR,width=4)
        g.line([tuple(a2),tuple(b2)],fill=OR,width=2)
        mid=(a2+b2)/2
        text((mid[0],mid[1]-20) if o=='h' else (mid[0]-20,mid[1]),f'{val:.2f}'.replace('.',','),rot=0 if o=='h' else 90)
    for p,t in levels+labels: text(pt(p),t)
    text((s.width/2,40),title,H)
    text((s.width/2,s.height-45),'Teenage Engineering · Proyecto académico · Medidas en metros tomadas del modelo Collada. Sin escala de impresión: verificar en SketchUp.')
    s.save(name+'.png'); return s
os_=__import__('os'); os_.makedirs('acotados',exist_ok=True)
z=1.8
p=sheet('PLANTA (corte a 1,80 m)',(0,0,-1),(0,1,0),(2,z,-1),[
 ((.08,5.96,0),(15.89,5.96,0),'h',125),
 ((.73,5.56,0),(4.33,5.56,0),'h',180),((4.33,5.56,0),(4.48,5.56,0),'h',180),((4.48,5.56,0),(14.12,5.56,0),'h',180),((14.12,5.56,0),(15.89,5.96,0)[:1]+(5.56,0),'h',180),
 ((9.01,1.46,0),(11.07,1.46,0),'h',-190),((11.07,1.46,0),(12.53,1.46,0),'h',-190),((4.48,1.46,0),(9.01,1.46,0),'h',-190),((12.53,1.46,0),(14.12,1.46,0),'h',-190),
 ((.73,3.22,0),(.73,5.56,0),'v',150),((14.12,1.46,0),(14.12,5.71,0),'v',-70),((14.12,1.61,0),(14.12,5.56,0),'v',-150),
 ((8.7,1.87,0),(8.7,5.29,0),'v',None) if False else ((4.48,1.61,0),(4.48,5.56,0),'v',80)],
 [],[((2.5,4.0,0),'Recinto de prueba'),((13.3,3.6,0),'±0,00'),((11.8,3.6,0),'+0,19'),((10.1,4.9,0),'+0,34'),((6.9,4.7,0),'+0,49'),
 ((10.04,3.6,0),'Isla 2,06 × 1,20'),((6.08,3.6,0),'0,80×1,63'),((7.75,3.6,0),'0,80×1,63')],'acotados/01_planta')
y=3.6
c=sheet('CORTE LONGITUDINAL',(0,1,0),(0,0,1),(1,y,1),[
 ((.08,y,3.95),(15.89,y,3.95),'h',125),
 ((4.48,y,3.95),(14.12,y,3.95),'h',180),((.73,y,3.95),(4.33,y,3.95),'h',180),
 ((4.48,y,-.4),(9.01,y,-.4),'h',-170),((9.01,y,-.4),(11.07,y,-.4),'h',-170),((11.07,y,-.4),(12.53,y,-.4),'h',-170),((12.53,y,-.4),(14.12,y,-.4),'h',-170),
 ((.08,y,-.4),(.08,y,0),'v',150),((.08,y,0),(.08,y,3.8),'v',150),((.08,y,3.8),(.08,y,3.95),'v',90),((.08,y,-.4),(.08,y,3.95),'v',50),
 ((15.89,y,0),(15.89,y,2.67),'v',-110)],
 [((13.4,y,.12),'±0,00'),((11.8,y,.31),'+0,19'),((10.0,y,.14),'+0,34'),((6.7,y,.64),'+0,49'),((10.0,y,1.5),'Isla h 0,95')],[],'acotados/02_corte_longitudinal')
x=10.0
t=sheet('CORTE TRANSVERSAL (por la isla)',(-1,0,0),(0,0,1),(0,x,-1),[
 ((x,1.46,3.95),(x,5.96,3.95),'h',125),((x,1.61,3.95),(x,5.56,3.95),'h',180),
 ((x,2.99,-.4),(x,4.19,-.4),'h',-170),
 ((x,1.46,0),(x,1.46,3.8),'v',150),((x,1.46,.34),(x,1.46,3.8),'v',80),
 ((x,5.96,.34),(x,5.96,1.29),'v',-100)],
 [((x,2.2,.55),'+0,34')],[],'acotados/03_corte_transversal')
p.save('acotados/planos_acotados.pdf',save_all=True,append_images=[c,t],resolution=200)
