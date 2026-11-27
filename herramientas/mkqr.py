import segno, zxingcpp
from PIL import Image
url='https://teenageengineering.pages.dev/'
base='../'
q=segno.make(url,error='h',micro=False)
q.save(base+'qr-teenageengineering.png',scale=60,border=4,dark='#000000',light='#ffffff',dpi=600)
im=Image.open(base+'qr-teenageengineering.png')
print(im.size,[r.text for r in zxingcpp.read_barcodes(im.convert('RGB'))])
