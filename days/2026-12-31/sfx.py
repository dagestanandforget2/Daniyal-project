import os; os.environ.setdefault('SFXT','18')
import sys; sys.path.insert(0,'../../tools'); from sfxlib import *
# opening: the book settles (soft: a voice runs underneath)
add(whoosh(.6,300,1000,600,.4,1.0),.03,.012); add(thud(88,42,.3,.15,14),.4,.03)
add(whoosh(.6,240,1100,450,.5,1.0),2.5,.024)
# hero: the threads wind up, tighter and tighter, then let go
add(whoosh(.6,200,900,400,.5,1.0),4.7,.024)
for i in range(22):
    u=i/21; add(tick(1),5.0+1.4*(1-(1-u)**1.6),.008+.006*u,(-.5 if i%2 else .5))
add(scrape(1.2),5.25,.014)
add(whoosh(.7,250,2000,500,.6,1.0),6.72,.034)
add(thud(94,42,.35,.2,12),7.33,.085); add(slap(),7.33,.028); add(shimmer(.8,6400,.5),7.6,.013)
# gold volume line, spines, backs, the pair
add(whoosh(.6,220,1000,400,.5,1.0),9.0,.024); add(click(1),9.6,.014)
add(flip(.6),10.75,.026); add(clack(),11.25,.016); add(flip(.6),12.2,.024); add(flip(.7),13.6,.026); add(thud(88,42,.3,.15,14),14.2,.035)
# end card: the threads re-string into the corners
add(whoosh(1.0,180,1000,350,.55,1.0),14.95,.032)
for i in range(14): add(tick(1),15.3+i*.055,.009,(-.7 if i%2 else .7))
add(thud(84,40,.35,.15,12),16.0,.045); add(click(1),16.9,.02)
master('sfx.wav')
