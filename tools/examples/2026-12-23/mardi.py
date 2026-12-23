from lib import *
INK,CREAM='#2A0B3D','#FFF3D6'
PU,PU2,GR,GR2,GO,GO2=('#7B2CBF','#B06AE8','#138A4B','#3CC47C','#F5B921','#FFE07A')
RED,RED2,DR='#E23B2E','#FF7A5C','#A81F22'
b=[]; X=lambda x:CX+x
def tri(pts,col,sw=34): return P(pts,col,INK,sw)
# legs + antennae
s=''
for i,(y,l) in enumerate(((2090,560),(2260,520),(2420,440))):
    s+=P(f'M{X(300)} {y}Q{X(300+l*.6)} {y-120} {X(300+l)} {y+170+i*40}','none',INK,104)
    s+=P(f'M{X(300)} {y}Q{X(300+l*.6)} {y-120} {X(300+l)} {y+170+i*40}','none',DR,48)
s+=P(f'M{X(170)} {1560}C{X(420)} {1640} {X(600)} {1560} {X(690)} {1240}','none',INK,56)+P(f'M{X(170)} {1560}C{X(420)} {1640} {X(600)} {1560} {X(690)} {1240}','none',RED2,22)
# arm
arm=f'M{X(300)} {1900}C{X(620)} {2120} {X(1060)} {2060} {X(1130)} {1640}'
s+=P(arm,'none',INK,250)+P(arm,'none',RED,180)
for t in (.38,.7):
    a,c,e,f_=(300,1900),(620,2120),(1060,2060),(1130,1640);u=1-t
    px=u**3*a[0]+3*u*u*t*c[0]+3*u*t*t*e[0]+t**3*f_[0];py=u**3*a[1]+3*u*u*t*c[1]+3*u*t*t*e[1]+t**3*f_[1]
    s+=dot(X(px),py,46,RED2,INK,22)
# claw: palm+outer finger, then thumb
s+=P(f'M{X(1010)} {1700}C{X(800)} {1560} {X(760)} {1330} {X(830)} {1130}C{X(880)} {960} {X(960)} {860} {X(1000)} {690}C{X(1080)} {800} {X(1110)} {930} {X(1090)} {1080}C{X(1120)} {1110} {X(1150)} {1110} {X(1180)} {1080}C{X(1230)} {900} {X(1330)} {700} {X(1500)} {560}C{X(1640)} {800} {X(1660)} {1120} {X(1520)} {1370}C{X(1430)} {1540} {X(1330)} {1680} {X(1240)} {1720}Z',RED,INK,46)
s+=P(f'M{X(1490)} {680}C{X(1580)} {880} {X(1580)} {1120} {X(1460)} {1330}C{X(1400)} {1450} {X(1320)} {1560} {X(1230)} {1620}C{X(1330)} {1420} {X(1480)} {1100} {X(1490)} {680}Z',DR)
s+=P(f'M{X(880)} {1180}C{X(840)} {1330} {X(860)} {1450} {X(930)} {1540}','none',RED2,44)
for x,y,r in ((1010,1300,40),(1130,1390,32),(1000,1430,26),(1210,1270,26)): s+=dot(X(x),y,r,RED2)
for x,y in ((1200,1010),(1256,890),(1330,770)): s+=dot(X(x),y,30,CREAM,INK,18)
b.append(mirror(s))
# tail
segs=[(2440,350),(2590,325),(2740,290),(2885,250)]
fan=''
for a,L in ((58,560),(30,560)):
    fan+=f'<g transform="rotate({a} {X(0)} 2980)">'+P(f'M{X(-60)} 2980C{X(-190)} 3180 {X(-150)} {2980+L} {X(0)} {2980+L}C{X(150)} {2980+L} {X(190)} 3180 {X(60)} 2980Z',RED if a>40 else RED2,INK,40)+P(f'M{X(0)} 3090V{2890+L}','none',DR,24)+'</g>'
b.append(mirror(fan))
b.append(P(f'M{X(-70)} 2950C{X(-200)} 3180 {X(-150)} 3480 {X(0)} 3480C{X(150)} 3480 {X(200)} 3180 {X(70)} 2950Z',RED,INK,40))
for y,w in reversed(segs):
    b.append(P(f'M{X(-w)} {y-60}C{X(-w-60)} {y+60} {X(-w-20)} {y+130} {X(-w+50)} {y+150}Q{X(0)} {y+230} {X(w-50)} {y+150}C{X(w+20)} {y+130} {X(w+60)} {y+60} {X(w)} {y-60}Z',RED,INK,40)+P(f'M{X(-w+60)} {y+70}Q{X(0)} {y+145} {X(w-60)} {y+70}','none',DR,28))
