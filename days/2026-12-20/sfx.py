import os; os.environ.setdefault('SFXT','18')
import sys; sys.path.insert(0,'../../tools'); from sfxlib import *
# opening: the book turns in inside the rings (kept light: a voice runs underneath)
w=whoosh(.5,300,1000,600,.4,1.0); add(w,0.05,.02,sweep(w,-.3,.2))
add(whoosh(.5,260,1300,500,.5,1.0),2.45,.045); txt(2.6,.05)
# hero: pull back, the three rings spin up on three axes, the book turns once
add(whoosh(.5,260,1100,500,.5,1.0),4.5,.045); txt(4.62,.05)
w=whoosh(1.6,180,1500,400,.55,1.0); add(w,4.75,.05,sweep(w,-.5,.5))
for i,tt in enumerate([4.9,5.12,5.3,5.46,5.6,5.73,5.85,5.97,6.1,6.25]):
    add(tick(.7),tt,.03,-.5+i*.1)
# lock: all three rings level and flat behind the book
add(clack(1),6.45,.1); add(thud(90,42,.4,.2,12),6.46,.16); add(slap(),6.45,.06)
add(shimmer(.8,6600,.5),6.5,.035)
# push-ins and turns
add(whoosh(.6,250,1300,500,.5,1.0),7.2,.045,-.2); txt(7.2,.045)
add(whoosh(.6,250,1300,500,.5,1.0),9.45,.045,.2); txt(9.45,.045)
add(whoosh(.6,250,1400,500,.5,1.0),11.25,.05,-.3); txt(11.4,.045)
add(whoosh(.6,250,1300,500,.5,1.0),13.3,.045,.3); txt(13.45,.045)
# end: the book drops away, the rings fly outward, a brass ring draws round the logo
add(whoosh(.7,300,1600,600,.5,1.0),15.3,.05)
add(shimmer(1.0,6000,.5),15.7,.035); add(click(1),16.5,.05)
add(thud(80,40,.3,.12,14),16.5,.06)
master('sfx.wav')
