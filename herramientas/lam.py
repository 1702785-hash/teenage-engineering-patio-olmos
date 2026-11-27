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
para((18,267,262,420),'Un local para Teenage Engineering en Patio Olmos, Córdoba, pensado como un instrumento habitable. Nichos iluminados modulan los muros como una onda de sonido y los escalones marcan el avance desde el shopping.\nAl centro, una consola de DJ naranja retroiluminada anima los eventos y funciona como caja el resto del tiempo. Detrás, en el mismo eje, dos cabinas vidriadas de deep testing permiten probar los equipos sin molestar. Una puerta oculta en el fondo lleva al depósito y baño del personal.',8)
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
# diagramas redibujados sobre la geometria del diseno vigente
SD=19.4
def diagrama(cx,cy,kind):
    def pt(x,y): return (cx+8+(x-.5)*SD, cy+99-(y-1.45)*SD)
    def zona(x0,x1,y0,y1,fill=None,color=None,w=.6):
        a=pt(x0,y1); b=pt(x1,y0); box((a[0],a[1],b[0],b[1]),fill=fill,color=color,w=w)
    def rot(x,y,t,c=INK,size=6.2,f='b'):
        p=pt(x,y); text(p[0]-FO[f].text_length(t,size)/2,p[1]+size*.35,t,size,f,c)
    def flecha(pts,c=OR):
        q=[pt(*p) for p in pts]
        for u,v in zip(q,q[1:]): line(u,v,c,1.3)
        (x0,y0),(x1,y1)=q[-2],q[-1]
        d=((x1-x0)**2+(y1-y0)**2)**.5 or 1; ux,uy=(x1-x0)/d,(y1-y0)/d
        for s_ in (1,-1): line((x1,y1),(x1-5*ux+s_*2.8*uy,y1-5*uy-s_*2.8*ux),c,1.3)
    TENUE=col('e4e3de'); MEDIO=col('b9b8b2'); SUAVE_OR=col('ffd2bd'); SUAVE_OL=col('d5ddb8')
    # fondos segun el diagrama
    if kind=='zonas':
        zona(.73,4.33,3.22,5.56,MEDIO)
        zona(5.45,8.25,2.8,4.4,SUAVE_OL); zona(5.9,8.9,1.61,2.55,SUAVE_OL)
        zona(5.3,14.0,4.95,5.56,TENUE); zona(10.2,14.0,1.61,2.2,TENUE)
    elif kind=='acceso':
        zona(11.07,14.12,1.61,5.56,TENUE); zona(4.48,11.07,1.61,5.56,MEDIO); zona(.73,4.33,3.22,5.56,col('6f6e69'))
    elif kind=='funcion':
        zona(.73,4.33,3.22,5.56,MEDIO); zona(4.48,9.01,1.61,5.56,SUAVE_OL); zona(9.01,14.12,1.61,5.56,SUAVE_OR)
    elif kind=='foco':
        for x,y,r_ in ((10.04,3.59,(30,22)),(6.85,3.59,(34,25)),(9.5,1.9,(15,10))):
            p=pt(x,y)
            for rr,c in zip(r_,(col('ffe3d6'),col('ffc3a5'))): dot(p[0],p[1],rr,c)
    # envolvente
    contorno=[(14.12,5.56),(.73,5.56),(.73,3.22),(4.48,3.22),(4.48,1.61),(14.12,1.61)]
    for u,v in zip(contorno,contorno[1:]): line(pt(*u),pt(*v),INK,2.2)
    line(pt(4.4,3.22),pt(4.4,4.05),INK,1.4); line(pt(4.4,4.95),pt(4.4,5.56),INK,1.4); line(pt(2.27,3.22),pt(2.27,4.15),INK,1); line(pt(2.27,4.95),pt(2.27,5.56),INK,1)
    # piezas
    for x0,x1 in ((5.65,6.72),(6.95,8.02)): zona(x0,x1,3.06,4.12,OL if kind in('zonas','foco','funcion') else WH,INK)
    zona(9.01,11.07,2.99,4.19,OR,INK)
    zona(9.0,10.0,1.61,1.95,OR)
    zona(6.2,8.6,1.61,2.05,WH,INK)
    for i in range(11): zona(5.32+i*.8,5.68+i*.8,5.3,5.56,WH,INK,.4)
    for i in range(5): zona(10.22+i*.8,10.58+i*.8,1.61,1.87,WH,INK,.4)
    for x in (9.01,11.07,12.53): line(pt(x,1.61),pt(x,5.56),col('8a8a86'),.4)
    line(pt(14.7,1.8),pt(14.7,5.4),OR,1)
    if kind=='zonas':
        rot(3.3,4.4,'depósito',size=5.8); rot(1.5,4.4,'baño',size=5.8); rot(6.85,4.62,'deep testing',size=5.8); rot(7.4,2.35,'prueba',size=5.6)
        rot(10.04,4.55,'consola DJ / caja'); rot(12.6,4.7,'exhibición',size=5.8); rot(12.6,3.6,'ingreso',GR)
    elif kind=='recorrido':
        flecha([(14.5,4.7),(7.5,4.7),(7.5,4.25)]); flecha([(6.2,3.0),(6.9,2.4)]); flecha([(7.9,2.4),(8.85,3.2)]); flecha([(9.3,2.55),(14.5,2.55)],INK)
        rot(12.6,4.25,'1 vistazo'); rot(5.2,4.7,'2 escucha',size=5.8); rot(7.4,2.8,'3 prueba',size=5.8); rot(12.4,3.0,'4 caja y salida',size=5.8)
    elif kind=='acceso':
        rot(12.6,3.6,'público'); rot(7.4,3.6,'semipúblico'); rot(2.5,4.4,'privado (staff)',WH,5.8)
    elif kind=='foco':
        rot(10.04,4.65,'consola'); rot(6.85,4.65,'cabinas'); rot(9.5,2.35,'panel de ondas',size=5.8)
    elif kind=='funcion':
        rot(2.5,4.4,'personal'); rot(6.85,4.65,'prueba y escucha',size=5.8); rot(12.6,3.6,'exhibición'); rot(10.04,4.6,'cobro')
