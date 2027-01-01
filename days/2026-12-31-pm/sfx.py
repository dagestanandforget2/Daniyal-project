import os; os.environ.setdefault('SFXT','18')
import sys; sys.path.insert(0,'../../tools'); from sfxlib import *
# opening: the book settles (soft: a voice runs underneath)
add(whoosh(.7,300,1000,500,.4,1.0),.03,.012); add(thud(88,42,.3,.15,14),.42,.03)
add(whoosh(.6,240,1100,450,.5,1.0),2.45,.024)
# hero: the camera steps aside and the cover comes apart
add(whoosh(1.4,180,700,300,.5,1.0),4.7,.03)
for i in range(12): add(tick(1),5.0+.085*i,.008,(-.5 if i%2 else .5))
add(whoosh(1.2,200,1500,450,.8,1.0),6.6,.03)
for i in range(12): add(click(1),6.95+.062*i,.008+.0006*i,(.5 if i%2 else -.5)*(1-i/12))
add(thud(92,42,.35,.2,12),7.75,.085); add(slap(),7.75,.026); add(shimmer(.8,6400,.5),8.1,.013)
# close looks and the spine
add(whoosh(.6,220,900,400,.5,1.0),9.0,.024); add(whoosh(.6,260,1000,420,.5,1.0),10.5,.022)
add(flip(.6),12.0,.025); add(flip(.6),13.35,.023)
# end card: the lozenges drop away, the star lines up
for i in range(9): add(click(1),15.15+.045*i,.009,(-.4 if i%2 else .4))
add(whoosh(.9,300,800,180,.4,1.0),15.1,.03); add(thud(84,40,.35,.15,12),16.1,.05); add(click(1),17.0,.018)
master('sfx.wav')
