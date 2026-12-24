from lib import *
random.seed(9)
INK,CREAM='#2B1540','#FFF6E3'
O1,O2,O3='#D96A1E','#F7963A','#FFC27A'; PK,TL,YL,VI='#FF5C9A','#23C4C0','#FFD23F','#8A5BE0'
b=[]; X=lambda x:CX+x
def note(x,y,s,c,r=0,dbl=False):
    if dbl: g=P('M-60 90V-130L110 -170V50','none',INK,64)+P('M-60 -105L110 -145','none',INK,90)+P('M-60 90V-130L110 -170V50','none',c,26)+P('M-60 -108L110 -148','none',c,48); hs=((-100,95),(70,55))
    else: g=P('M40 80V-150Q60 -80 130 -60','none',INK,64)+P('M40 80V-150Q60 -80 130 -60','none',c,26); hs=((0,85),)
    for hx,hy in hs: g+=f'<ellipse cx="{hx}" cy="{hy}" rx="62" ry="46" transform="rotate(-20 {hx} {hy})" fill="{c}" stroke="{INK}" stroke-width="20"/>'
    return f'<g transform="translate({x} {y}) rotate({r}) scale({s})">{g}</g>'
# body
b.append(P(f'M{X(-620)} 2180C{X(-880)} 2420 {X(-960)} 2760 {X(-960)} 3100H{X(960)}C{X(960)} 2760 {X(880)} 2420 {X(620)} 2180Z',O2,INK,50))
b.append(P(f'M{X(0)} 2250C{X(-380)} 2330 {X(-480)} 2700 {X(-470)} 3100H{X(470)}C{X(480)} 2700 {X(380)} 2330 {X(0)} 2250Z',CREAM))
b.append(mirror(P(f'M{X(-895)} 2700Q{X(-740)} 2700 {X(-660)} 2760M{X(-935)} 2900Q{X(-790)} 2890 {X(-700)} 2940','none',O1,56)))
# ears
b.append(mirror(P(f'M{X(-1010)} 1420C{X(-1140)} 1050 {X(-1130)} 780 {X(-1040)} 620C{X(-800)} 680 {X(-560)} 850 {X(-430)} 1040Z',O2,INK,50)+P(f'M{X(-930)} 1200C{X(-1000)} 1010 {X(-990)} 870 {X(-960)} 780C{X(-820)} 830 {X(-690)} 930 {X(-610)} 1030Z','#FF9FB5')))
# head
b.append(P(f'M{X(0)} 920C{X(650)} 920 {X(1120)} 1230 {X(1120)} 1640C{X(1120)} 2090 {X(650)} 2360 {X(0)} 2360C{X(-650)} 2360 {X(-1120)} 2090 {X(-1120)} 1640C{X(-1120)} 1230 {X(-650)} 920 {X(0)} 920Z',O2,INK,50))
# stripes
b.append(mirror(P(f'M{X(-1090)} 1560Q{X(-930)} 1560 {X(-830)} 1610M{X(-1085)} 1760Q{X(-950)} 1740 {X(-850)} 1760M{X(-1030)} 1940Q{X(-910)} 1900 {X(-830)} 1900','none',O1,60)+P(f'M{X(-250)} 985L{X(-215)} 1210','none',O1,70)))
b.append(P(f'M{X(0)} 960V1260','none',O1,76))
# muzzle
b.append(P(f'M{X(0)} 1640C{X(-200)} 1600 {X(-520)} 1700 {X(-520)} 1960C{X(-520)} 2210 {X(-280)} 2320 {X(0)} 2320C{X(280)} 2320 {X(520)} 2210 {X(520)} 1960C{X(520)} 1700 {X(200)} 1600 {X(0)} 1640Z',CREAM))
# happy closed eyes, brows, cheeks
b.append(mirror(P(f'M{X(-760)} 1580Q{X(-580)} 1340 {X(-400)} 1580','none',INK,64)+P(f'M{X(-745)} 1555L{X(-830)} 1500','none',INK,40)+f'<ellipse cx="{X(-720)}" cy="1800" rx="125" ry="80" fill="#FF8D8D"/>'))
b.append(mirror(P(f'M{X(-600)} 1900L{X(-1340)} 1700M{X(-600)} 2000L{X(-1350)} 1880','none',INK,54)+P(f'M{X(-600)} 1900L{X(-1340)} 1700M{X(-600)} 2000L{X(-1350)} 1880','none',CREAM,20)))
# nose + singing mouth
b.append(P(f'M{X(-85)} 1680H{X(85)}Q{X(70)} 1770 {X(0)} 1795Q{X(-70)} 1770 {X(-85)} 1680Z',PK,INK,30))
b.append(P(f'M{X(-250)} 1880Q{X(-110)} 1900 {X(0)} 1810Q{X(110)} 1900 {X(250)} 1880C{X(270)} 2120 {X(150)} 2260 {X(0)} 2260C{X(-150)} 2260 {X(-270)} 2120 {X(-250)} 1880Z','#8E1F48',INK,40))
b.append(P(f'M{X(-175)} 2140Q{X(0)} 2020 {X(175)} 2140Q{X(110)} 2238 {X(0)} 2238Q{X(-110)} 2238 {X(-175)} 2140Z','#FF7C93')+mirror(P(f'M{X(-190)} 1905L{X(-145)} 2000L{X(-95)} 1888Z','#FFFFFF')))
# party hat
hat=f'M{X(0)} 170L{X(400)} 1010Q{X(0)} 1130 {X(-400)} 1010Z'
b.append(P(hat,VI,INK,50))
b.append('<clipPath id="h"><path d="'+hat+'"/></clipPath><g clip-path="url(#h)">'+''.join(P(f'M{X(-500)} {y}L{X(500)} {y-260}','none',c,80) for y,c in ((580,TL),(800,YL),(1020,PK),(1240,TL)))+'</g>'+P(hat,'none',INK,50))
b.append(''.join(dot(X(-400+i*100),1015+48*(1-((i-4)/4)**2),66,CREAM,INK,24) for i in range(9)))
b.append(''.join(P(f'M{X(0)} 255L{X(0)+165*math.cos(a):.0f} {255+140*math.sin(a):.0f}','none',INK,92) for a in [k*math.pi/5 for k in range(10)])+''.join(P(f'M{X(0)} 255L{X(0)+165*math.cos(a):.0f} {255+140*math.sin(a):.0f}','none',(YL,PK)[k%2],48) for k,a in enumerate([k*math.pi/5 for k in range(10)]))+dot(X(0),255,56,YL))
# mic + paw (left), cupcake + paw (right)
def paw(x,y):
    return P(f'M{x-190} {y+330}C{x-250} {y+60} {x-230} {y-130} {x} {y-130}C{x+230} {y-130} {x+250} {y+60} {x+190} {y+330}Z',O2,INK,48)
