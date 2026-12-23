from lib import *
random.seed(4)
INK,CREAM='#14103A','#FFF1D2'
N1,N2,N3,N4='#1D1B5E','#3A2A8C','#6B3FB0','#C2549D'
OR,YE,RD,TL='#FF8A2B','#FFD04A','#F0483E','#2EC4B6'
b=[];cx,cy,R=CX,1790,1330
defs=f'<clipPath id="c"><circle cx="{cx}" cy="{cy}" r="{R}"/></clipPath>'
b.append(dot(cx,cy,R+95,INK)+dot(cx,cy,R+52,CREAM)+dot(cx,cy,R+8,INK))
g=''
for r,yy,c in ((2200,cy,N1),(1500,3000,N2),(1200,3000,N3),(900,3000,N4),(620,3000,'#FF9A6B')): g+=dot(cx,yy,r,c)
for _ in range(150):
    x,y=cx+random.uniform(-R,R),cy+random.uniform(-R,520); g+=dot(round(x),round(y),random.choice((6,9,13,18)),random.choice((CREAM,CREAM,YE,'#9FD8FF')))
# moon
g+=dot(cx+640,1010,190,CREAM)+dot(cx+720,960,170,N1)
def ridge(pts,col): return P('M'+'L'.join(f'{x} {y}' for x,y in pts)+f'L{cx+1500} 3400L{cx-1500} 3400Z',col,INK,30)
g+=ridge([(cx-1500,2500),(cx-1150,2130),(cx-960,2290),(cx-640,1960),(cx-330,2330),(cx-60,2150),(cx+300,2430),(cx+640,2080),(cx+870,2300),(cx+1120,2010),(cx+1500,2420)],'#4B3296')
for px,py,w in ((cx-640,1960,150),(cx+640,2080,140),(cx+1120,2010,150),(cx-1150,2130,130)): g+=P(f'M{px} {py}l{w} {w*1.12:.0f}l{-w*.5:.0f} {-w*.2:.0f}l{-w*.4:.0f} {w*.35:.0f}l{-w*.45:.0f} {-w*.35:.0f}l{-w*.5:.0f} {w*.25:.0f}Z',CREAM)
g+=ridge([(cx-1500,2560),(cx-900,2470),(cx-400,2590),(cx+200,2520),(cx+800,2600),(cx+1500,2460)],'#2A1F6B')
def pine(x,y,h,col):
    s=P(f'M{x} {y}v{h*.12:.0f}',"none",INK,h*.07)
    for k in range(4):
        w=h*(.15+.075*k);t=y-h+h*.2*k;s+=P(f'M{x} {t:.0f}L{x+w:.0f} {t+h*.38:.0f}Q{x} {t+h*.3:.0f} {x-w:.0f} {t+h*.38:.0f}Z',col,INK,14)
    return s
for x,y,h in ((-1180,2720,560),(-960,2790,440),(-770,2830,360),(1190,2720,600),(980,2790,460),(790,2830,350),(-1040,2900,380),(1090,2900,390)): g+=pine(cx+x,y,h,'#17705F' if h>400 else '#1F9079')
g+=P(f'M{cx-1500} 2800Q{cx} 2590 {cx+1500} 2800V3300H{cx-1500}Z','#0F4A44',INK,30)
b.append(f'<g clip-path="url(#c)">{g}</g>')
# meteors
def meteor(x,y,r,L,ang,rot=0):
    s=''
    for w,l,c in ((1.0,1,RD),(.72,.86,OR),(.42,.7,YE)):
        w*=r*1.02
        s+=P(f'M{-w:.0f} 0C{-w:.0f} {-L*l*.35:.0f} {-w*.5:.0f} {-L*l*.6:.0f} {-w*.15:.0f} {-L*l:.0f}C{w*.05:.0f} {-L*l*.8:.0f} {w*.35:.0f} {-L*l*.82:.0f} {w*.55:.0f} {-L*l*.92:.0f}C{w*.6:.0f} {-L*l*.55:.0f} {w:.0f} {-L*l*.4:.0f} {w:.0f} 0Z',c,INK if c==RD else None,40)
    s+=dot(0,0,r,'#8E6BD1',INK,40)+P(f'M{-r*.55:.0f} {r*.72:.0f}A{r*.92:.0f} {r*.92:.0f} 0 0 0 {r*.9:.0f} {-r*.1:.0f}A{r*1.15:.0f} {r*1.15:.0f} 0 0 1 {-r*.55:.0f} {r*.72:.0f}Z','#5E3FA6')
    for q,w,z in ((-.35,-.3,.24),(.28,.12,.18),(-.2,.38,.15),(.3,-.42,.13)): s+=dot(round(q*r),round(w*r),round(z*r),'#5E3FA6',INK,max(10,round(r*.07)))
    return f'<g transform="translate({x} {y}) rotate({ang})">{s}</g>'
