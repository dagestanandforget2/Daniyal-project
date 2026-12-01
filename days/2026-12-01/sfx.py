import os; os.environ.setdefault('SFXT','18')
import sys; sys.path.insert(0,'../../tools'); from sfxlib import *
add(rumble(18.4),.1,.03)
w=whoosh(.6,300,1700,600,.4,1.0); add(w,0.0,.14,sweep(w,-.3,.2))
add(thud(92,44,.35,.2,12),0.3,.09)
add(whoosh(.8,250,1400,500,.6,1.0),2.6,.12); txt(2.75); txt(2.85)
# hero: full spin into the spec pose, lands at 5.85, five callouts snap out
w=whoosh(.9,200,2600,500,.7,1.0); add(w,4.95,.18,sweep(w,-.6,.6))
add(flip(.5),5.25,.08)
add(slap(),5.85,.2); add(thud(70,34,.55,.35,9),5.86,.38)
for i in range(5):
    add(click(),5.95+i*.13,.16,-.4+i*.05); add(scratch(.22),5.95+i*.13,.05,-.3)
add(clack(),5.87,.12)
txt(5.95); txt(6.05)
for t0 in [8.2,10.0,11.8,13.6]:
    add(whoosh(.8,280,1300,500,.5,1.0),t0-.2,.12); add(tick(),t0-.05,.1); txt(t0); txt(t0+.1)
w=whoosh(.8,400,2200,800,.5,1.0); add(w,14.95,.14,sweep(w,-.6,.6))
add(scrape(.6),15.0,.06)
add(thud(88,40,.45,.3,12),15.6,.22)
endcard(15.05)
master('sfx.wav')
