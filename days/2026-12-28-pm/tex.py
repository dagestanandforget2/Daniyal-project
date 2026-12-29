# rectifies the real sb9 photos into flat textures for the 3D volumes (run once from the repo root)
from PIL import Image
import numpy as np
D='days/2026-12-28-pm/tex/'
def quad(src,pts,size,out):
    im=Image.open(src).convert('RGB'); (a,b,c,d)=[(x*1.2,y*1.2) for x,y in pts] # TL TR BR BL
    im.transform(size,Image.QUAD,(*a,*d,*c,*b),Image.BICUBIC).save(D+out,quality=90)
quad('assets/sb9_v1_front.jpg',[(4,14),(938,10),(836,1412),(8,1412)],(1000,1500),'ar.jpg')
o=1210/1.2
quad('assets/sb9_v9_front.jpg',[(1046-o,14),(1962-o,16),(1903-o,1388),(1040-o,1392)],(1000,1500),'en.jpg')
# inner covers seen only in passing: same cover, the "VOLUME: 9 / range" lines covered with its own leather
en=Image.open(D+'en.jpg'); w=en.crop((435,625,850,665)); 
g=en.copy(); patch=en.crop((440,1040,560,1130)).resize((420,150)); g.paste(patch,(430,655)); g.save(D+'mid.jpg',quality=80)
Q=[(6,190,75,77,238,889),(205,386,78,252,408,887),(403,603,81,430,607,885),(633,817,80,630,800,883),(838,1003,83,813,974,882),
 (1026,1197,81,985,1148,882),(1225,1389,88,1165,1310,879),(1402,1567,82,1320,1473,878),(1596,1761,92,1480,1642,875)]
S=np.asarray(Image.open('assets/sb9_set.jpg').convert('RGB')).copy()
S=Image.fromarray(S); ws=[]
for i,(l0,r0,y0,l1,r1,y1) in enumerate(Q):
    y1+=575; f=lambda a,b,y:a+(b-a)*(y-y0)/(y1-y0); t=y0-48; b=y1+44
    w=((r0-l0)+(r1-l1))/2; ws.append(round(w*417/(b-t),1))
    S.transform((int(w*1.15),int((b-t)*1.0)),Image.QUAD,(f(l0,l1,t),t,f(l0,l1,b),b,f(r0,r1,b),b,f(r0,r1,t),t),Image.BICUBIC).save(D+f's{i+1}.jpg',quality=90)
print(ws,sum(ws))
a=np.asarray(Image.open(D+'s9.jpg')).copy(); a[:135,-48:]=a[:135,-96:-48] # white nick at the photo's edge, vol. 9
Image.fromarray(a).save(D+'s9.jpg',quality=90)
