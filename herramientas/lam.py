import pymupdf, io, os
from PIL import Image
DL='../fuentes-lamina/'; OUT='../'
G=pymupdf.open(DL+'SOIV - ENTREGA FINAL. Quetglas Fernandez y Fernandez.pdf')
T=pymupdf.open(DL+'SOIV - Panel Editable  0.60 X 1.20 m.pdf')
W,H=G[2].rect.width,G[2].rect.height; K=W/950
doc=pymupdf.open(); P=doc.new_page(width=W,height=H)
def R(x0,y0,x1,y1): return pymupdf.Rect(x0*K,y0*K,x1*K,y1*K)
def col(h): return tuple(int(h[i:i+2],16)/255 for i in (0,2,4))
INK=col('161616');PAPER=col('f2f1ed');OR=col('ff6828');GR=col('777770');WH=(1,1,1);OL=col('6e8230');LG=col('c9c9c1')
BLUE=col('1f6fd1');GREEN=col('2f9e57')
F={'b':'C:/Windows/Fonts/arialbd.ttf','r':'C:/Windows/Fonts/arial.ttf','m':'C:/Windows/Fonts/consola.ttf'}
for n,f in F.items(): P.insert_font(fontname='F'+n,fontfile=f)
FO={n:pymupdf.Font(fontfile=f) for n,f in F.items()}
def box(r,fill=None,color=None,w=.8,rad=None):
    P.draw_rect(R(*r),color=color,fill=fill,width=w*K if color else 0,radius=rad)
def line(a,b,c=INK,w=.8): P.draw_line(pymupdf.Point(a[0]*K,a[1]*K),pymupdf.Point(b[0]*K,b[1]*K),color=c,width=w*K)
def dot(x,y,rr,c,edge=None): P.draw_circle(pymupdf.Point(x*K,y*K),rr*K,color=edge,fill=c,width=.6*K if edge else 0)
def text(x,y,s,size,f='r',c=INK): P.insert_text(pymupdf.Point(x*K,y*K),s,fontname='F'+f,fontsize=size*K,color=c)
def para(r,s,size,f='r',c=INK,lh=1.28):
    left=P.insert_textbox(R(*r),s,fontname='F'+f,fontsize=size*K,color=c,lineheight=lh)
    if left<0: print('NO ENTRA',s[:40],left)
def img(r,name,crop=None,mode='fill'):
    im=Image.open('lam_img/'+name).convert('RGBA'); bg=Image.new('RGBA',im.size,'white'); bg.alpha_composite(im); im=bg.convert('RGB')
    if crop: im=im.crop((int(crop[0]*im.width),int(crop[1]*im.height),int(crop[2]*im.width),int(crop[3]*im.height)))
    rw,rh=r[2]-r[0],r[3]-r[1]
    if mode=='fill':
        if im.width/im.height>rw/rh: w=int(im.height*rw/rh); x=(im.width-w)//2; im=im.crop((x,0,x+w,im.height))
        else: h=int(im.width*rh/rw); y=(im.height-h)//2; im=im.crop((0,y,im.width,y+h))
    b=io.BytesIO(); im.save(b,'JPEG',quality=92); P.insert_image(R(*r),stream=b.getvalue(),keep_proportion=True)
def section(y,num,title):
    box((18,y,52,y+17),fill=OR,rad=.3); text(25,y+12.5,num,11,'m',INK)
    text(60,y+13.5,title,16,'b')
    x=60+FO['b'].text_length(title,16)+12
    line((x,y+9),(884,y+9),LG)
    for i,c in enumerate((BLUE,GREEN,WH,OR)): dot(896+i*12,y+9,4.6,c,INK)
def head(x,y,s): text(x,y,s,11.5,'b'); line((x,y+5),(x+22,y+5),OR,2.2)

box((0,0,950,1900),fill=PAPER)
P.show_pdf_page(R(0,0,950,57),G,2,clip=R(0,0,950,57))

