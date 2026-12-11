import os; os.environ.setdefault('SFXT','18')
import sys; sys.path.insert(0,'../../tools'); from sfxlib import *
add(rumble(18.4),.1,.06)
w=whoosh(.55,300,1600,600,.45,1.0); add(w,0.0,.14,sweep(w,-.3,.2))
add(thud(94,44,.3,.2,12),1.05,.08)
add(whoosh(.6,260,1400,500,.6,1.0),2.4,.12); txt(2.6)
# hero: black rubbing paper drops on, gold wax rubs the cover up, paper whipped off
wd=whoosh(.35,400,1800,700,.7,1.0); add(wd,4.68,.12)
add(slap(),5.0,.24); add(thud(80,40,.3,.15,13),5.02,.12)
n=11
for k in range(n):
    tt=5.05+2.15*k/n; add(scratch(.2),tt,.22,(-.5 if k%2==0 else .5))
txt(5.0)
ww=whoosh(.45,250,2200,900,.85,1.0); add(ww,7.3,.18,sweep(ww,-.2,.6))
add(slap(),7.5,.3); add(thud(86,40,.45,.3,12),7.52,.42)
add(shimmer(1.4,6800,.4),7.55,.07); txt(7.5)
add(whoosh(.6,300,1300,500,.5,1.0),8.35,.12); txt(8.65)
add(whoosh(.7,250,1300,500,.5,1.0),10.6,.13); txt(10.8)
add(whoosh(.6,300,1300,500,.5,1.0),12.8,.12); txt(12.95)
we=whoosh(.45,300,1700,600,.6,1.0); add(we,14.95,.14)
add(slap(),15.38,.22); add(thud(90,42,.35,.2,12),15.4,.18)
add(click(1),16.3,.2); add(tick(.6),17.1,.1)
master('sfx.wav')
