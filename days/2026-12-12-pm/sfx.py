import os; os.environ.setdefault('SFXT','18')
import sys; sys.path.insert(0,'../../tools'); from sfxlib import *
w=whoosh(.5,300,1400,600,.4,1.0); add(w,0.0,.08,sweep(w,-.3,.2))
add(whoosh(.55,260,1300,500,.5,1.0),2.4,.1); txt(2.6)
# hero: the glass hood lifts off (glass tick, rising whoosh, shimmer), the book spins out and settles
add(tick(.9),4.68,.16); add(click(1.0),4.72,.12)
wl=whoosh(.9,200,1600,500,.55,1.0); add(wl,4.72,.13,sweep(wl,0,.3))
add(shimmer(1.2,7000,.45),4.85,.07)
ws=whoosh(.8,300,2000,700,.5,1.0); add(ws,5.35,.13,sweep(ws,-.4,.4))
add(thud(88,42,.4,.2,12),6.3,.3); add(slap(),6.29,.14); txt(5.85)
for b in (8.6,10.75,12.9): add(whoosh(.4,400,1700,600,.35,1.0),b-.2,.09); txt(b+.1)
add(whoosh(.6,220,1100,400,.6,1.0),15.1,.12); add(thud(80,40,.35,.15,12),15.68,.16)
add(click(1),17.1,.12)
master('sfx.wav')
