import os; os.environ.setdefault('SFXT','18')
import sys; sys.path.insert(0,'../../tools'); from sfxlib import *
# opening: the hanging book turns in (soft: a voice runs underneath)
add(whoosh(.7,280,900,500,.4,1.0),.05,.012)
add(whoosh(.5,260,1200,500,.5,1.0),2.45,.024); txt(2.8,.024)
# the camera orbits and eight more volumes appear behind volume nine
add(whoosh(.7,200,900,400,.5,1.0),4.3,.024)
w=whoosh(1.1,220,1300,450,.5,1.0); add(w,4.85,.034,sweep(w,.4,-.4))
# the wave: soft air on the slow swings, each a little closer than the last
for tt,p in [(5.95,-.3),(6.6,.3),(7.2,-.25),(7.75,.25),(8.25,-.2),(8.7,.2)]: add(whoosh(.55,200,700,320,.5,1.0),tt,.017,p)
# all nine fall plumb together
add(thud(92,42,.35,.2,12),9.25,.085); add(slap(),9.25,.026); add(clack(1),9.27,.02); add(shimmer(.8,6400,.5),9.35,.014)
# orbit to the other end, push in, pull back
w=whoosh(1.0,220,1100,400,.5,1.0); add(w,11.25,.03,sweep(w,-.4,.4)); txt(11.85,.022)
add(whoosh(.5,240,1000,400,.5,1.0),12.5,.022)
add(whoosh(.7,220,900,380,.5,1.0),13.85,.026)
# the beam lowers
add(whoosh(.8,240,800,260,.5,1.0),15.25,.03); add(thud(84,40,.35,.15,12),15.85,.04)
add(click(1),16.45,.02)
master('sfx.wav')
