import os; os.environ.setdefault('SFXT','18')
import sys; sys.path.insert(0,'../../tools'); from sfxlib import *
# opening: Vol. 1 drawn out of the niche (soft: a voice runs underneath)
add(scrape(.45),0.05,.025,-.2); w=whoosh(.6,300,1000,600,.4,1.0); add(w,0.2,.02,sweep(w,-.3,.1))
add(whoosh(.5,260,1300,500,.5,1.0),2.5,.04); txt(2.65,.045)
# Vol. 1 slides back into its slot
add(whoosh(.6,250,900,400,.5,1.0),4.5,.04); add(clack(1),5.15,.07,-.1)
# hero: both volumes tip out, spin and land side by side
add(whoosh(.9,200,1500,500,.45,1.0),5.5,.06)
for i,tt in enumerate([5.75,5.9,6.03,6.14,6.23]): add(tick(.7),tt,.025,-.3+i*.15)
add(slap(),6.4,.07); add(thud(92,42,.4,.2,12),6.41,.16); add(clack(1),6.46,.06,.3)
add(shimmer(.8,6600,.5),6.45,.03)
# push-ins and turns
add(whoosh(.6,250,1300,500,.5,1.0),7.65,.04,.3); txt(8.15,.04)
add(flip(.6),9.6,.03); add(whoosh(.6,250,1300,500,.5,1.0),10.1,.04,-.3); txt(10.3,.04)
add(whoosh(.7,250,1100,450,.5,1.0),12.0,.045); add(clack(1),12.8,.05)
add(whoosh(.5,250,1200,500,.5,1.0),14.25,.03)
# end: the niche swells into the end card
add(whoosh(.8,200,900,350,.5,1.0),15.3,.04); add(thud(80,40,.3,.12,14),16.0,.05)
add(shimmer(1.0,6000,.5),16.3,.025); add(click(1),17.1,.04)
master('sfx.wav')
