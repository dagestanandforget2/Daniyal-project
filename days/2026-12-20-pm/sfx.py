import os; os.environ.setdefault('SFXT','18')
import sys; sys.path.insert(0,'../../tools'); from sfxlib import *
# opening: the book turns in on the loom (light: a voice runs underneath)
w=whoosh(.5,300,1000,600,.4,1.0); add(w,0.05,.02,sweep(w,-.3,.2))
add(whoosh(.5,260,1300,500,.5,1.0),2.45,.045); txt(2.6,.05)
# hero: pull back, the shuttle flies across faster each pass, one row per pass
add(whoosh(.5,260,1100,500,.5,1.0),4.5,.045); txt(4.62,.05)
S0,WD,NR=4.75,1.8,19
for j in range(NR):
    t=S0+WD*(1-(1-j/NR)**1.7); pan=-.5 if j%2==0 else .5
    add(whoosh(.18,500,1800,900,.5,1.0),t,.022,pan); add(tick(.6),t+.02,.022,pan)
# lock: the cloth beats up as the book lands
add(clack(1),6.65,.1); add(thud(90,42,.4,.2,12),6.66,.16); add(slap(),6.65,.06)
add(shimmer(.8,6600,.5),6.7,.035)
# push-ins and turns
add(whoosh(.6,250,1300,500,.5,1.0),7.1,.045,-.2); txt(7.1,.045)
add(whoosh(.6,250,1300,500,.5,1.0),9.4,.045,.2); txt(9.4,.045)
add(whoosh(.6,250,1400,500,.5,1.0),11.45,.05,-.3); txt(11.45,.045)
add(whoosh(.6,250,1300,500,.5,1.0),13.5,.045,.3); txt(13.5,.045)
# end: the book drops away, the label grows into the end card
add(whoosh(.7,300,1600,600,.5,1.0),15.3,.05)
add(thud(80,40,.3,.12,14),15.95,.06); add(click(1),16.6,.04)
master('sfx.wav')
