import os; os.environ.setdefault('SFXT','18')
import sys; sys.path.insert(0,'../../tools'); from sfxlib import *
add(rumble(18.4),.1,.05)
w=whoosh(.6,300,1500,600,.5,1.0); add(w,0.0,.14,sweep(w,.3,-.2))
add(thud(88,44,.35,.2,12),0.3,.12)
add(whoosh(.8,250,1400,500,.6,1.0),2.45,.13); txt(2.7); txt(2.8)
# turn to the spine, then the row assembles
add(whoosh(.7,300,1700,600,.5,1.0),4.4,.15); txt(4.6); txt(4.7)
add(thud(95,45,.3,.25,13),5.0,.16)
for i in range(1,7):
    add(scrape(.22),5.18+i*.2-.12,.07,.5-i*.12); add(clack(.75),5.18+i*.2+.12,.14,.4-i*.12)
txt(6.95); txt(7.05)
# hero: keys lift right to left, then slam flush
for i in range(7):
    add(tick(.8),7.0+i*.16,.12,.45-i*.15); add(click(.5),7.08+i*.16,.08,.45-i*.15)
add(whoosh(.35,600,2600,900,.5,1.0),8.2,.12)
add(slap(),8.45,.28); add(thud(92,40,.45,.3,12),8.45,.42)
for i in range(4): add(clack(.7),8.46+i*.025,.09,(i-1.5)/4)
for t0 in (8.7,10.6,12.55,14.15):
    add(whoosh(.8,300,1300,500,.5,1.0),t0,.12); txt(t0+.2); txt(t0+.3)
add(thud(80,42,.35,.2,12),11.1,.12)
add(shimmer(.8,7600,.5),15.25,.06); add(whoosh(.9,250,1200,500,.6,1.0),15.25,.12)
add(thud(96,42,.4,.25,12),15.75,.2)
txt(15.9); txt(16.05)
add(click(1),16.25,.25); add(tick(.6),16.9,.12)
master('sfx.wav')
