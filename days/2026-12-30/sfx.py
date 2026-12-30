import os; os.environ.setdefault('SFXT','18')
import sys; sys.path.insert(0,'../../tools'); from sfxlib import *
# opening: the book settles on the drum (soft: a voice runs underneath)
w=whoosh(.6,300,1000,600,.4,1.0); add(w,0.03,.012,sweep(w,-.3,.1))
add(thud(88,42,.3,.15,14),.45,.03)
add(whoosh(.5,260,1300,500,.5,1.0),2.45,.026); add(click(1),2.95,.016)
# hero: the ring turns and forty slices follow, bottom to top (light ticks), then lock from the foot up
add(whoosh(.7,200,900,400,.5,1.0),4.5,.026)
add(scrape(2.3),4.85,.012)
for i in range(16):
    u=i/15; add(tick(1),4.95+2.1*(u-.09*np.sin(2*np.pi*u)),.011,-.5+u)
add(whoosh(1.0,200,1500,500,.5,1.0),6.6,.03)
for i in range(10): add(click(1),7.15+i*.083,.012+.0012*i)
add(thud(92,42,.35,.2,12),8.0,.085); add(slap(),8.0,.026); add(shimmer(.7,6400,.5),8.5,.014)
# push-ins and turns, each with the drum moving on a notch
for tt in (9.55,11.2): add(whoosh(.6,220,900,400,.5,1.0),tt,.025); add(click(1),tt+.5,.014)
add(flip(.6),12.7,.026); add(click(1),13.2,.014)
add(flip(.6),14.05,.024); add(click(1),14.6,.014)
# end card: the drum rises
add(whoosh(1.0,180,900,350,.55,1.0),15.25,.032); add(thud(84,40,.35,.15,12),16.2,.05); add(click(1),17.3,.02)
master('sfx.wav')
