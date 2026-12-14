import os; os.environ.setdefault('SFXT','18')
import sys; sys.path.insert(0,'../../tools'); from sfxlib import *
w=whoosh(.5,300,1400,600,.4,1.0); add(w,0.0,.06,sweep(w,-.3,.2))
add(whoosh(.55,260,1300,500,.5,1.0),2.4,.09); txt(2.6)
# hero: the eight cover words fly out and stack, the book spins and lands
wl=whoosh(1.0,200,1500,500,.55,1.0); add(wl,4.6,.1,sweep(wl,-.3,.3))
for k in range(8): add(clack(),4.67+k*.2,.07)
add(thud(88,42,.4,.2,12),6.6,.28); add(slap(),6.59,.13); txt(6.7)
for b in (8.65,10.6,13.15): add(whoosh(.4,400,1700,600,.35,1.0),b-.2,.08); txt(b+.1)
add(flip(),10.6,.08)
add(whoosh(.6,220,1100,400,.6,1.0),15.35,.1); add(thud(80,40,.35,.15,12),15.9,.13)
add(click(1),17.1,.1)
master('sfx.wav')
