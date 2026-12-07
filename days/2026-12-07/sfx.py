import os; os.environ.setdefault('SFXT','18')
import sys; sys.path.insert(0,'../../tools'); from sfxlib import *
add(rumble(18.4),.1,.05)
w=whoosh(.6,300,1500,600,.5,1.0); add(w,0.0,.14,sweep(w,-.3,.2))
add(thud(88,44,.35,.2,12),0.3,.12)
add(whoosh(.8,250,1400,500,.6,1.0),2.4,.13); txt(2.65); txt(2.75)
# hero: push onto the list, five lines lift one by one, then slam back
add(whoosh(.6,300,1600,600,.5,1.0),4.5,.13); txt(4.65); txt(4.75)
for i in range(5):
    add(whoosh(.3,600,2600,900,.5,1.0),5.15+i*.24,.08,(i-2)/6); add(clack(.8),5.3+i*.24,.14,(i-2)/6); add(tick(.7),5.4+i*.24,.1)
for i in range(5): add(scrape(.2) if False else tick(.6),7.55+i*.08,.1)
add(whoosh(.4,500,2400,800,.5,1.0),7.6,.12)
add(slap(),8.05,.28); add(thud(92,40,.45,.3,12),8.05,.42)
for i in range(3): add(clack(.7),8.06+i*.03,.09)
for t0 in (8.3,10.2,12.0,13.8):
    add(whoosh(.8,300,1300,500,.5,1.0),t0,.12); txt(t0+.35); txt(t0+.45)
add(shimmer(.8,7600,.5),15.2,.06); add(whoosh(.9,250,1200,500,.6,1.0),15.2,.12)
add(thud(96,42,.4,.25,12),15.75,.2)
txt(15.85); txt(16.0)
add(click(1),16.2,.25); add(tick(.6),16.9,.12)
master('sfx.wav')