cells=[('zonificación general','zonas','Consola y cabinas en un eje central, nichos en ambos muros.'),
 ('recorrido y circulaciones','recorrido','Del primer vistazo a la escucha, la prueba y la caja.'),
 ('grados de acceso','acceso','Público, semipúblico y sector del personal tras la puerta oculta.'),
 ('interacción y atracción','foco','Consola, cabinas y panel de ondas guían la mirada.'),
 ('distribución funcional','funcion','La consola de DJ funciona como caja cuando no hay eventos.'),
 ('frente comercial','frente','Frente abierto: conexión visual con el shopping.')]
for i,(t,k,d) in enumerate(cells):
    x=18+(i%3)*308; y=453+(i//3)*122
    box((x,y,x+298,y+116),fill=WH,rad=.04)
    text(x+8,y+13,f'2.{i+1}  {t}',9,'b'); text(x+8,y+110,d,7,'r',GR)
    if k=='frente': img((x+8,y+18,x+290,y+101),'su_fachada.png',(.18,0,.82,.82),'fit')
    else: diagrama(x,y,k)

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
for p,t in (((13.3,3.6,0),'±0,00'),((11.8,3.6,0),'+0,19'),((10.0,5.0,0),'+0,34'),((6.9,4.8,0),'+0,49'),((4.95,4.5,0),'oculta'),((3.3,4.4,0),'depósito'),((1.4,4.0,0),'baño')):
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
for x,t in ((18,'A / ingreso desde el shopping'),(324,'B / noche de evento'),(630,'C / cabinas en fila y puerta oculta')): text(x,1783,t,8,'m',GR)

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
