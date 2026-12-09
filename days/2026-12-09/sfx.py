import os; os.environ.setdefault('SFXT','18')
import sys; sys.path.insert(0,'../../tools'); from sfxlib import *
add(rumble(18.4),.1,.05)
w=whoosh(.6,300,1500,600,.5,1.0); add(w,0.0,.13,sweep(w,-.3,.2))
add(thud(92,44,.3,.2,12),0.9,.07)
add(whoosh(.7,250,1400,500,.6,1.0),2.4,.12); txt(2.6)
# hero: the case swings open and slaps flat
add(scrape(1.0),4.95,.06)
wl=whoosh(1.2,180,1800,450,.6,1.0); add(wl,4.95,.18,sweep(wl,.25,-.25))
add(slap(),6.25,.26); add(thud(84,40,.45,.3,12),6.27,.42)
for i in range(3): add(click(.8),6.42+.12*i,.14,(-.3,0,.3)[i])
txt(6.3)
add(whoosh(.6,300,1300,500,.5,1.0),8.15,.12); txt(8.35)
# fold shut
wf=whoosh(.8,250,1700,500,.5,1.0); add(wf,10.2,.16,sweep(wf,-.25,.25))
add(clack(.9),10.98,.2); add(thud(96,46,.3,.2,12),11.0,.12); txt(10.8)
add(whoosh(.6,300,1300,500,.5,1.0),11.25,.1)
add(whoosh(.6,300,1300,500,.5,1.0),13.3,.12); txt(13.35)
# end card: green boards swing shut
add(whoosh(.7,250,1200,500,.6,1.0),15.1,.14)
add(thud(90,42,.4,.25,12),15.62,.2); add(slap(),15.62,.12)
add(click(1),16.3,.2); add(tick(.6),17.0,.1)
master('sfx.wav')