# carapace
b.append(P(f'M{X(0)} 1340C{X(300)} 1340 {X(470)} 1640 {X(470)} 1960C{X(470)} 2260 {X(330)} 2500 {X(0)} 2520C{X(-330)} 2500 {X(-470)} 2260 {X(-470)} 1960C{X(-470)} 1640 {X(-300)} 1340 {X(0)} 1340Z',RED,INK,48))
b.append(mirror(P(f'M{X(330)} 1600C{X(440)} 1800 {X(450)} 2120 {X(330)} 2330C{X(240)} 2440 {X(120)} 2470 {X(0)} 2475C{X(200)} 2380 {X(330)} 2120 {X(330)} 1600Z',DR)))
# eyes, cheeks, smile
e=dot(X(175),1640,150,CREAM,INK,40)+dot(X(155),1665,84,INK)+dot(X(185),1625,30,'#FFFFFF')+dot(X(320),1850,52,RED2)
b.append(mirror(e)+P(f'M{X(-190)} 1880Q{X(0)} 2110 {X(190)} 1880Z',INK,INK,36)+P(f'M{X(-95)} 1985Q{X(0)} 1920 {X(95)} 1985Q{X(0)} 2050 {X(-95)} 1985Z',RED2))
# jester hat
def horn(x0,x1,tx,ty,cx,cy,col,hi):
    return P(f'M{X(x0)} 1440C{X(x0+(cx-x0)*.3)} {cy+140} {X(cx-80)} {cy-120} {X(tx)} {ty}C{X(cx+100)} {cy+140} {X(x1+60)} 1200 {X(x1)} 1440Z',col,INK,44)
h=P(f'M{X(20)} 1430C{X(60)} 1050 {X(240)} 700 {X(500)} 700C{X(640)} 700 {X(700)} 800 {X(680)} 960C{X(560)} 900 {X(470)} 980 {X(440)} 1130C{X(420)} 1250 {X(390)} 1350 {X(360)} 1430Z','%s',INK,44)
bell=lambda x,y,r:dot(x,y,r,GO,INK,34)+P(f'M{x-r*.62:.0f} {y+r*.1:.0f}H{x+r*.62:.0f}M{x} {y+r*.1:.0f}V{y+r*.6:.0f}','none',INK,20)+dot(x-r*.3,y-r*.42,r*.16,GO2)
b.append(h%PU+f'<g transform="translate({W} 0) scale(-1 1)">{h%GR}</g>')
b.append(mirror(P(f'M{X(170)} 1290C{X(220)} 1010 {X(330)} 830 {X(490)} 800','none',CREAM,26,'opacity=".55"')))
b.append(P(f'M{X(-250)} 1430C{X(-240)} 1050 {X(-90)} 760 {X(0)} 400C{X(90)} 760 {X(240)} 1050 {X(250)} 1430Z',GO,INK,44)+P(f'M{X(0)} 560C{X(60)} 800 {X(150)} 1060 {X(160)} 1400H{X(0)}Z',GO2))
b.append(bell(X(685),1000,92)+bell(X(-685),1000,92)+bell(X(0),380,104))
b.append(P(f'M{X(-400)} 1370Q{X(0)} 1290 {X(400)} 1370L{X(385)} 1500Q{X(0)} 1415 {X(-385)} 1500Z',PU,INK,44))
for x,y,c in ((-290,1420,GO),(-145,1396,GR2),(0,1388,GO),(145,1396,GR2),(290,1420,GO)): b.append(P(f'M{X(x)} {y-42}L{X(x+36)} {y}L{X(x)} {y+42}L{X(x-36)} {y}Z',c,INK,14))
# beads draped claw to claw
def beads(x,y,depth,n,r):
    o=''
    for i in range(n+1):
        t=i/n;px=X(-x+2*x*t);py=y+depth*4*t*(1-t)
        c=(PU2,GR2,GO)[i%3];o+=dot(round(px,1),round(py,1),r,c,INK,20)+dot(round(px-r*.3,1),round(py-r*.3,1),r*.24,'#FFFFFF')
    return o
b.append(beads(1090,1650,1010,27,58))
b.append(P(f'M{X(0)} 2660m-150 0a150 150 0 1 0 300 0a150 150 0 1 0 -300 0Z',GO,INK,38)+P(f'M{X(0)} 2660m-112 0a112 112 0 1 0 224 0a112 112 0 1 0 -224 0Z','none',"#B87A08",16)+star4(X(0),2660,100,PU,INK,18,.2))
# confetti
c=''
for x,y,r,k in ((1660,1650,95,GO),(1500,2150,120,PU2),(1240,2650,130,GR2),(1660,2560,80,GO),(1600,2960,100,PU2),(880,2980,80,GO),(300,420,70,GR2),(1180,430,95,GO)): c+=star4(X(x),y,r,k,INK,22,.15)
for x,y,k in ((1500,1880,GR2),(1690,2060,GO),(1080,2380,GO),(1430,2420,PU2),(1640,2780,GR2),(1370,2960,GO),(760,480,PU2)): c+=dot(X(x),y,34,k,INK,20)
b.append(mirror(c))
f=font('bowlby-one')
arc=lambda u:-110*(1-(2*u-1)**2)
p1=envelope(glyph_polys(f,'MARDI GRAS',30)[0],210,W-210,lambda u:3250+arc(u),lambda u:3810)
p2=envelope(glyph_polys(f,'FEBRUARY 9, 2027',60)[0],620,W-620,lambda u:4030,lambda u:4220)
defs=f'<linearGradient id="g" x1="210" y1="0" x2="{W-210}" y2="0" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="{PU}"/><stop offset=".3" stop-color="{PU}"/><stop offset=".3" stop-color="{PU}"/><stop offset="1" stop-color="{GR}"/></linearGradient>'
b.append(layered_text(d(p1),PU,CREAM,INK,60,124,24,50,12,GO)); b.append(layered_text(d(p2),GO2,INK,INK,56,80))
for q in (-1,1): b.append(P(f'M{CX+q*1480} 4050l75 75l-75 75l-75 -75Z',GR2,INK,26))
save('mardi-gras-crawfish',''.join(b),defs)
