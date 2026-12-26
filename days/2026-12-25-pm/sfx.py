import os; os.environ.setdefault('SFXT','18')
import sys; sys.path.insert(0,'../../tools'); from sfxlib import *
# opening: the book turns in (soft: a voice runs underneath)
w=whoosh(.6,300,1000,600,.4,1.0); add(w,0.05,.014,sweep(w,-.3,.1))
add(whoosh(.5,260,1300,500,.5,1.0),2.45,.028); txt(2.6,.028)
# hero: the cover curls away from its free edge and lands open to the right
add(flip(.7),4.95,.05,-.3); add(whoosh(.7,220,1200,500,.55,1.0),5.4,.035,.2)
add(thud(90,42,.34,.2,12),6.4,.09,.3); add(slap(),6.4,.028,.3); add(shimmer(.6,6400,.5),6.45,.016)
txt(4.6,.024)
# push-ins on the page
add(whoosh(.6,220,900,400,.5,1.0),7.75,.03); add(tick(.6),8.35,.02)
add(whoosh(.6,250,1100,450,.5,1.0),9.85,.03,-.2); txt(10.4,.026)
# the cover turns back, the book turns to its spine, then a 3/4 view
add(flip(.5),11.75,.045,.3); add(thud(85,40,.25,.15,14),12.35,.05)
add(whoosh(.6,250,1100,450,.5,1.0),12.45,.03); txt(12.6,.026)
add(whoosh(.6,250,1000,450,.5,1.0),13.75,.03,-.2); txt(14.2,.026)
# end: the cartouche grows to fill the frame
add(whoosh(.7,200,900,350,.5,1.0),15.2,.035); add(thud(85,40,.3,.15,13),15.95,.055)
add(click(1),17.3,.024)
master('sfx.wav')
