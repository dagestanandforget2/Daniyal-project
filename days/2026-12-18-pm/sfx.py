import os; os.environ.setdefault('SFXT','18')
import sys; sys.path.insert(0,'../../tools'); from sfxlib import *
# opening: the book turns in over the marbled sheet (kept light: a voice runs underneath)
w=whoosh(.5,300,1000,600,.4,1.0); add(w,0.05,.02,sweep(w,-.3,.2))
txt(2.6,.05); add(whoosh(.5,260,1300,500,.5,1.0),2.45,.045)
# hero: the camera pulls back, six drops land on the bath, a comb rakes the sheet, the book hops and locks
add(whoosh(.5,260,1100,500,.5,1.0),4.4,.045); txt(4.75,.05)
for tt,p in ((4.82,0),(5.0,-.5),(5.14,.5),(5.28,0),(5.4,-.4),(5.5,.4)): add(click(.9),tt,.05,p); add(tick(.6),tt+.01,.025,p)
add(scrape(.85),5.72,.035)
w=whoosh(.9,200,1200,400,.5,1.0); add(w,5.7,.05)
add(whoosh(.3,600,1500,800,.4,1.0),6.28,.04)
add(clack(1),6.6,.1); add(thud(90,42,.4,.2,12),6.61,.17); add(slap(),6.6,.07)
add(shimmer(.8,6600,.5),6.65,.035)
# turns: spine, back, front, 3/4
add(whoosh(.6,250,1400,500,.5,1.0),7.1,.05,-.3); txt(7.4,.05)
add(whoosh(.6,250,1300,500,.5,1.0),9.3,.05,.3); txt(9.45,.05)
add(whoosh(.6,250,1300,500,.5,1.0),11.3,.05,-.3); txt(11.45,.05)
add(whoosh(.5,250,1200,500,.5,1.0),13.6,.04,.2); txt(13.75,.04)
# end: the book lifts out, the green board closes down, the card settles
add(whoosh(.6,300,1600,600,.5,1.0),15.35,.05)
add(thud(80,40,.3,.12,14),15.75,.09); add(slap(),15.74,.04)
add(click(1),16.7,.03)
master('sfx.wav')