b.append(meteor(cx-1080,860,120,820,52)); 
b.append(meteor(cx+930,1640,130,900,52)); b.append(meteor(cx-190,1660,300,1900,52))
b.append(meteor(cx-1230,1900,80,560,52))
# stargazers on hill: telescope + person + dog
S=P
sil=S(f'M{cx+150} 2640L{cx+60} 2900M{cx+150} 2640L{cx+240} 2900M{cx+150} 2640V2900','none',INK,74)+S(f'M{cx+150} 2640L{cx+60} 2900M{cx+150} 2640L{cx+240} 2900M{cx+150} 2640V2900','none',CREAM,30)
sil+=f'<g transform="translate({cx+150} 2610) rotate(-38)">'+S('M-330 -62H70V-84H190V84H70V62H-330Z',TL,INK,34)+S('M70 -84V84M-250 -62V62','none',INK,24)+S('M190 -100H230V100H190Z',CREAM,INK,28)+S('M-330 -34H-390V34H-330Z',CREAM,INK,26)+'</g>'
# person
px=cx-330
sil+=S(f'M{px-120} 2990V2700C{px-120} 2580 {px+120} 2580 {px+120} 2700V2990Z',RD,INK,36)+S(f'M{px+60} 2700L{px+190} 2760','none',INK,110)+S(f'M{px+60} 2700L{px+190} 2760','none',RD,56)
sil+=dot(px+15,2500,112,'#E8A878',INK,34)+S(f'M{px-105} 2480C{px-110} 2340 {px+140} 2340 {px+135} 2480Q{px+15} 2430 {px-105} 2480Z',YE,INK,32)+dot(px+15,2356,38,CREAM,INK,24)
sil+=dot(px+70,2512,13,INK)
# dog sitting, looking up
dx=cx+560
sil+=S(f'M{dx-110} 2990C{dx-130} 2860 {dx-60} 2780 {dx-40} 2720L{dx+70} 2700C{dx+130} 2790 {dx+140} 2900 {dx+130} 2990Z','#D98B4A',INK,34)+S(f'M{dx+130} 2960Q{dx+260} 2940 {dx+240} 2820','none',INK,84)+S(f'M{dx+130} 2960Q{dx+260} 2940 {dx+240} 2820','none','#D98B4A',34)
sil+=S(f'M{dx-190} 2600L{dx-60} 2560C{dx+60} 2520 {dx+130} 2610 {dx+90} 2700C{dx+40} 2770 {dx-60} 2750 {dx-90} 2690L{dx-180} 2670Z','#D98B4A',INK,34)+S(f'M{dx+40} 2570C{dx+150} 2560 {dx+190} 2680 {dx+150} 2760C{dx+80} 2740 {dx+40} 2670 {dx+40} 2570Z','#8A4A20',INK,28)+dot(dx-185,2628,24,INK)+dot(dx-40,2620,16,INK)+S(f'M{dx-50} 2765Q{dx+20} 2790 {dx+85} 2740','none',TL,34)
b.append(sil)
st=''
for x,y,r,c in ((-1640,560,120,YE),(1600,2560,110,TL),(-1620,2540,100,YE),(1640,2900,75,YE),(-1640,2880,70,TL),(1690,1480,80,TL),(-1080,330,80,TL)): st+=star4(cx+x,y,r,c,INK,24,.15)
for x,y in ((-1680,900),(1720,1700),(1500,2790),(-1500,2760),(1700,2230),(-1720,2220)): st+=dot(cx+x,y,28,CREAM,INK,18)
b.append(st)
f=font('chango')
p1=envelope(glyph_polys(f,'METEOR',30)[0],330,W-330,lambda u:3000+90*(1-(2*u-1)**2),lambda u:3520+90*(1-(2*u-1)**2))
p2=envelope(glyph_polys(f,'SHOWER',30)[0],330,W-330,lambda u:3680+60*(1-(2*u-1)**2),lambda u:4180+20*(1-(2*u-1)**2))
defs+=''.join(f'<linearGradient id="{i}" x1="0" y1="{a}" x2="0" y2="{z}" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="{YE}"/><stop offset=".55" stop-color="{OR}"/><stop offset="1" stop-color="{RD}"/></linearGradient>' for i,a,z in (('g1',3000,3610),('g2',3680,4200)))
b.append(layered_text(d(p1),'url(#g1)',CREAM,INK,54,116,22,44,12,N3)); b.append(layered_text(d(p2),'url(#g2)',CREAM,INK,54,116,22,44,12,N3))
save('meteor-shower-stargazer',''.join(b),defs)
