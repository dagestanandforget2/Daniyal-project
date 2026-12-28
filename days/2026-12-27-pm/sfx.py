import os; os.environ.setdefault('SFXT','18')
import sys; sys.path.insert(0,'../../tools'); from sfxlib import *
# opening: the book turns in (soft: a voice runs underneath)
w=whoosh(.6,300,1000,600,.4,1.0); add(w,0.05,.012,sweep(w,-.3,.1))
add(whoosh(.5,260,1300,500,.5,1.0),2.5,.026); txt(2.65,.026)
# hero: the camera pulls back and the comb builds ring by ring (light ticks)
add(whoosh(.6,200,900,400,.5,1.0),4.45,.026)
for i,tt in enumerate([4.62,4.76,4.9,5.04,5.18,5.32]): add(tick(1),tt,.014+.002*i)
# amber floods the cells (a soft scrape), then the caps seal round the book (small clicks)
add(scrape(.9),5.25,.016)
for i in range(8): add(click(1),5.9+i*.095,.014)
# the book spins one full turn and lands
add(whoosh(.8,200,1500,500,.45,1.0),6.8,.036)
add(thud(92,42,.35,.2,12),7.6,.085); add(slap(),7.6,.026); add(shimmer(.7,6400,.5),7.65,.015)
# push-ins and turns
add(whoosh(.6,220,900,400,.5,1.0),9.55,.026); txt(9.8,.026)
add(whoosh(.5,240,1000,400,.5,1.0),11.15,.024); txt(11.4,.024)
add(flip(.6),12.65,.026); txt(13.0,.024)
add(flip(.6),13.95,.024); txt(14.3,.024)
# end card
add(whoosh(.7,200,900,350,.5,1.0),15.3,.03)
for i in range(5): add(click(1),16.45+i*.17,.012)
add(click(1),17.3,.022)
master('sfx.wav')