# portada
box((0,57,950,214),fill=INK)
img((520,57,950,214),'render.png',(.2,.2,.8,.72))
text(18,104,'teenage',50,'b',WH); text(18,147,'engineering.',50,'b',WH)
text(20,176,'arquitectura que ',19,'b',WH); text(20+FO['b'].text_length('arquitectura que ',19),176,'suena.',19,'b',OR)
text(20,198,'UN INSTRUMENTO MUSICAL HABITABLE / PATIO OLMOS · CÓRDOBA',8.5,'m',LG)
for i in range(9):
    for j in range(9):
        if (i-4)**2+(j-4)**2<=19: dot(392+i*9,80+j*9,2.6,col('4a4a48'))
for i,c in enumerate((WH,WH,WH,OR)):
    box((381+i*25,170,401+i*25,196),fill=c,rad=.2); dot(391+i*25,177,2.2,INK)

section(222,'01','concepto')
head(18,257,'memoria descriptiva')
para((18,267,262,420),'El proyecto propone un espacio comercial para Teenage Engineering en Patio Olmos, Córdoba. Busca trasladar la identidad tecnológica y experimental de la marca a una experiencia espacial que invite a descubrir, interactuar y crear.\nEl local se organiza en una secuencia progresiva: ingreso, descubrimiento, exploración y compra. Combina exhibición abierta con sectores de interacción profunda, diferenciados por grados de acceso y permanencia. La tecnología deja de ser un objeto de observación para convertirse en herramienta de creación.',8)
head(278,257,'concepto de marca')
para((278,267,500,400),'Marca sueca que combina tecnología, ingeniería y diseño para desarrollar instrumentos electrónicos vinculados al sonido y la música. Su identidad se construye desde la simplicidad, la innovación y la experimentación: diseño preciso, interfaces intuitivas y estética minimalista. Un encuentro entre lo técnico y lo lúdico, donde cada dispositivo es una herramienta y también una invitación a explorar.',8)
head(516,257,'usuario objetivo')
for i,(n,t,d) in enumerate((('p2_73.png','creador','Músicos y productores. Prueban funciones, evalúan sonido y descubren herramientas.'),
    ('p2_583.png','explorador','Sin experiencia profesional. Busca algo accesible, intuitivo y entretenido.'),
    ('p2_74.png','tecnófilo','Atraído por el diseño industrial. Observa detalles y quiere entender cómo funciona.'))):
    x=516+i*140
    img((x,267,x+130,338),n)
    text(x,352,f'U{i+1} / {t}',8,'m',OR); para((x,358,x+130,402),d,7.6)
line((278,404),(932,404),LG)
for i,(c,t) in enumerate(((col('8a8a86'),'base industrial'),(WH,'neutros'),(INK,'estructura / luz'),(OR,'interacción'),(OL,'deep testing'))):
    x=280+i*132; box((x,408,x+18,420),fill=c,color=INK,w=.5,rad=.25); text(x+24,417,t,8,'m')

section(428,'02','estrategia espacial')
cells=[('zonificación general','p3_96.png',None,'Contacto, primer vistazo, deep testing y cajas.'),
 ('recorrido y circulaciones','p3_641.png',(0,.5,1,1),'Articula primer vistazo, contacto, testeo y compra.'),
 ('grados de acceso','p3_641.png',(0,0,1,.5),'Tres niveles: de lo público a lo privado.'),
 ('interacción y atracción','p3_98.png',(0,0,1,.5),'Las islas atraen; el deep testing sostiene la prueba.'),
 ('distribución funcional','p3_98.png',(0,.5,1,1),'Funciones según acceso, interacción y recorrido.'),
 ('frente comercial','p3_648.png',None,'Frente abierto: conexión visual con el shopping.')]
