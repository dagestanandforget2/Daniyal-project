import os; os.environ.setdefault('SFXT','18')
import sys; sys.path.insert(0,'../../tools'); from sfxlib import *
# soft opening turn-in
w=whoosh(.5,300,1200,600,.4,1.0); add(w,0.05,.03,sweep(w,-.3,.2))
add(whoosh(.5,260,1300,500,.5,1.0),2.4,.055); txt(2.65)
# hero: the ink band slides in from the right, the title is written on right to left, then flies home
w=whoosh(.45,240,1400,500,.5,1.0); add(w,4.6,.07,sweep(w,.4,-.2))
add(scratch(1.0),4.95,.05,.25); add(scratch(.55),6.02,.045,.05)
w=whoosh(.45,300,1600,600,.5,1.0); add(w,6.7,.07)
add(thud(90,42,.38,.2,12),7.12,.22); add(slap(),7.11,.1); add(shimmer(.8,6400,.45),7.12,.05)
txt(7.45)
for b in (8.0,10.05,12.2): add(whoosh(.4,400,1600,600,.35,1.0),b-.45,.05); txt(b)
add(whoosh(.55,300,1500,600,.5,1.0),13.55,.06)
w=whoosh(.6,250,1300,500,.5,1.0); add(w,15.3,.07,sweep(w,.5,-.5))
add(click(1),17.0,.05)
master('sfx.wav')
