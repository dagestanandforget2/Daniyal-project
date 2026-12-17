import os; os.environ.setdefault('SFXT','18')
import sys; sys.path.insert(0,'../../tools'); from sfxlib import *
# opening: the hanging book turns in, a soft chain creak (kept quiet: a voice runs underneath)
w=whoosh(.5,300,1100,600,.4,1.0); add(w,0.05,.025,sweep(w,-.3,.2))
add(tick(.6),0.35,.025,.1); add(tick(.5),0.62,.02,.1)
add(whoosh(.5,260,1300,500,.5,1.0),2.4,.05); txt(2.6)
add(whoosh(.5,260,1200,500,.5,1.0),4.45,.05)
# hero: a gust flips the book a full turn over its bracket
w=whoosh(.9,200,1500,400,.55,1.0); add(w,4.65,.08,sweep(w,.5,-.4))
add(scrape(.3),4.75,.035); add(flip(.6),5.2,.06); add(flip(.5),5.65,.05)
add(clack(1),6.18,.12); add(thud(90,42,.4,.2,12),6.2,.22); add(slap(),6.19,.08)
for k,tt in enumerate((6.32,6.48,6.66,6.88)): add(tick(.8-k*.15),tt,.04,.15)
add(shimmer(.8,6400,.5),6.25,.04); txt(6.55)
# twists: front -> back -> front -> spine
add(whoosh(.6,250,1400,500,.5,1.0),7.3,.06,-.3); txt(7.95)
add(whoosh(.5,250,1300,500,.5,1.0),10.15,.05,.3); txt(10.5)
add(whoosh(.5,250,1300,500,.5,1.0),12.7,.05,-.3); txt(13.0)
# end: the book is lifted away, the sign board drops in on chains
add(whoosh(.5,300,1600,600,.5,1.0),15.25,.06)
add(whoosh(.5,1200,500,250,.5,1.0),15.55,.06)
add(clack(.8),16.05,.08); add(thud(80,40,.3,.12,14),16.06,.1)
add(tick(.6),16.3,.03,-.4); add(tick(.6),16.4,.03,.4)
add(click(1),17.0,.04)
master('sfx.wav')
