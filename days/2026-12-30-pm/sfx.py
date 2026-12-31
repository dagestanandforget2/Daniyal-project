import os; os.environ.setdefault('SFXT','18')
import sys; sys.path.insert(0,'../../tools'); from sfxlib import *
# opening: the book settles (soft: a voice runs underneath)
add(whoosh(.6,300,1000,600,.4,1.0),.03,.012); add(thud(88,42,.3,.15,14),.45,.03)
# lens closes on the Arabic title, slides to the English one
add(whoosh(.6,240,1100,450,.5,1.0),2.45,.026); add(click(1),3.0,.016)
add(scrape(.45),3.65,.012); add(click(1),4.1,.014)
# hero: the two discs part, turn, and lock into register
add(whoosh(.7,200,900,400,.5,1.0),5.0,.028); add(click(1),5.75,.014)
for i in range(18):
    u=i/17; add(tick(1),6.2+1.4*(1-(1-u)**1.5),.009+.004*u,(-.6 if i%2 else .6)*(1-u))
add(whoosh(.9,200,1500,500,.7,1.0),6.95,.03)
add(thud(92,42,.35,.2,12),7.7,.085); add(slap(),7.7,.026); add(shimmer(.8,6400,.5),7.95,.014)
# translator lens, spine, three-quarter view
add(whoosh(.6,220,900,400,.5,1.0),10.15,.025); add(click(1),10.75,.014)
add(flip(.6),11.75,.026); add(flip(.6),13.35,.024); add(click(1),13.95,.014)
# end card
add(whoosh(1.0,180,900,350,.55,1.0),15.0,.032); add(thud(84,40,.35,.15,12),15.95,.05); add(click(1),17.0,.02)
master('sfx.wav')
