# masks the red carpet showing at both edges of the mt spine photo (nothing on the spine itself is changed)
import numpy as np, os
from PIL import Image, ImageFilter
h=os.path.dirname(os.path.abspath(__file__)); im=Image.open(h+'/../../assets/mt_spine.jpg').convert('RGB')
a=np.asarray(im).astype(float); H,W,_=a.shape
red=(a[...,0]>a[...,2]*1.35+12)&(a[...,0]>a[...,1]*1.45+8)
x=np.arange(W)[None,:]; m=np.zeros((H,W),bool)
for y in range(H):
    l=np.where(red[y,:W//6])[0]; r=np.where(red[y,-W//6:])[0]
    if len(l): m[y,:l.max()+4]=1
    if len(r): m[y,W-W//6+r.min()-4:]=1
mm=np.asarray(Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.MedianFilter(9)).filter(ImageFilter.GaussianBlur(2))).astype(float)[...,None]/255
Image.fromarray((a*(1-mm)+np.array([24,28,34])*mm).astype('uint8')).save(h+'/mt_spine_clean.jpg',quality=93)
