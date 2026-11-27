from PIL import Image
import glob,os,zipfile
D='../'
v=sorted(glob.glob(D+'vistas/*.png'))
m=Image.new('RGB',(1204,1360),'red')
for i,f in enumerate(v):
    im=Image.open(f);im.thumbnail((600,338));m.paste(im,((i%2)*604,(i//2)*341))
m.save('mosaico.png')
with zipfile.ZipFile(D+'vistas-para-rendair.zip','w') as z:
    for f in v: z.write(f,os.path.basename(f))
