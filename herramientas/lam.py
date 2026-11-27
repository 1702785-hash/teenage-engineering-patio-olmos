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
img((520,57,950,214),'p3_106.png',(0,.1,1,.66))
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

# planos al 100 % para conservar 1:50
section(700,'03','documentación técnica · esc. 1:50')
def plano(x,y,src):
    r=pymupdf.Rect(*src); dst=(x,y,x+r.width,y+r.height)
    box(dst,fill=WH); P.show_pdf_page(R(*dst),T,0,clip=R(*src))
plano(14,724,(256,290,710,556))
plano(480,724,(480,925,934,1191))
plano(14,996,(22,600,477,860))
plano(480,996,(480,600,934,860))
plano(14,1262,(15,928,469,1194))
box((480,1262,934,1528),fill=INK)
text(494,1284,'materialidad',14,'b',WH)
for i,(c,t) in enumerate(((col('a9a8a3'),'cemento alisado\npisos y niveles'),(col('77766f'),'microcemento\nmuros'),(col('ecebe6'),'módulos blancos\nexhibición'),(OR,'policarbonato\nisla con luz'))):
    x=494+i*108; box((x,1293,x+98,1348),fill=c,rad=.12)
    for a,b in ((x+7,1300),(x+91,1300),(x+7,1341),(x+91,1341)): dot(a,b,2,INK)
    para((x,1353,x+106,1382),t,7.4,'m',LG)
line((494,1388),(920,1388),col('464646'))
text(494,1407,'iluminación',14,'b',WH)
for i,(k,t) in enumerate((('L1','Proyectores sobre riel negro: luz general y focal bajo el techo a la vista.'),('L2','LED cálido en repisas y rehundidos que destaca cada dispositivo.'),('L3','LED bajo los escalones: marca niveles y guía el recorrido.'),('L4','Isla naranja retroiluminada: foco visual desde el ingreso.'))):
    y=1418+i*26; box((494,y,516,y+16),fill=OR,rad=.3); text(499,y+11.5,k,8.5,'m',INK); para((524,y+1,800,y+27),t,7.6,'r',WH,1.15)
img((810,1396,920,1520),'p3_112.png',None,'fit')

section(1536,'04','imaginarios espaciales')
img((18,1561,320,1771),'p3_105.png'); img((324,1561,626,1771),'p3_106.png'); img((630,1561,932,1771),'p3_104.png',(0,0,.74,1))
for x,t in ((18,'A / frente desde el shopping'),(324,'B / ingreso e isla de contacto'),(630,'C / vista superior')): text(x,1783,t,8,'m',GR)

box((0,1790,950,1900),fill=INK)
img((18,1800,168,1890),'p2_533.png'); img((176,1800,326,1890),'p3_103.png'); img((334,1800,484,1890),'p3_102.png'); img((492,1800,642,1890),'p3_107.png')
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
