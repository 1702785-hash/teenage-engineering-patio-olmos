from persp import *
import os
T,C=merged(); os.makedirs('vistas',exist_ok=True)
views=[('01_exterior_fachada',(21.3,3.8,1.65),(10,3.8,1.65),62),
('02_interior_desde_ingreso',(14.9,3.8,1.65),(5,3.8,1.35),72),
('03_vista_inversa',(4.9,3.2,2.15),(14,4.0,1.45),80),
('04_isla_central',(12.9,2.5,2.15),(9.9,3.9,1.0),62),
('05_deep_testing',(3.35,3.45,2.1),(3.35,5.4,1.25),95),
('06_materialidad',(11.9,3.3,1.7),(9.0,5.7,2.15),68)]
for n,e,t,f in views: persp(T,C,e,t,f,W=1920,H=1080,out=f'vistas/{n}.png')
render(T,C,(-1,1,-1.25),(0,0,1),cut=(2,2.9,-1),W=1920,out='vistas/07_axonometrica.png')
m=Image.new('RGB',(1200,1352),'red')
for i,n in enumerate([v[0] for v in views]+['07_axonometrica']):
    im=Image.open(f'vistas/{n}.png');im.thumbnail((598,336));m.paste(im,((i%2)*602,(i//2)*340))
m.save('mosaico.png')
