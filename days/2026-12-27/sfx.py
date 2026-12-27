import os; os.environ.setdefault('SFXT','18')
import sys; sys.path.insert(0,'../../tools'); from sfxlib import *
# opening: vol. 7 turns in (soft: a voice runs underneath)
w=whoosh(.6,300,1000,600,.4,1.0); add(w,0.05,.012,sweep(w,-.3,.1))
add(whoosh(.5,260,1300,500,.5,1.0),2.45,.026); txt(2.6,.026)
# the book turns spine-on and becomes the first spine of the row
add(whoosh(.6,220,1000,450,.5,1.0),4.25,.028)
# six spines drop in, crooked, out of order (a light knock each)
for i,t0 in enumerate([5.0,5.09,5.18,5.27,5.36,5.45]): add(clack(.55),t0+.3,.024,(-.3+.12*i))
# they shuffle into order: a short drag each
for i,t0 in enumerate([6.0,6.12,6.24,6.36,6.48,6.6]): add(scrape(.42),t0+.05,.016,(.3-.1*i))
# lock: all flush
add(thud(92,42,.35,.2,12),7.25,.085); add(slap(),7.25,.026)
# the light reads across the spines, right to left
w=whoosh(.8,500,2200,900,.5,1.0); add(w,7.4,.02,sweep(w,.5,-.5)); add(shimmer(.8,6400,.5),7.45,.014)
# push-ins and pans
add(whoosh(.6,220,900,400,.5,1.0),8.2,.026); txt(8.6,.024)
add(whoosh(.5,240,1000,450,.5,1.0),10.1,.024); txt(10.55,.022)
add(whoosh(.6,200,900,400,.5,1.0),12.2,.028); txt(12.55,.022)
add(whoosh(.6,250,1100,500,.5,1.0),13.95,.026); txt(14.2,.022)
# end card: bars rise, a click on the button
add(whoosh(.7,200,900,350,.5,1.0),15.3,.03)
add(clack(.5),15.95,.018)
add(click(1),17.3,.022)
master('sfx.wav')
