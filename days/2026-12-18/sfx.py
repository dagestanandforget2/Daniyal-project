import os; os.environ.setdefault('SFXT','18')
import sys; sys.path.insert(0,'../../tools'); from sfxlib import *
import numpy as np
def io_(x): x=min(1,max(0,x)); return 4*x**3 if x<.5 else 1-(-2*x+2)**3/2
# opening: the book turns in on the sundial floor (kept light: a voice runs underneath)
w=whoosh(.5,300,1000,600,.4,1.0); add(w,0.05,.022,sweep(w,-.3,.2))
txt(2.6); add(whoosh(.5,260,1300,500,.5,1.0),2.45,.05)
add(whoosh(.5,260,1200,500,.5,1.0),4.5,.05)
# hero: time-lapse day. wind back to dawn, sweep to dusk, the shadow ticks across each hour line
add(scrape(.3),4.72,.03)
w=whoosh(1.4,180,1300,350,.5,1.0); add(w,5.0,.07,sweep(w,-.6,.6))
ts=np.linspace(5.0,6.3,2000); az=-86+172*np.array([io_((t-5.0)/1.3) for t in ts])
for k in range(13):
    a=-90+k*15
    i=np.argmax(az>=a)
    if az[i]>=a and i>0: add(tick(.8 if k%3 else 1.0),ts[i],.045 if k%3 else .06,(a/90)*.6)
# whip back to noon and lock
add(whoosh(.45,1500,700,300,.4,1.0),6.32,.07)
for tt in (6.42,6.5,6.57,6.63): add(tick(.7),tt,.03)
add(clack(1),6.76,.11); add(thud(90,42,.4,.2,12),6.78,.2); add(slap(),6.77,.08)
add(shimmer(.9,6600,.5),6.8,.045); txt(6.85)
# turns: spine, back, front
add(whoosh(.6,250,1400,500,.5,1.0),8.05,.06,-.3); txt(8.5)
add(whoosh(.6,250,1300,500,.5,1.0),10.4,.06,.3); txt(10.85)
add(whoosh(.6,250,1300,500,.5,1.0),12.6,.06,-.3); txt(13.2)
# end: the book lifts out, night falls, the card settles
add(whoosh(.6,300,1600,600,.5,1.0),15.4,.06)
add(shimmer(1.0,6000,.4),15.9,.03)
add(thud(80,40,.3,.12,14),16.0,.06)
add(click(1),16.8,.035)
master('sfx.wav')
