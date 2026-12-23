import os; os.environ.setdefault('SFXT','18')
import sys; sys.path.insert(0,'../../tools'); from sfxlib import *
# opening: the book turns in (soft: a voice runs underneath)
w=whoosh(.6,300,1000,600,.4,1.0); add(w,0.05,.018,sweep(w,-.3,.1))
add(whoosh(.5,260,1300,500,.5,1.0),2.45,.035); txt(2.6,.04)
# hero: camera pulls back, two marble pillars rise out of the floor, a gold arch is drawn between them
add(whoosh(.7,200,1000,400,.5,1.0),4.4,.035)
add(scrape(.5),4.8,.03,-.4); add(thud(80,38,.35,.15,12),5.28,.08,-.3)
add(scrape(.5),4.95,.03,.4); add(thud(80,38,.35,.15,12),5.43,.09,.3); add(clack(1),5.44,.04,.3)
add(scratch(.6),5.52,.025); add(shimmer(.6,6400,.4),5.9,.02)
# the book spins one full turn under the arch and lands
add(whoosh(.8,200,1500,500,.45,1.0),6.3,.05)
add(thud(92,42,.35,.2,12),7.1,.11); add(slap(),7.1,.04); add(shimmer(.7,6600,.5),7.15,.025)
# pillars sink, push-ins and turns
add(whoosh(.6,220,900,400,.5,1.0),8.1,.03); txt(8.6,.035)
add(whoosh(.6,250,1300,500,.5,1.0),10.1,.035,-.3); txt(10.65,.035)
add(whoosh(.7,250,1100,450,.5,1.0),11.95,.04); txt(12.45,.03)
add(flip(.6),13.8,.03); txt(14.3,.03)
# end: the arched doorway opens, pillars rise, the arch is drawn over the logo
add(whoosh(.7,200,900,350,.5,1.0),15.25,.04); add(thud(85,40,.3,.15,13),16.32,.07); add(scratch(.5),16.4,.02)
add(click(1),17.3,.03)
master('sfx.wav')