g=P('M-70 90L-46 640H46L70 90Z','#5A4B86',INK,44)+P('M-60 330H60','none',TL,54)+dot(0,-40,190,'#D9D6EC',INK,46)+P('M-130 -110Q0 -40 130 -110M-168 -20Q0 60 168 -20M-100 -185L-60 125M100 -185L60 125M0 -200V130','none','#8E88B8',22)+P('M-150 110H150','none',INK,110)+P('M-140 110H140','none',YL,58)
b.append(f'<g transform="translate({X(-560)} 2270) rotate(-24)">{g}</g>')
def arm(s):
    a=f'M{X(s*900)} 2950C{X(s*1010)} 2850 {X(s*960)} 2700 {X(s*720)} 2690'
    return P(a,'none',INK,420)+P(a,'none',O2,325)
b.append(arm(-1)+P(f'M{X(-790)} 2560Q{X(-670)} 2590 {X(-560)} 2560M{X(-800)} 2690Q{X(-680)} 2715 {X(-565)} 2690M{X(-780)} 2805Q{X(-690)} 2825 {X(-590)} 2800','none',INK,28))
cx=X(700)
cup=P(f'M{cx-250} 2430L{cx-180} 2800H{cx+180}L{cx+250} 2430Z',TL,INK,46)+''.join(P(f'M{cx+t} 2440L{cx+t*.75:.0f} 2790','none','#138A92',26) for t in (-150,-50,50,150))
cup+=P(f'M{cx-300} 2440C{cx-370} 2270 {cx-240} 2200 {cx-215} 2190C{cx-200} 2060 {cx-90} 1990 {cx} 1990C{cx+90} 1990 {cx+200} 2060 {cx+215} 2190C{cx+240} 2200 {cx+370} 2270 {cx+300} 2440Z','#FFA6CC',INK,46)+P(f'M{cx-215} 2200Q{cx} 2290 {cx+215} 2190','none',PK,40)
for sx,sy,c in ((-200,2350,YL),(-60,2380,VI),(110,2350,TL),(230,2330,YL),(-90,2130,TL),(70,2110,YL),(10,2210,VI)): cup+=P(f'M{cx+sx-20} {sy}l44 -22','none',c,30)
cup+=P(f'M{cx} 1990V1760','none',INK,110)+P(f'M{cx} 1985V1765','none',CREAM,58)+P(f'M{cx-25} 1930l50 -34M{cx-25} 1850l50 -34','none',PK,22)
cup+=P(f'M{cx} 1470C{cx+110} 1590 {cx+100} 1700 {cx} 1710C{cx-100} 1700 {cx-110} 1590 {cx} 1470Z',YL,INK,34)+P(f'M{cx} 1580C{cx+50} 1640 {cx+40} 1685 {cx} 1688C{cx-40} 1685 {cx-50} 1640 {cx} 1580Z','#FF7A2E')
b.append(f'<g transform="translate(754 700) scale(.85)">{cup}</g>')
a=f'M{X(860)} 2990C{X(1000)} 3060 {X(1200)} 3060 {X(1190)} 3000'
b.append(f'<ellipse cx="{X(1060)}" cy="3080" rx="330" ry="180" fill="{O2}" stroke="{INK}" stroke-width="48"/>'+P(f'M{X(950)} 2990V3070M{X(1060)} 2975V3060M{X(1170)} 2990V3070','none',INK,28))
# notes + confetti
b.append(note(X(-1530),1500,1.5,PK,-12,True)+note(X(-1480),2330,1.3,TL,10)+note(X(-1600),830,1.2,YL,12)+note(X(1500),760,1.5,TL,12,True)+note(X(1580),1330,1.25,PK,-8)+note(X(-760),380,1.15,VI,-10,True)+note(X(760),370,1.15,PK,12))
for x,y,r,c in ((-1200,440,75,TL),(1180,430,75,YL),(-1650,1950,65,YL),(1660,1760,65,VI),(-1350,1130,50,VI),(1320,1080,50,YL),(-1600,2700,75,VI),(1640,2640,75,PK)): b.append(star4(X(x),y,r,c,INK,20,.16))
for x,y,c,r in ((-1420,620,PK,30),(1500,330,VI,-20),(-1500,300,YL,50),(1720,1010,TL,15),(-1740,1250,TL,-30),(1660,2160,YL,40),(-1330,2660,PK,20),(460,180,TL,30),(-470,190,YL,-25)): b.append(f'<rect x="-46" y="-20" width="92" height="40" rx="12" transform="translate({X(x)} {y}) rotate({r})" fill="{c}" stroke="{INK}" stroke-width="18"/>')
f=font('chango')
p=envelope(glyph_polys(f,'HAPPY',10)[0],900,W-900,lambda u:3130-90*(1-(2*u-1)**2),lambda u:3560)
q=envelope(glyph_polys(f,'BIRTHDAY',10)[0],230,W-230,lambda u:3720-60*(1-(2*u-1)**2),lambda u:4230)
b.append(layered_text(d(p),YL,CREAM,INK,54,122,22,48,12,O1)+layered_text(d(q),PK,CREAM,INK,54,122,22,48,12,VI))
save('singing-birthday-cat',''.join(b))
