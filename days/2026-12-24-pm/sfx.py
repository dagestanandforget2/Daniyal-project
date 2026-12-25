import os; os.environ.setdefault('SFXT','18')
import sys; sys.path.insert(0,'../../tools'); from sfxlib import *
# opening: the book turns in (soft: a voice runs underneath)
w=whoosh(.6,300,1000,600,.4,1.0); add(w,0.05,.014,sweep(w,-.3,.1))
add(whoosh(.5,260,1300,500,.5,1.0),2.5,.03); txt(2.65,.03)
# hero: camera pulls back, muqarnas tiers drop in from the top, one knock per tier
add(whoosh(.7,200,1000,400,.5,1.0),4.5,.03)
for j in range(8): add(clack(.8),4.75+j*.27+.3,.022,-.5+.14*j)
add(scratch(.5),6.3,.012)
# the book spins one full turn under the vault and lands
add(whoosh(.8,200,1500,500,.45,1.0),6.95,.045)
add(thud(92,42,.35,.2,12),7.8,.1); add(slap(),7.8,.03); add(shimmer(.7,6400,.5),7.85,.02)
# push-ins and turns
add(whoosh(.6,220,900,400,.5,1.0),8.25,.03); txt(8.65,.03)
add(whoosh(.6,250,1300,500,.5,1.0),10.15,.03,-.3); txt(10.7,.03)
add(whoosh(.7,250,1100,450,.5,1.0),12.0,.034); txt(12.5,.028)
add(flip(.6),13.85,.028); txt(14.35,.028)
# end: the cobalt panel drops over everything
add(whoosh(.7,200,900,350,.5,1.0),15.25,.035); add(thud(85,40,.3,.15,13),15.95,.06)
add(click(1),17.3,.026)
master('sfx.wav')
