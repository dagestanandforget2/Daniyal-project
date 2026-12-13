import os; os.environ.setdefault('SFXT','18')
import sys; sys.path.insert(0,'../../tools'); from sfxlib import *
w=whoosh(.5,300,1300,600,.4,1.0); add(w,0.0,.06,sweep(w,-.3,.2))
add(whoosh(.55,260,1300,500,.5,1.0),2.4,.09); txt(2.6)
# hero: book lifts away, the strip rises and spins, frames tick past and slow to a stop
wl=whoosh(.5,250,1700,600,.5,1.0); add(wl,4.58,.12,sweep(wl,0,.4))
ws=whoosh(.7,300,2200,800,.4,1.0); add(ws,4.75,.1,sweep(ws,.3,-.3)); txt(4.8)
for i,tk in enumerate((4.85,4.92,5.0,5.09,5.19,5.3,5.42)): add(tick(.8),tk,.09-.006*i)
add(clack(.8),5.55,.16)
add(scratch(.42),5.58,.16)   # grease pencil circles the frame
add(whoosh(.6,220,1500,500,.5,1.0),6.02,.13); add(shimmer(.8,6500,.4),6.05,.05)
add(slap(),6.74,.13); add(thud(88,42,.4,.2,12),6.75,.28)
for b in (6.95,9.15,11.3,13.4): add(whoosh(.4,400,1700,600,.35,1.0),b-.2,.08); txt(b+.1)
add(whoosh(.6,220,1100,400,.6,1.0),15.1,.12); add(thud(80,40,.35,.15,12),15.68,.15)
add(click(1),17.1,.1)
master('sfx.wav')
