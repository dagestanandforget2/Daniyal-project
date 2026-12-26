import os; os.environ.setdefault('SFXT','18')
import sys; sys.path.insert(0,'../../tools'); from sfxlib import *
# opening: the book turns in (soft: a voice runs underneath)
w=whoosh(.6,300,1000,600,.4,1.0); add(w,0.05,.014,sweep(w,-.3,.1))
add(whoosh(.5,260,1300,500,.5,1.0),2.5,.03); txt(2.65,.03)
# hero: camera pulls back; five brass panels drop in and lock (one light knock each)
add(whoosh(.6,200,900,400,.5,1.0),4.5,.028)
for n in range(5): add(clack(.5),4.75+n*.2+.3,.035,[-.3,.3,-.15,.15,0][n])
# the light inside comes on
add(shimmer(.9,5200,.5),5.95,.022); add(whoosh(.5,400,1800,900,.3,1.0),5.92,.02)
# panels fall open, the book spins one full turn and lands
add(whoosh(.6,300,1100,500,.4,1.0),6.55,.025)
add(whoosh(.8,200,1500,500,.45,1.0),6.85,.04)
add(thud(92,42,.35,.2,12),7.7,.1); add(slap(),7.7,.03); add(shimmer(.7,6400,.5),7.75,.018)
# push-ins and turns
add(whoosh(.6,220,900,400,.5,1.0),8.2,.03); txt(8.6,.03)
add(whoosh(.6,250,1300,500,.5,1.0),10.05,.03,-.3); txt(10.5,.03)
add(flip(.6),11.95,.028); txt(12.45,.028)
add(flip(.6),13.85,.028); txt(14.3,.028)
# end card
add(whoosh(.7,200,900,350,.5,1.0),15.3,.035)
add(thud(85,40,.3,.15,13),16.0,.05)
add(click(1),17.3,.026)
master('sfx.wav')
