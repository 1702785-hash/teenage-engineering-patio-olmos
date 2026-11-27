import pymupdf, io
from PIL import Image, ImageDraw
d=pymupdf.open('../fuentes-lamina/SOIV - ENTREGA FINAL. Quetglas Fernandez y Fernandez.pdf')
for pn in (1,2):
    p=d[pn]; print('== pagina',pn+1,p.rect)
    for b in p.get_text('blocks'):
        if b[4].strip() and (b[1]<p.rect.height*.5): print([round(v) for v in b[:4]],' '.join(b[4].split())[:900])
    thumbs=[]
    for i,info in enumerate(p.get_image_info(xrefs=True)):
        x=info['xref']
        if not x or info['width']<250: continue
        pm=pymupdf.Pixmap(d,x)
        sm=d.extract_image(x).get('smask',0)
        if pm.colorspace and pm.colorspace.n>3: pm=pymupdf.Pixmap(pymupdf.csRGB,pm)
        if sm: pm=pymupdf.Pixmap(pm,pymupdf.Pixmap(d,sm))
        n=f'p{pn+1}_{x}.png'; pm.save('lam_img/'+n); thumbs.append(n)
        print(n,info['width'],info['height'],[round(v) for v in info['bbox']])
    m=Image.new('RGB',(1600,300*((len(thumbs)+4)//5 or 1)),(255,0,255)); g=ImageDraw.Draw(m)
    for i,n in enumerate(thumbs):
        im=Image.open('lam_img/'+n).convert('RGBA'); im.thumbnail((310,280)); bg=Image.new('RGBA',im.size,'white'); bg.alpha_composite(im)
        m.paste(bg.convert('RGB'),((i%5)*320,(i//5)*300)); g.text(((i%5)*320,(i//5)*300+285),n,fill='black')
    m.save(f'thumbs{pn+1}.png')
