import os; os.environ.setdefault('SFXT','18')
import sys; sys.path.insert(0,'../../tools'); from sfxlib import *
# soft opening turn-in
w=whoosh(.5,300,1200,600,.4,1.0); add(w,0.05,.035,sweep(w,-.3,.2))
add(whoosh(.5,260,1300,500,.5,1.0),2.35,.06); txt(2.55)
# hero: the book tips back, the year ruler draws, the counter steps through the 13 printed dates
add(whoosh(.6,240,1300,500,.5,1.0),4.6,.07)
add(scratch(.45),4.85,.04)
YR=[157,161,198,219,234,240,241,256,264,277,283,310,316]
ST=[5.3+1.15*(1-(1-i/12)**1.25) for i in range(13)]; ST[12]=6.5
for i,s in enumerate(ST[:-1]): add(tick(.8),s,.05,(-.2+.4*i/12))
add(thud(90,42,.4,.2,12),6.5,.24); add(slap(),6.49,.11); add(shimmer(.9,6400,.5),6.5,.06)
w=whoosh(.75,220,1800,500,.55,1.0); add(w,6.8,.09,sweep(w,.3,-.3))
add(thud(85,40,.35,.15,13),7.6,.16); txt(7.95)
for b in (10.4,12.5): add(whoosh(.4,400,1600,600,.35,1.0),b-.1,.055); txt(b+.3)
add(whoosh(.55,300,1500,600,.5,1.0),14.85,.06)
add(whoosh(.5,250,1200,500,.5,1.0),15.3,.07)
for i in range(13): add(tick(.6),15.85+i*.04,.035)
add(click(1),16.9,.06)
master('sfx.wav')
