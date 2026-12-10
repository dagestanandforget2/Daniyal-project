import os; os.environ.setdefault('SFXT','18')
import sys; sys.path.insert(0,'../../tools'); from sfxlib import *
add(rumble(18.4),.1,.06)
w=whoosh(.55,300,1600,600,.45,1.0); add(w,0.0,.14,sweep(w,-.3,.2))
add(thud(94,44,.3,.2,12),1.05,.08)
add(whoosh(.6,260,1400,500,.6,1.0),2.4,.12); txt(2.6)
# hero: the cover breaks into nine crops
add(slap(),4.75,.14)
for k in range(9): add(click(.7),4.8+k*.07,.12,(-.4,0,.4)[k%3])
wl=whoosh(.9,200,1700,450,.5,1.0); add(wl,4.75,.15,sweep(wl,-.3,.3))
for k in range(9): add(tick(.5),5.65+k*.04,.07,(-.4,0,.4)[k%3])
add(shimmer(1.6,6800,.4),5.9,.05)
txt(6.95)
# slam back into one cover
wr=whoosh(.55,300,2200,600,.75,1.0); add(wr,7.5,.18,sweep(wr,.3,-.3))
add(slap(),8.05,.28); add(thud(84,40,.45,.3,12),8.07,.42); add(clack(.8),8.06,.15)
add(whoosh(.6,300,1300,500,.5,1.0),8.3,.11); txt(8.7)
add(whoosh(.7,250,1300,500,.5,1.0),10.7,.13); txt(10.8)
add(whoosh(.6,300,1300,500,.5,1.0),12.3,.12); txt(12.9)
# end card: nine tiles flip in
for k in range(5): add(flip(.4),15.05+k*.06,.06,(-.3,-.15,0,.15,.3)[k])
add(thud(90,42,.35,.2,12),15.6,.15)
add(click(1),16.4,.2); add(tick(.6),17.1,.1)
master('sfx.wav')
