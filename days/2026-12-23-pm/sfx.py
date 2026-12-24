import os; os.environ.setdefault('SFXT','18')
import sys; sys.path.insert(0,'../../tools'); from sfxlib import *
# opening: the book turns in (soft, a voice runs underneath)
w=whoosh(.6,300,1000,600,.4,1.0); add(w,0.05,.016,sweep(w,-.3,.1))
add(whoosh(.5,260,1300,500,.5,1.0),2.5,.03); txt(2.65,.035)
# hero: book sinks, page rises, bar magnifier drops and steps down the lines
add(whoosh(.6,220,1000,420,.5,1.0),4.4,.035); add(slap(),5.02,.04)
add(clack(1),5.45,.05); add(thud(90,44,.3,.2,12),5.45,.07)
for tt in (5.95,6.35,6.85,7.2,7.55): add(tick(.8),tt,.03)
add(whoosh(.5,300,1400,600,.4,1.0),7.55,.03,.4); add(slap(),8.12,.04)
# book spins up and lands
add(whoosh(.8,200,1500,500,.45,1.0),8.05,.045)
add(thud(92,42,.35,.2,12),8.9,.1); add(clack(1),8.92,.045,.2); add(shimmer(.7,6600,.5),8.93,.022)
# push-ins and turns
add(whoosh(.6,250,1300,500,.5,1.0),9.0,.03,-.3); txt(9.25,.03)
add(whoosh(.7,250,1100,450,.5,1.0),10.85,.035); txt(11.35,.03)
add(flip(.6),12.75,.03); txt(13.3,.03)
# end: indigo bar drops, opens to fill the screen
add(whoosh(.6,200,900,350,.5,1.0),14.95,.035); add(clack(1),15.3,.04); add(thud(85,40,.3,.15,13),15.7,.07)
add(click(1),17.2,.025)
master('sfx.wav')
