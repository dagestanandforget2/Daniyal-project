import os; os.environ.setdefault('SFXT','18')
import sys; sys.path.insert(0,'../../tools'); from sfxlib import *
# opening: the book turns in (kept light: a voice runs underneath)
w=whoosh(.5,300,1000,600,.4,1.0); add(w,0.05,.02,sweep(w,-.3,.2))
add(whoosh(.5,260,1300,500,.5,1.0),2.45,.045); txt(2.6,.05)
# hero: pull back, the book swings on an arc; eight shutter clicks, then the exposures fold back in
add(whoosh(.5,260,1100,500,.5,1.0),4.4,.045); txt(4.6,.05)
caps=[4.75,4.98,5.2,5.4,5.6,5.8,6.05,6.35]
for i,tt in enumerate(caps):
    p=-.6+1.2*i/7; add(click(1),tt,.06,p); add(tick(.7),tt+.012,.03,p)
w=whoosh(1.5,200,1300,400,.5,1.0); add(w,4.8,.045,sweep(w,-.5,.5))
add(whoosh(.4,700,1600,900,.6,1.0),6.45,.045)
add(clack(1),6.85,.1); add(thud(90,42,.4,.2,12),6.86,.17); add(slap(),6.85,.07)
add(shimmer(.8,6600,.5),6.9,.035)
# push-ins and turns
add(whoosh(.6,250,1300,500,.5,1.0),7.2,.045,-.2); txt(7.2,.045)
add(whoosh(.6,250,1300,500,.5,1.0),9.4,.045,.2); txt(9.4,.045)
add(whoosh(.6,250,1400,500,.5,1.0),11.2,.05,-.3); txt(11.35,.045)
add(whoosh(.6,250,1300,500,.5,1.0),13.1,.045,.3); txt(13.3,.045)
# end: the book lifts out, the print develops out of white
add(whoosh(.6,300,1600,600,.5,1.0),15.3,.05)
add(shimmer(1.0,6000,.5),15.6,.04); add(click(1),15.66,.05)
add(thud(80,40,.3,.12,14),16.4,.07)
master('sfx.wav')
