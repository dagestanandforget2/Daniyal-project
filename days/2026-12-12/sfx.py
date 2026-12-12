import os; os.environ.setdefault('SFXT','18')
import sys; sys.path.insert(0,'../../tools'); from sfxlib import *
add(rumble(18.4),.1,.05)
w=whoosh(.55,300,1600,600,.45,1.0); add(w,0.0,.14,sweep(w,-.3,.2))
add(thud(94,44,.3,.2,12),1.05,.07)
add(whoosh(.6,260,1400,500,.6,1.0),2.4,.12); txt(2.6)
# hero: vol. 2 drops into registration, then the blink comparator
add(whoosh(.4,350,2000,700,.75,1.0),4.72,.15)
add(slap(),5.1,.26); add(thud(82,40,.4,.25,12),5.12,.3); add(clack(.6),5.13,.12)
txt(5.2)
for k,tt in enumerate([5.5,5.76,5.97,6.14,6.28,6.4,6.52,6.95,7.35,7.75,8.05]):
    add(click(1),tt,.22,(-.25 if k%2 else .25)); add(tick(.6),tt+.01,.08)
add(whoosh(.35,500,2400,900,.7,1.0),6.48,.13); add(thud(110,50,.25,.2,16),6.63,.16); txt(6.45)
# spines
add(whoosh(.7,250,1300,500,.5,1.0),8.1,.13); add(scrape(.5),8.4,.06); txt(8.45)
add(whoosh(.7,250,1300,500,.5,1.0),10.5,.13); txt(10.8)
add(whoosh(.6,300,1300,500,.5,1.0),12.75,.12); add(thud(90,44,.3,.15,13),13.2,.1); txt(13.0)
we=whoosh(.45,300,1700,600,.6,1.0); add(we,14.95,.14)
add(slap(),15.38,.2); add(thud(90,42,.35,.2,12),15.4,.16)
add(click(1),16.3,.2); add(tick(.6),17.1,.1)
master('sfx.wav')
