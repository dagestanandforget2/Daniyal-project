import os; os.environ.setdefault('SFXT','18')
import sys; sys.path.insert(0,'../../tools'); from sfxlib import *
w=whoosh(.5,300,1300,600,.4,1.0); add(w,0.05,.05,sweep(w,-.3,.2))
add(whoosh(.55,260,1300,500,.5,1.0),2.35,.08); txt(2.55)
# hero: the cover becomes a sliding puzzle
add(whoosh(.6,250,1400,500,.5,1.0),4.6,.08); add(click(1),4.76,.1)
add(whoosh(.35,500,2000,800,.4,1.0),4.8,.06,.3)
for k in range(8): add(tick(.8),5.02+k*.1,.08,(-.2 if k%2 else .2))
gaps=[.13,.12,.11,.1,.09,.08,.075,.07]; tt=6.0
for g in gaps: add(clack(.8),tt+.08,.07); tt+=g
add(whoosh(.25,400,1800,700,.4,1.0),6.78,.07)
add(thud(90,42,.4,.2,12),7.0,.26); add(slap(),6.99,.12); txt(7.05)
for b in (8.0,10.4,12.5): add(whoosh(.4,400,1600,600,.35,1.0),b,.07); txt(b+.35)
add(whoosh(.6,220,1100,400,.6,1.0),15.3,.09)
for i in range(12): add(tick(.6),15.5+i*.045,.05)
add(click(1),16.8,.08)
master('sfx.wav')
