import os; os.environ.setdefault('SFXT','18')
import sys; sys.path.insert(0,'../../tools'); from sfxlib import *
# opening: vol. 7 turns in (soft, a voice runs underneath)
w=whoosh(.5,300,1100,600,.4,1.0); add(w,0.05,.022,sweep(w,-.3,.2))
add(whoosh(.5,260,1300,500,.5,1.0),2.4,.045); txt(2.6)
# turn to the spine, then the six other spines fan out round it
add(whoosh(.5,260,1200,500,.5,1.0),4.45,.05,.3)
for k,tt in enumerate((4.98,5.14,5.30)):
    add(clack(.8),tt+.12,.05,-.35); add(clack(.8),tt+.14,.05,.35)
# hero: the drum spins up and stops dead on volume 1
w=whoosh(1.1,200,1700,400,.55,1.0); add(w,5.78,.08,sweep(w,-.4,.4))
for k in range(9): add(tick(.7),5.9+k*.1,.025+.002*k,.1*((-1)**k))
add(clack(1),6.84,.12); add(thud(90,42,.4,.2,12),6.85,.22); add(slap(),6.84,.08)
add(shimmer(.8,6400,.5),6.9,.035); txt(7.0)
# stepping through the numbers 1 to 7
add(whoosh(.5,260,1300,500,.5,1.0),7.35,.04); txt(7.6)
for s in range(6):
    t0=8.0+s*.52; add(tick(.8),t0+.02,.04,.2); add(clack(.6),t0+.28,.05,-.1)
# drum folds back into the book, push to the author line
add(whoosh(.5,600,1500,300,.5,1.0),11.95,.05); add(clack(.7),12.3,.05)
add(whoosh(.5,260,1200,500,.5,1.0),12.6,.04); txt(12.4)
add(whoosh(.5,260,1300,500,.5,1.0),14.6,.04,-.3)
# end card: the ink heptagon opens
add(whoosh(.8,200,1400,400,.5,1.0),15.4,.06)
add(thud(80,40,.3,.12,14),16.1,.08); add(click(1),16.7,.035)
master('sfx.wav')
