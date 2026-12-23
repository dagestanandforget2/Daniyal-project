import os; os.environ.setdefault('SFXT','18')
import sys; sys.path.insert(0,'../../tools'); from sfxlib import *
# opening: the book turns in (soft: a voice runs underneath)
w=whoosh(.6,300,1000,600,.4,1.0); add(w,0.05,.018,sweep(w,-.3,.1))
add(whoosh(.5,260,1300,500,.5,1.0),2.45,.035); txt(2.6,.04)
# hero: kraft sheet rises, flaps fold, twine ties, postmark stamps
add(whoosh(.7,200,1100,400,.5,1.0),4.45,.04)
add(scrape(.3),4.95,.035,-.4); add(slap(),5.3,.05,-.3)
add(scrape(.3),5.12,.035,.4); add(slap(),5.48,.05,.3)
add(scratch(.25),5.58,.03); add(tick(.8),5.85,.03)
add(thud(90,42,.38,.25,11),6.02,.15); add(clack(1),6.03,.06); add(slap(),6.02,.05)
# untie, open, spin and land
add(click(1),6.95,.035); add(flip(.5),7.02,.03)
add(whoosh(.8,200,1500,500,.45,1.0),7.4,.05)
add(thud(92,42,.35,.2,12),8.12,.1); add(clack(1),8.14,.05,.2); add(shimmer(.7,6600,.5),8.15,.025)
# push-ins and turns
add(whoosh(.6,250,1300,500,.5,1.0),8.25,.035,.3); txt(8.6,.035)
add(whoosh(.6,250,1300,500,.5,1.0),10.1,.035,-.3); txt(10.65,.035)
add(whoosh(.7,250,1100,450,.5,1.0),11.95,.04); txt(12.45,.03)
add(flip(.6),13.8,.03); txt(14.3,.03)
# end: kraft sheet slides up, postmark stamps round the logo
add(whoosh(.7,200,900,350,.5,1.0),15.25,.04); add(thud(85,40,.3,.15,13),15.92,.09); add(slap(),15.93,.04)
add(click(1),17.3,.03)
master('sfx.wav')
