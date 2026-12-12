import os; os.environ.setdefault('SFXT','18')
import sys; sys.path.insert(0,'../../tools'); from sfxlib import *
add(rumble(18.4),.1,.06)
w=whoosh(.55,300,1600,600,.45,1.0); add(w,0.0,.14,sweep(w,-.3,.2))
add(thud(94,44,.3,.2,12),1.05,.08)
add(whoosh(.6,260,1400,500,.6,1.0),2.4,.12); txt(2.6)
# hero: the iris winds shut (ratcheting ticks), clicks closed, snaps open
for k,tt in enumerate([4.8,5.0,5.15,5.27,5.37,5.45,5.51]): add(tick(.8),tt,.12+.02*k,(.3,-.3)[k%2])
wl=whoosh(.8,200,1200,400,.6,1.0); add(wl,4.8,.1,sweep(wl,.3,-.3))
add(click(1.3),5.55,.32); add(clack(),5.56,.2)
add(slap(),5.7,.28); add(thud(84,40,.45,.3,12),5.72,.4)
we=whoosh(.7,300,2000,600,.4,1.0); add(we,5.68,.15,sweep(we,-.4,.4))
add(shimmer(1.4,6800,.4),5.8,.06); txt(6.0)
for b in (8.5,10.6,12.75):
    add(tick(.7),b-.2,.12); add(click(1.2),b,.24); add(whoosh(.35,400,1800,600,.3,1.0),b+.02,.1); txt(b+.3)
# end card: the iris closes for good
for k,tt in enumerate([15.1,15.2,15.3,15.38]): add(tick(.7),tt,.12,(.3,-.3)[k%2])
add(click(1.2),15.45,.3); add(thud(90,42,.35,.2,12),15.47,.18)
add(shimmer(1.2,6000,.4),15.6,.05)
add(click(1),16.2,.15)
master('sfx.wav')
