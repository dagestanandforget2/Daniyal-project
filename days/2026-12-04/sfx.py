import os; os.environ.setdefault('SFXT','18')
import sys; sys.path.insert(0,'../../tools'); from sfxlib import *
add(rumble(18.4),.1,.05)
w=whoosh(.6,300,1500,600,.5,1.0); add(w,0.0,.14,sweep(w,-.3,.2))
add(thud(90,44,.35,.2,12),0.25,.12)
add(whoosh(.8,250,1400,500,.6,1.0),2.6,.13); txt(2.95); txt(3.05)
# hero: three ink plates pull apart, hover, slam back into register
add(whoosh(.7,300,1500,600,.5,1.0),4.6,.11)
for i,p in enumerate((-.6,.6,0)):
    add(whoosh(.5,600,2800,900,.5,1.0),4.95+i*.06,.08,p); add(tick(.5),5.0+i*.06,.06,p)
add(scrape(.45),5.5,.05)
add(whoosh(.35,900,3000,1200,.5,1.0),5.75,.1)
add(thud(95,42,.4,.3,12),6.05,.45); add(slap(),6.05,.32)
for i in range(3): add(clack(.7),6.06+i*.03,.1)
add(shimmer(1.0,6200,.5),6.1,.05); txt(6.08)
for t0 in (6.95,9.0,11.0,13.0):
    add(whoosh(.8,300,1300,500,.5,1.0),t0,.12); txt(t0+.4); txt(t0+.5)
for i in range(4): add(whoosh(.45,400,2000,700,.5,1.0),15.05+i*.14,.08,-.5+i*.3)
add(thud(96,42,.4,.25,12),15.95,.2); add(shimmer(1.2,6200,.5),15.9,.05)
txt(16.1); txt(16.25)
add(click(1),16.45,.25); add(tick(.6),17.0,.12)
master('sfx.wav')
