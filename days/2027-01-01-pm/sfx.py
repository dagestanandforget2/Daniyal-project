import os; os.environ.setdefault('SFXT','18')
import sys; sys.path.insert(0,'../../tools'); from sfxlib import *
# opening: the book settles on the water (soft: a voice runs underneath)
add(whoosh(.7,300,900,400,.4,1.0),.05,.012); add(thud(84,40,.3,.1,14),.34,.03)
add(whoosh(.6,240,1000,420,.5,1.0),2.5,.022)
# hero: leap, the world rolls half a turn, splash
add(whoosh(.45,300,1300,700,.4,.9),4.9,.03)
add(whoosh(1.5,160,720,260,.55,1.0),5.05,.036)
add(flip(.6),5.35,.02); add(flip(.6),5.85,.022)
add(thud(90,40,.4,.2,11),6.6,.085); add(whoosh(.7,900,2600,500,.15,.7),6.58,.04); add(shimmer(.8,5600,.5),6.75,.014)
for i in range(10): add(click(1),6.95+.07*i+.02*(i%3),.008*(1-i/12),(.5 if i%2 else -.5))
# close looks and the spine
add(whoosh(.6,220,900,400,.5,1.0),8.6,.022); add(whoosh(.6,260,1000,420,.5,1.0),10.2,.02)
add(flip(.6),11.75,.024); add(flip(.6),13.35,.022)
# end card: the water rises
add(whoosh(1.2,180,900,260,.5,.9),15.0,.036); add(thud(80,38,.35,.1,12),16.0,.045); add(click(1),17.0,.018)
master('sfx.wav')
