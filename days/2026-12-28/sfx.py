import os; os.environ.setdefault('SFXT','18')
import sys; sys.path.insert(0,'../../tools'); from sfxlib import *
# opening: the book turns in (soft: a voice runs underneath)
w=whoosh(.6,300,1000,600,.4,1.0); add(w,0.05,.012,sweep(w,-.3,.1))
add(whoosh(.5,260,1300,500,.5,1.0),2.5,.026); txt(2.65,.026)
# hero: the camera pulls back and the terraces rise ring by ring (light ticks)
add(whoosh(.6,200,900,400,.5,1.0),4.45,.026)
for i,tt in enumerate([4.6,4.78,4.96,5.14,5.32,5.5]): add(tick(1),tt,.013+.002*i)
# the gold index contours trace round (a soft scrape)
add(scrape(.9),5.6,.016)
# the book spins one full turn and lands on the summit
add(whoosh(.8,200,1500,500,.45,1.0),6.65,.036)
add(thud(92,42,.35,.2,12),7.6,.085); add(slap(),7.6,.026); add(shimmer(.7,6400,.5),7.65,.015)
# push-ins and turns
add(whoosh(.6,220,900,400,.5,1.0),9.55,.026); txt(9.8,.026)
add(whoosh(.5,240,1000,400,.5,1.0),11.15,.024); txt(11.4,.024)
add(flip(.6),12.65,.026); txt(13.0,.024)
add(flip(.6),13.95,.024); txt(14.3,.024)
# end card: contours draw round the logo
add(whoosh(.7,200,900,350,.5,1.0),15.3,.03)
for i in range(4): add(tick(1),15.9+i*.2,.011)
add(click(1),17.3,.022)
master('sfx.wav')
