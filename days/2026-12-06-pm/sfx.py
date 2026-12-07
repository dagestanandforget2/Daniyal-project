import os; os.environ.setdefault('SFXT','18')
import sys; sys.path.insert(0,'../../tools'); from sfxlib import *
add(rumble(18.4),.1,.05)
w=whoosh(.6,300,1500,600,.5,1.0); add(w,0.0,.13,sweep(w,-.3,.2))
for i in range(10): add(tick(.7),0.05+i*.04,.08,(i-5)/8)
add(thud(88,44,.35,.2,12),0.55,.1)
# turn to page 328
add(whoosh(.7,300,1600,600,.5,1.0),3.45,.12)
for i in range(10): add(clack(.6),3.75+i*.06,.08,(i-5)/8)
txt(3.55); txt(3.65)
# hero: cascade whip, slam on the full title
add(whoosh(1.2,250,2400,800,.5,1.0),6.45,.16); txt(6.45)
for i in range(30): add(tick(.8),6.5+i*.04,.09,((i%10)-5)/8)
add(flip(.6),6.9,.15)
add(thud(92,40,.45,.3,12),7.75,.4); add(slap(),7.75,.28)
for i in range(3): add(clack(.7),7.76+i*.03,.09)
add(shimmer(.8,7600,.5),7.8,.05); txt(7.9)
# board splits apart, book comes forward
add(whoosh(.9,300,1800,700,.5,1.0),8.85,.15); add(scrape(.5),8.9,.06)
add(thud(85,44,.3,.2,12),9.75,.12); txt(9.3); txt(9.4)
add(whoosh(.8,300,1300,500,.5,1.0),11.2,.08)
add(whoosh(.9,250,1200,500,.6,1.0),12.9,.1); txt(13.05); txt(13.15)
# end card: columns turn in
for i in range(10): add(clack(.6),15.2+i*.045,.08,(i-5)/8)
add(thud(96,42,.4,.25,12),15.7,.2)
txt(15.9); txt(16.05)
add(click(1),16.4,.2); add(tick(.6),17.0,.1)
master('sfx.wav')
