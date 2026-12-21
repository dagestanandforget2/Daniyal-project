import os; os.environ.setdefault('SFXT','18')
import sys; sys.path.insert(0,'../../tools'); from sfxlib import *
# opening: the book turns in on the hanging pan (light: a voice runs underneath)
w=whoosh(.5,300,1000,600,.4,1.0); add(w,0.05,.02,sweep(w,-.3,.2))
add(whoosh(.5,260,1300,500,.5,1.0),2.45,.045); txt(2.6,.05)
# hero: pull back, four brass weights drop onto the right pan, the beam rocks and locks level
add(whoosh(.7,220,1100,450,.5,1.0),4.45,.05); txt(4.62,.05)
for i,tt in enumerate([5.0,5.38,5.7,5.96]):
    add(whoosh(.35,700,2200,900,.7,1.2),tt-.36,.03,.5)
    add(clack(1),tt,.09-.01*i,.45); add(thud(110,55,.25,.15,18),tt,.06,.4)
for i,tt in enumerate([6.12,6.3,6.45,6.58]):
    add(tick(.7),tt,.03,-.2+i*.1)
add(clack(1),6.75,.1); add(thud(90,42,.4,.2,12),6.76,.16); add(slap(),6.75,.06)
add(shimmer(.8,6600,.5),6.8,.035)
# push-ins and turns
add(whoosh(.6,250,1300,500,.5,1.0),7.1,.045,-.2); txt(7.2,.045)
add(whoosh(.6,250,1300,500,.5,1.0),9.45,.045,.2); txt(9.45,.045)
add(whoosh(.6,250,1400,500,.5,1.0),11.5,.045,-.3); txt(11.45,.045)
add(whoosh(.6,250,1300,500,.5,1.0),13.5,.045,.3); txt(13.45,.045)
# end: the book lifts off, the beam swings, the chalk panel rises, the small beam settles level
add(whoosh(.7,300,1600,600,.5,1.0),15.25,.05)
add(whoosh(.6,200,900,400,.5,1.0),15.75,.035)
add(shimmer(1.0,6000,.5),16.0,.03); add(click(1),17.0,.05)
add(thud(80,40,.3,.12,14),17.0,.05)
master('sfx.wav')
