import os; os.environ.setdefault('SFXT','18')
import sys; sys.path.insert(0,'../../tools'); from sfxlib import *
def sprinkle(dur,n,g,seed):      # sand coming down on a metal plate: many tiny grains
    r=np.random.default_rng(seed); s=np.zeros(int((dur+.05)*SR))
    for x in np.clip(r.beta(2.2,2.6,n),0,1)*dur:
        k=int(.006*SR); i=int(x*SR); c=r.standard_normal(k)*np.exp(-np.arange(k)/k*6); c=np.diff(c,prepend=0); s[i:i+k]+=c*r.uniform(.2,1)
    return s*g
# the book is set down, the sand hops (soft: a voice runs underneath)
add(thud(90,45,.3,.12,13),.32,.035); add(sprinkle(.7,120,1,1),.45,.02)
add(whoosh(.5,260,1200,500,.5,1.0),2.45,.026); txt(2.65,.026)
# hero: the camera swings overhead, the book drops flat, the sand leaps and falls in a figure
add(whoosh(.95,180,800,300,.55,1.0),4.4,.032)
add(thud(96,40,.42,.2,10),5.5,.105); add(slap(),5.5,.036)
add(sprinkle(1.1,520,1,2),5.75,.034,-.1)
# the plate hums, the sand walks into a finer figure
add(sprinkle(.9,300,1,3),6.95,.022,.15); add(shimmer(.8,5200,.5),6.95,.012)
add(whoosh(.55,220,900,400,.5,1.0),8.3,.026); txt(8.75,.024)
# stands up, turns to its spine
add(whoosh(.6,200,900,400,.5,1.0),10.2,.028); add(thud(90,45,.3,.12,13),10.85,.045); add(sprinkle(.6,120,1,4),10.95,.018)
add(flip(.5),12.1,.022); txt(12.6,.024)
add(whoosh(.55,240,1000,450,.5,1.0),13.85,.026); add(sprinkle(.6,120,1,5),14.1,.014)
# end card
add(whoosh(.7,200,900,350,.5,1.0),15.4,.03); add(sprinkle(1.0,360,1,6),16.0,.026); add(click(1),17.5,.02)
master('sfx.wav')
