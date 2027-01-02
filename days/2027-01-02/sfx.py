import os; os.environ.setdefault('SFXT','18')
import sys; sys.path.insert(0,'../../tools'); from sfxlib import *
# opening: soft cloth brush (a voice runs underneath)
add(whoosh(.6,300,1000,600,.4,1.0),.03,.012)
# the lettered band is pulled along
for a in (2.4,4.4,8.75,10.45,12.3,13.65): add(whoosh(.6,260,1200,450,.5,1.0),a,.022)
# hero: winding up, then one long pull
for i in range(12): add(tick(1),4.7+1.2*(i/11)**.8,.011,(-.4 if i%2 else .4))
add(scratch(1.0),4.9,.006)
add(whoosh(.8,240,2200,500,.55,1.0),6.45,.045); add(flip(.6),6.6,.024)
add(thud(94,42,.35,.2,12),7.25,.085); add(slap(),7.25,.028); add(shimmer(.8,6400,.5),7.5,.012)
# page 21 slides up, then away
add(flip(.5),10.65,.028); add(slap(),11.15,.014)
# end card: pass over pass
for i in range(8): add(whoosh(.5,220,1000,380,.5,1.0),14.75+i*.07,.012,(-.5 if i%2 else .5))
add(thud(84,40,.35,.15,12),15.75,.05); add(click(1),16.7,.02)
master('sfx.wav')
