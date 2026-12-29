import os; os.environ.setdefault('SFXT','18')
import sys; sys.path.insert(0,'../../tools'); from sfxlib import *
def patter(t0,dur,n,g):   # many small pins sliding: soft irregular ticks
    for i in range(n): add(tick(.6+.4*rng.random()),t0+dur*(i+rng.random())/n,g*(.6+.5*rng.random()),rng.uniform(-.5,.5))
w=whoosh(.6,300,1000,600,.4,1.0); add(w,.05,.012,sweep(w,-.3,.1)); patter(.3,.8,9,.006)
add(whoosh(.5,260,1200,500,.5,1.0),2.4,.026); txt(2.65,.022)
# hero: the photo opens into pins, the wall ripples to the title, the photo grows back
add(whoosh(.7,200,900,400,.5,1.0),4.4,.026)
add(thud(90,42,.3,.15,13),5.15,.05); patter(5.15,.75,26,.014)
patter(6.4,.85,30,.013); add(shimmer(.9,6200,.4),6.4,.010)
patter(8.3,.4,14,.012); add(whoosh(.6,220,1300,450,.5,1.0),8.35,.032)
add(thud(92,42,.35,.2,12),9.0,.08); add(slap(),9.0,.024); patter(9.05,.6,9,.007)
add(whoosh(.5,240,1000,400,.5,1.0),10.15,.026); txt(10.4,.022)
add(whoosh(.5,240,1000,400,.5,1.0),11.75,.024); txt(12.0,.022)
add(flip(.6),13.3,.026); txt(13.5,.022)
# end: the two panels close on a band of pins
add(whoosh(.7,200,900,350,.5,1.0),15.0,.03); add(thud(84,40,.3,.15,13),15.65,.045); patter(15.7,1.0,12,.006); add(click(1),16.4,.02)
master('sfx.wav')
