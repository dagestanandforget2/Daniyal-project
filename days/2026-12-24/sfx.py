import os; os.environ.setdefault('SFXT','18')
import sys; sys.path.insert(0,'../../tools'); from sfxlib import *
# opening: the book turns in (soft: a voice runs underneath)
w=whoosh(.6,300,1000,600,.4,1.0); add(w,0.05,.016,sweep(w,-.3,.1))
add(whoosh(.5,260,1300,500,.5,1.0),2.45,.032); txt(2.6,.035)
# hero: camera pulls back, a band of light sweeps the leaded glass and lights it piece by piece
add(whoosh(.7,200,1000,400,.5,1.0),4.45,.032)
add(shimmer(1.2,6200,.5),4.95,.018)
for i,tt in enumerate([5.05,5.3,5.55,5.8,6.05]): add(tick(),tt,.018,-.6+.3*i)
# the book spins one full turn and lands; the whole window flares
add(whoosh(.8,200,1500,500,.45,1.0),6.4,.045)
add(thud(92,42,.35,.2,12),7.25,.1); add(slap(),7.25,.035); add(shimmer(.7,6600,.5),7.3,.022)
# push-ins and turns
add(whoosh(.6,220,900,400,.5,1.0),8.2,.03); txt(8.6,.032)
add(whoosh(.6,250,1300,500,.5,1.0),10.1,.032,-.3); txt(10.65,.032)
add(whoosh(.7,250,1100,450,.5,1.0),11.95,.035); txt(12.45,.028)
add(flip(.6),13.8,.028); txt(14.3,.028)
# end: a dark blind drops, the leaded star turns in and its kites light one by one
add(whoosh(.7,200,900,350,.5,1.0),15.25,.035); add(thud(85,40,.3,.15,13),16.0,.06)
for k in range(8): add(tick(),15.9+k*.09,.012,-.5+k*.13)
add(click(1),17.3,.028)
master('sfx.wav')
