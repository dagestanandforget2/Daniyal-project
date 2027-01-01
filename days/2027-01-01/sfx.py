import os; os.environ.setdefault('SFXT','18')
import sys; sys.path.insert(0,'../../tools'); from sfxlib import *
# opening: the wheel eases round (soft: a voice runs underneath)
add(whoosh(.6,300,1000,600,.4,1.0),.03,.012)
for i in range(4): add(tick(1),.25+i*.14,.008,-.3)
add(whoosh(.6,240,1100,450,.5,1.0),2.45,.024)
# hero: the rings lift and turn, then drop home one by one
add(whoosh(.7,200,900,400,.5,1.0),4.6,.026)
for i in range(18):
    u=i/17; add(tick(1),5.0+1.5*u,.010,(-.5 if i%2 else .5))
for i in range(6): add(click(1),6.88+i*.07,.018+.003*i,(-.3 if i%2 else .3))
add(thud(94,42,.35,.2,12),7.3,.085); add(slap(),7.3,.028); add(shimmer(.8,6400,.5),7.55,.012)
add(whoosh(.6,220,1000,400,.5,1.0),8.45,.024); add(whoosh(.5,260,1100,450,.5,1.0),10.1,.02)
add(flip(.6),11.55,.026); add(flip(.5),12.85,.022); add(flip(.7),13.8,.026)
# end card: the pale wheel rolls up and meshes
add(whoosh(1.0,180,1000,350,.55,1.0),14.9,.032)
for i in range(8): add(tick(1),15.1+i*.09,.011,(-.6 if i%2 else .6))
add(thud(84,40,.35,.15,12),15.85,.05); add(click(1),16.7,.02)
master('sfx.wav')
