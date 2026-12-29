"""Samples the real front photo into two 72x128 pin maps (cover at full width; the title close-up). Writes maps.js."""
import base64, os
from PIL import Image, ImageEnhance
H=os.path.dirname(os.path.abspath(__file__))
im=Image.open(H+'/../../assets/sth_front.jpg').convert('RGB'); W0,H0=im.size
def m(z,fx,fy,sy):
    w=210*1.64*z; h=294*1.64*z
    x0=270-fx*w; y0=sy-fy*h
    big=Image.new('RGB',(1080,1920),(0,0,0)); big.paste(im.resize((round(w*2),round(h*2)),Image.LANCZOS),(round(x0*2),round(y0*2)))
    ma=Image.new('L',(1080,1920),0); ma.paste(255,(round(x0*2),round(y0*2),round((x0+w)*2),round((y0+h)*2)))
    s=ImageEnhance.Contrast(ImageEnhance.Color(big.resize((72,128),Image.BOX)).enhance(1.45)).enhance(1.25)
    a=ma.resize((72,128),Image.BOX)
    return base64.b64encode(s.tobytes()).decode(), base64.b64encode(a.tobytes()).decode()
A=m(1.568,.5,.5,480); B=m(2.676,.4306,.45,417)
open(H+'/maps.js','w').write('var MA="%s",MAA="%s",MB="%s",MBA="%s";'%(A+B))