for i,(t,n,cr,d) in enumerate(cells):
    x=18+(i%3)*308; y=453+(i//3)*122
    box((x,y,x+298,y+116),fill=WH,rad=.04)
    text(x+8,y+13,f'2.{i+1}  {t}',9,'b'); text(x+8,y+110,d,7,'r',GR)
    img((x+8,y+18,x+290,y+101),n,cr,'fit')

# planos de la propuesta, generados del modelo a escala 1:50
import json, numpy as np
M=json.load(open('esc/meta.json')); S=31.6667
section(700,'03','documentación técnica · propuesta')
def plano(name,x,y,titulo,flip=False):
    im=Image.open(f'esc/{name}.png').convert('RGB')
    if flip: im=im.transpose(Image.FLIP_LEFT_RIGHT)
    w=im.width/236.22*S; h=im.height/236.22*S
    b=io.BytesIO(); im.save(b,'PNG'); P.insert_image(R(x,y,x+w,y+h),stream=b.getvalue())
    m=M[name]
    def at(p):
        p=np.array(p,float)
        return (x+(p@np.array(m['r'])-m['lo'][0])*S, y+(-(p@np.array(m['u']))-m['lo'][1])*S)
    return at,w,h
def rotulo(x,y,t):
    text(x,y,t,9.5,'b'); text(x,y+11,'Esc. 1:50',7.5,'m',GR)
    bx=x+120
    for a,b2,f in ((0,1,INK),(1,2,WH),(2,4,INK)): box((bx+a*S,y+2,bx+b2*S,y+6),fill=f,color=INK,w=.5)
    for v in (0,1,2,4): text(bx+v*S-2,y-1,str(v),6.5,'m')
def cota(a,b,t,vert=False):
    line(a,b,OR,.7)
    for p in (a,b): line((p[0]-2.5,p[1]+2.5),(p[0]+2.5,p[1]-2.5),OR,1.2)
    mx,my=(a[0]+b[0])/2,(a[1]+b[1])/2
    if vert:
        pt=pymupdf.Point((mx-3)*K,(my+9)*K); P.insert_text(pt,t,fontname='Fm',fontsize=7*K,color=INK,rotate=90)
    else: text(mx-len(t)*1.9,my-2.5,t,7,'m')
def marca(x,y,t):
    dot(x,y,6.5,WH,INK); text(x-2.6,y+2.8,t,8,'b')
for (x,y) in ((14,722),(480,722),(14,926),(480,926),(14,1130),(480,1130)): box((x,y,x+458,y+200),fill=WH)

at,w,h=plano('planta',16,740,'PLANTA')
cota((at((.73,0,0))[0],734),(at((4.33,0,0))[0],734),'3,60'); cota((at((4.48,0,0))[0],734),(at((14.12,0,0))[0],734),'9,64')
for p,t in (((13.3,3.6,0),'±0,00'),((11.8,3.6,0),'+0,19'),((10.0,5.0,0),'+0,34'),((6.9,4.8,0),'+0,49'),((5.75,4.75,0),'testing')):
    q=at(p); text(q[0]-10,q[1],t,6.5,'m')
ya=at((0,3.2,0))[1]
for xx in (22,466):
    line((xx-6,ya),(xx+6,ya),INK,1); marca(xx,ya-9,'B'); marca(xx,ya+9,'A')
qx=at((10.0,0,0))[0]
marca(qx,735,'C'); marca(qx,882,'C')
rotulo(26,904,'PLANTA')

at,w,h=plano('techos',482+(458-3336/236.22*S)/2,740,'TECHOS',flip=True)
for yy,t in ((896,'Conductos de aire, vigas y cañería de incendio a la vista.'),):
    pass
rotulo(492,904,'PLANTA DE TECHOS')

for name,x,t,sg in (('corteBB',16,'CORTE B-B',1),('corteAA',482,'CORTE A-A',-1)):
    at,w,h=plano(name,x,944,t)
    a=at((4.48,3.6,0)); b2=at((14.12,3.6,0)); x0,x1=sorted((a[0],b2[0]))
    cota((x0,1092),(x1,1092),'9,64')
    xc=at((5.9,3.6,0))[0]
    cota((xc,at((6.9,3.6,3.55))[1]),(xc,at((6.9,3.6,.49))[1]),'3,06',True)
    for p,tt in (((13.3,3.6,.12),'±0,00'),((11.8,3.6,.24),'+0,19'),((10.0,3.6,.06),'+0,34'),((6.2,3.6,.12),'+0,49')):
        q=at(p); text(q[0]-10,q[1],tt,6,'m')
    rotulo(x+10,1108,t)

at,w,h=plano('corteCC',40,1146,'C-C'); at2,w2,h2=plano('fachada',268,1146,'FACHADA')
rotulo(40,1308,'CORTE C-C')
text(338,1308,'FACHADA',9.5,'b'); text(338,1319,'Esc. 1:50',7.5,'m',GR)

im=Image.open('esc/axo.png').convert('RGB'); b=io.BytesIO(); im.save(b,'JPEG',quality=93)
box((480,1130,938,1330),fill=PAPER)
P.insert_image(R(482,1132,936,1318),stream=b.getvalue(),keep_proportion=True)
text(492,1319,'AXONOMÉTRICA DE LA PROPUESTA',9.5,'b')

box((14,1340,938,1528),fill=INK)
text(28,1364,'materialidad',14,'b',WH)
for i,(c,t) in enumerate(((col('a9a8a3'),'cemento alisado\npisos y niveles'),(col('77766f'),'microcemento\nmuros'),(col('ecebe6'),'nichos metálicos\ncon luz'),(OR,'policarbonato\nisla con luz'))):
    x=28+i*108; box((x,1376,x+98,1460),fill=c,rad=.12)
    for a_,b_ in ((x+7,1383),(x+91,1383),(x+7,1453),(x+91,1453)): dot(a_,b_,2,INK)
    para((x,1470,x+106,1502),t,7.4,'m',LG)
line((470,1356),(470,1512),col('464646'))
text(486,1364,'iluminación',14,'b',WH)
for i,(k,t) in enumerate((('L1','Dos rieles con spots y gargantas de luz perimetrales.'),('L2','LED cálido en los nichos que destaca cada dispositivo.'),('L3','LED bajo los escalones: marca niveles y recorrido.'),('L4','Isla naranja retroiluminada: foco desde el ingreso.'))):
    y=1380+i*32; box((486,y,508,y+16),fill=OR,rad=.3); text(491,y+11.5,k,8.5,'m',INK); para((516,y+1,790,y+30),t,7.6,'r',WH,1.15)
box((800,1356,924,1512),fill=WH)
img((806,1362,918,1506),'p3_112.png',None,'fit')

section(1536,'04','imaginarios espaciales')
img((18,1561,320,1771),'render.png'); img((324,1561,626,1771),'evento.png'); img((630,1561,932,1771),'su_fondo_cabinas.png')
for x,t in ((18,'A / ingreso desde el shopping'),(324,'B / noche de evento'),(630,'C / cabinas de deep testing')): text(x,1783,t,8,'m',GR)

box((0,1790,950,1900),fill=INK)
img((18,1800,168,1890),'su_axonometrica.png',(.2,0,.9,1)); img((176,1800,326,1890),'su_panel_de_ondas.png'); img((334,1800,484,1890),'su_lateral.png'); img((492,1800,642,1890),'su_fachada.png',(.2,0,.8,1))
text(660,1830,'small tools.',22,'b',OR); text(660,1855,'big ideas.',22,'b',WH)
text(660,1874,'proyecto académico conceptual',7.5,'m',LG); text(660,1886,'teenageengineering.pages.dev',7.5,'m',LG)
box((842,1798,936,1892),fill=WH)
P.insert_image(R(844,1800,934,1890),filename=OUT+'qr-teenageengineering.png')

os.makedirs(OUT+'lamina',exist_ok=True)
doc.subset_fonts()
doc.save(OUT+'lamina/lamina_teenage_60x120.pdf',garbage=4,deflate=True)
P.get_pixmap if False else None
d2=pymupdf.open(OUT+'lamina/lamina_teenage_60x120.pdf'); p=d2[0]
p.get_pixmap(matrix=pymupdf.Matrix(1900/H,1900/H)).save('lam_prev.png')
p.get_pixmap(matrix=pymupdf.Matrix(3800/H,3800/H)).save(OUT+'lamina/lamina_preview.png')
print('mm',W*25.4/72,H*25.4/72, os.path.getsize(OUT+'lamina/lamina_teenage_60x120.pdf')//1024,'KB')
