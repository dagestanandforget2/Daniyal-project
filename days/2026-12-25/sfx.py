import os; os.environ.setdefault('SFXT','18')
import sys; sys.path.insert(0,'../../tools'); from sfxlib import *
# opening: the book turns in (soft: a voice runs underneath)
w=whoosh(.6,300,1000,600,.4,1.0); add(w,0.05,.014,sweep(w,-.3,.1))
add(whoosh(.5,260,1300,500,.5,1.0),2.5,.03); txt(2.65,.03)
# hero: camera pulls back, the first paper sheet rises behind the book
add(whoosh(.7,200,1000,400,.5,1.0),4.5,.03)
# sheet A: four corners fold in (paper flips)
for i,t0 in enumerate([5.0,5.2,5.4,5.6]): add(flip(.4),t0+.05,.026,[-.2,.3,.2,-.3][i])
# sheet B turns in at 45 degrees and folds, a little faster
add(whoosh(.5,300,1400,600,.5,1.0),5.75,.022)
for i,t0 in enumerate([6.1,6.27,6.44,6.6]): add(flip(.35),t0+.04,.026,[.3,-.2,-.3,.2][i])
# the book spins one full turn in front of the star and lands
add(whoosh(.8,200,1500,500,.45,1.0),6.8,.045)
add(thud(92,42,.35,.2,12),7.7,.1); add(slap(),7.7,.03); add(shimmer(.7,6400,.5),7.75,.02)
# push-ins and turns
add(whoosh(.6,220,900,400,.5,1.0),8.2,.03); txt(8.6,.03)
add(whoosh(.6,250,1300,500,.5,1.0),10.05,.03,-.3); txt(10.5,.03)
add(flip(.6),11.95,.028); txt(12.45,.028)
add(flip(.6),13.85,.028); txt(14.3,.028)
# end: the paper unfolds and grows into the end card
add(whoosh(.7,200,900,350,.5,1.0),15.3,.035)
for i in range(4): add(flip(.35),15.35+i*.08,.018,[-.3,.3,-.15,.15][i])
add(thud(85,40,.3,.15,13),16.0,.05)
add(click(1),17.3,.026)
master('sfx.wav')
