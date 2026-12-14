import os; os.environ.setdefault('SFXT','18')
import sys; sys.path.insert(0,'../../tools'); from sfxlib import *
w=whoosh(.5,300,1400,600,.4,1.0); add(w,0.0,.07,sweep(w,-.3,.2))
add(whoosh(.55,260,1300,500,.5,1.0),2.4,.1); txt(2.6)
# hero: the gold corner blooms into a mirrored lattice, turns, folds back, the book spins and lands
add(click(1.0),4.7,.12); add(shimmer(1.3,7000,.45),4.72,.07)
wl=whoosh(1.1,200,1500,500,.55,1.0); add(wl,4.75,.12,sweep(wl,-.3,.3))
for k in range(6): add(tick(.7),4.95+k*.17,.09)
ws=whoosh(.8,300,2000,700,.5,1.0); add(ws,5.95,.13,sweep(ws,.4,-.4))
add(thud(88,42,.4,.2,12),6.9,.3); add(slap(),6.89,.14); txt(5.1)
for b in (7.35,9.55,11.7,13.75): add(whoosh(.4,400,1700,600,.35,1.0),b-.2,.09); txt(b+.1)
add(whoosh(.6,220,1100,400,.6,1.0),15.35,.12); add(thud(80,40,.35,.15,12),15.95,.15)
add(click(1),17.1,.12)
master('sfx.wav')
