from lib import *
INK,CREAM='#3A1A0C','#FFF1D6'
O1,O2,O3,O4='#B4531C','#D9732A','#F0984A','#8A3A12'
G1,G2,G3='#127A3E','#2FB866','#8FE3A6'; GO,GO2='#F2B632','#FFE08A'; PK,PK2='#F2B8A0','#D98A74'
b=[]; X=lambda x:CX+x
def lock(x,y,ang,L,w,bend,col,sw=26):
    a=math.radians(ang); f=lambda p,q:'%.1f %.1f'%(x+p*math.cos(a)-q*math.sin(a),y+p*math.sin(a)+q*math.cos(a))
    return P(f'M{f(-w,0)}C{f(-w*1.25,L*.4)} {f(bend-w*.6,L*.7)} {f(bend,L)}C{f(bend+w*.5,L*.7)} {f(w*1.25,L*.4)} {f(w,0)}Q{f(0,-w*.8)} {f(-w,0)}Z',col,INK if sw else None,sw)
def shamrock(x,y,r,rot,c=G2,leaves=3,sw=26):
    s=P(f'M0 0Q{r*.12} {r*.7} {r*.45} {r*1.15}','none',INK,r*.2+sw)+P(f'M0 0Q{r*.12} {r*.7} {r*.45} {r*1.15}','none',G1,r*.2)
    st=360/leaves
    for k in range(leaves):
        s+=f'<g transform="rotate({st*k})">'+P(f'M0 0C{-r*.25} {-r*.3} {-r*.72} {-r*.45} {-r*.6} {-r*.85}C{-r*.5} {-r*1.15} {-r*.1} {-r*1.1} 0 {-r*.86}C{r*.1} {-r*1.1} {r*.5} {-r*1.15} {r*.6} {-r*.85}C{r*.72} {-r*.45} {r*.25} {-r*.3} 0 0Z',c,INK,sw)+P(f'M0 {-r*.15}V{-r*.62}','none',G3,r*.07)+'</g>'
    return f'<g transform="translate({x} {y}) rotate({rot})">{s}</g>'
