import os; os.environ.setdefault('SFXT','18')
import sys; sys.path.insert(0,'../../tools'); from sfxlib import *
# opening: the book turns in (light: a voice runs underneath)
w=whoosh(.5,300,1000,600,.4,1.0); add(w,0.05,.02,sweep(w,-.3,.2))
add(whoosh(.5,260,1300,500,.5,1.0),2.45,.045); txt(2.6,.05)
# hero: pull back, the compass draws the circle, the star snaps in, the lattice spreads, the book spins and lands
add(whoosh(.7,220,1100,450,.5,1.0),4.45,.05); txt(4.62,.05)
add(scratch(.95),4.75,.05,sweep(scratch(.95),-.4,.4))
for i,tt in enumerate([5.75,5.86,5.97,6.08]):
    add(tick(.8),tt,.035,-.3+i*.2)
add(whoosh(.6,400,1800,700,.6,1.1),6.0,.04)
add(clack(1),6.62,.1); add(thud(90,42,.4,.2,12),6.63,.15); add(slap(),6.62,.06)
add(shimmer(.9,6600,.5),6.7,.035)
# push-ins and turns
add(whoosh(.6,250,1300,500,.5,1.0),7.1,.045,-.2); txt(7.2,.045)
add(whoosh(.6,250,1300,500,.5,1.0),9.45,.045,.2); txt(9.45,.045)
add(whoosh(.6,250,1400,500,.5,1.0),11.55,.045,-.3); txt(11.5,.045)
add(whoosh(.6,250,1300,500,.5,1.0),13.5,.045,.3); txt(13.45,.045)
# end: the oxblood disc opens, the gold star draws round the logo
add(whoosh(.7,300,1600,600,.5,1.0),15.2,.05)
add(scratch(.8),15.8,.03)
add(shimmer(1.0,6000,.5),16.0,.03); add(click(1),16.5,.05)
add(thud(80,40,.3,.12,14),16.5,.05)
master('sfx.wav')
