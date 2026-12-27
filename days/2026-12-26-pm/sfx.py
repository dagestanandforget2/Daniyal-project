import os; os.environ.setdefault('SFXT','18')
import sys; sys.path.insert(0,'../../tools'); from sfxlib import *
# opening: the book turns in (soft: a voice runs underneath)
w=whoosh(.6,300,1000,600,.4,1.0); add(w,0.05,.012,sweep(w,-.3,.1))
add(whoosh(.5,260,1300,500,.5,1.0),2.5,.028); txt(2.65,.028)
# hero: camera pulls back; the copper and plum lines are cut round the book (a fine stylus scratch)
add(whoosh(.6,200,900,400,.5,1.0),4.45,.026)
add(scratch(1.3),4.65,.03,-.2); add(scratch(1.2),5.05,.026,.2)
# the vignette border closes
add(scratch(.7),5.65,.022); add(tick(1),6.4,.03); add(click(1),6.42,.02)
# the book spins one full turn and lands
add(whoosh(.8,200,1500,500,.45,1.0),6.85,.038)
add(thud(92,42,.35,.2,12),7.7,.09); add(slap(),7.7,.028); add(shimmer(.7,6400,.5),7.75,.016)
# push-ins and turns
add(whoosh(.6,220,900,400,.5,1.0),8.2,.028); txt(8.6,.028)
add(flip(.6),10.05,.026); txt(10.5,.026)
add(flip(.6),11.95,.026); txt(12.45,.026)
add(whoosh(.6,250,1100,500,.5,1.0),13.85,.028); txt(14.3,.026)
# end card
add(whoosh(.7,200,900,350,.5,1.0),15.3,.032)
add(scratch(1.0),15.9,.018)
add(click(1),17.3,.024)
master('sfx.wav')