# back coat
bk=''
for i,(x,y,a,L,c) in enumerate(((560,1500,-62,620,O4),(640,1750,-48,760,O1),(620,2000,-36,860,O4),(520,2250,-24,860,O1),(360,2450,-14,800,O4),(160,2550,-6,760,O1))): bk+=lock(X(x),y,a,L,190,60,c)
b.append(mirror(bk)); b.append(lock(X(0),2500,0,800,190,0,O2))
bk=''
for x,y,a,L,c in ((560,1700,-52,560,O2),(560,1950,-40,640,O3),(460,2230,-26,640,O2),(290,2420,-13,620,O3)): bk+=lock(X(x),y,a,L,140,40,c)
b.append(mirror(bk))
# horns
hn=P(f'M{X(330)} 1230C{X(760)} 1290 {X(1120)} 1180 {X(1330)} 900C{X(1440)} 750 {X(1500)} 560 {X(1520)} 380C{X(1700)} 700 {X(1670)} 1060 {X(1420)} 1300C{X(1140)} 1560 {X(700)} 1600 {X(330)} 1520Z',CREAM,INK,48)
hn+=P(f'M{X(1520)} 420C{X(1500)} 580 {X(1440)} 750 {X(1335)} 895L{X(1520)} 1180C{X(1660)} 980 {X(1670)} 700 {X(1520)} 420Z','#8C6A55')
hn+=P(f'M{X(420)} 1490C{X(800)} 1540 {X(1150)} 1480 {X(1400)} 1260','none','#E3C08E',50)
for x0,y0,x1,y1 in ((620,1280,640,1540),(820,1262,870,1510),(1010,1205,1100,1440)): hn+=P(f'M{X(x0)} {y0}Q{X((x0+x1)/2+45)} {(y0+y1)//2} {X(x1)} {y1}','none',INK,22)
b.append(mirror(hn))
# ears
e=P(f'M{X(470)} 1640C{X(700)} 1540 {X(1060)} 1600 {X(1290)} 1860C{X(1050)} 2010 {X(690)} 2010 {X(470)} 1860Z',O2,INK,42)+P(f'M{X(600)} 1720C{X(780)} 1670 {X(980)} 1710 {X(1130)} 1840C{X(960)} 1900 {X(740)} 1900 {X(600)} 1830Z',PK)
for x,y,a,L in ((700,1930,-28,300),(870,1945,-34,300),(1040,1920,-42,280)): e+=lock(X(x),y,a,L,66,20,O3,24)
b.append(mirror(e))
# face
b.append(P(f'M{X(0)} 1180C{X(400)} 1180 {X(620)} 1420 {X(590)} 1760C{X(570)} 2020 {X(470)} 2140 {X(480)} 2380C{X(490)} 2720 {X(280)} 2860 {X(0)} 2860C{X(-280)} 2860 {X(-490)} 2720 {X(-480)} 2380C{X(-470)} 2140 {X(-570)} 2020 {X(-590)} 1760C{X(-620)} 1420 {X(-400)} 1180 {X(0)} 1180Z',O2,INK,48))
b.append(mirror(P(f'M{X(575)} 1600C{X(610)} 1900 {X(450)} 2060 {X(465)} 2300L{X(330)} 2200C{X(330)} 2000 {X(440)} 1850 {X(575)} 1600Z',O1)))
# muzzle
b.append(P(f'M{X(0)} 2230C{X(330)} 2230 {X(560)} 2330 {X(560)} 2540C{X(560)} 2790 {X(320)} 2900 {X(0)} 2900C{X(-320)} 2900 {X(-560)} 2790 {X(-560)} 2540C{X(-560)} 2330 {X(-330)} 2230 {X(0)} 2230Z',PK,INK,46))
b.append(P(f'M{X(-470)} 2660C{X(-330)} 2830 {X(330)} 2830 {X(470)} 2660C{X(400)} 2820 {X(230)} 2868 {X(0)} 2868C{X(-230)} 2868 {X(-400)} 2820 {X(-470)} 2660Z',PK2))
b.append(mirror(f'<ellipse cx="{X(240)}" cy="2470" rx="78" ry="98" transform="rotate(22 {X(240)} 2470)" fill="{INK}"/>'+P(f'M{X(0)} 2690Q{X(150)} 2790 {X(320)} 2690','none',INK,32)+P(f'M{X(150)} 2370Q{X(210)} 2320 {X(290)} 2345','none',CREAM,24)))
# eyes
b.append(mirror(dot(X(345),1975,124,INK)+dot(X(312),1932,40,'#FFFFFF')+dot(X(385),2022,20,'#FFFFFF')+dot(X(440),2165,56,'#F39B78')))
# fringe
fr=''
for x,a,L,c,bd in ((490,-24,480,O4,60),(420,-20,520,O1,60),(270,-10,620,O2,40),(120,-4,900,O1,40)): fr+=lock(X(x),1290,a,L,118,bd,c)
b.append(mirror(fr)); b.append(lock(X(0),1290,0,960,120,0,O3))
fr=''
for x,a,L,c,bd in ((340,-18,440,O3,60),(180,-8,640,O3,60),(75,-3,600,O2,20)): fr+=lock(X(x),1270,a,L,84,bd,c)
b.append(mirror(fr)); b.append(lock(X(0),1270,0,560,80,0,GO))
# crown
cr=shamrock(X(520),1240,220,38,G1)+shamrock(X(270),1120,240,18,G2)
b.append(mirror(cr)); b.append(shamrock(X(0),1080,310,0,G2,4,30))
b.append(mirror(dot(X(400),1010,44,GO,INK,22)+dot(X(170),1290,40,GO,INK,22)+dot(X(660),1080,36,CREAM,INK,20)))
# side decorations
s=shamrock(X(1540),2230,170,24,G2)+shamrock(X(1290),2620,130,-18,G1)+shamrock(X(1620),2890,125,12,G2)+shamrock(X(880),620,150,-14,G1)
for x,y,r in ((1230,520,110),(1640,1660,100),(1690,1990,70),(1590,2600,80),(420,560,90),(1180,2960,85)): s+=star4(X(x),y,r,GO,INK,22,.15)
for x,y in ((1440,1880),(1120,820),(660,430),(1420,2860)): s+=dot(X(x),y,30,GO2,INK,18)
b.append(mirror(s)); b.append(star4(X(0),460,130,GO,INK,24,.15))
f=font('bowlby-one'); arc=lambda u:-100*(1-(2*u-1)**2)
p1=envelope(glyph_polys(f,"ST. PATRICK'S",30)[0],210,W-210,lambda u:3200+arc(u),lambda u:3680)
p2=envelope(glyph_polys(f,'DAY',60)[0],1290,W-1290,lambda u:3870,lambda u:4230)
b.append(layered_text(d(p1),G2,CREAM,INK,58,122,24,50,12,G1)); b.append(layered_text(d(p2),GO,CREAM,INK,54,116,20,42,12,G1))
t=shamrock(X(960),4060,150,0,G2)+P(f'M{X(1190)} 4050H{X(1640)}','none',INK,86)+P(f'M{X(1190)} 4050H{X(1640)}','none',GO,34)
b.append(mirror(t))
save('st-patricks-highland-cow',''.join(b))
