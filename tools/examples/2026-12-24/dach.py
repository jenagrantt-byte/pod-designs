from lib import *
INK,CREAM='#3B0F1E','#FFF0E2'
B1,B2,B3='#A8481F','#C9652F','#E79A58'; RD,PK,LP='#E5274C','#FF7FA0','#FFC2D0'
b=[]; X=lambda x:CX+x
def heart(x,y,r,c,rot=0,sw=26,hi=True):
    s=P(f'M0 {r}C{-r*1.5} {-r*.05} {-r*1.05} {-r*1.05} {-r*.5} {-r*.95}C{-r*.2} {-r*.9} 0 {-r*.65} 0 {-r*.45}C0 {-r*.65} {r*.2} {-r*.9} {r*.5} {-r*.95}C{r*1.05} {-r*1.05} {r*1.5} {-r*.05} 0 {r}Z',c,INK if sw else None,sw)
    if hi: s+=P(f'M{-r*.72} {-r*.25}Q{-r*.75} {-r*.62} {-r*.45} {-r*.68}','none','#FFFFFF',r*.12)
    return f'<g transform="translate({x} {y}) rotate({rot})">{s}</g>'
# centre heart
b.append(heart(CX,1325,700,PK,0,40,False)+heart(CX,1310,520,RD,0,0,False)+P(f'M{X(-400)} 1230Q{X(-420)} 1010 {X(-240)} 960','none','#FFFFFF',60))
BW=400
def body(path,shine):
    return P(path,'none',INK,BW+96)+P(path,'none',B1,BW)+f'<g transform="translate(0 -44)">{P(path,"none",B2,BW-110)}</g>'+(P(shine,'none',B3,42) if shine else '')
# far legs
def leg(x,y,h,c,flip=1):
    return P(f'M{x-115} {y}L{x-100} {y+h}Q{x-100} {y+h+70} {x-40*1} {y+h+70}H{x+90}Q{x+125} {y+h+70} {x+115} {y+h}L{x+125} {y}Z',c,INK,46)
b.append(leg(X(-1010),2480,360,B1)+leg(X(1180),2480,360,B1))
# tail
tl=f'M{X(1560)} 2330C{X(1720)} 2220 {X(1790)} 2030 {X(1720)} 1800'
b.append(P(tl,'none',INK,190)+P(tl,'none',B1,100))
# rear -> bottom crossing -> left lobe -> dip
p1=f'M{X(1440)} 2440C{X(1000)} 2440 {X(560)} 2480 {X(60)} 2210C{X(-560)} 1870 {X(-1230)} 1420 {X(-1090)} 830C{X(-970)} 360 {X(-300)} 330 {X(0)} 790C{X(300)} 330 {X(970)} 360 {X(1090)} 830C{X(1118)} 951 {X(1110)} 1075 {X(1072)} 1200'
b.append(body(p1,f'M{X(-1195)} 1000C{X(-1180)} 700 {X(-960)} 480 {X(-660)} 470'))
# haunch
b.append(f'<ellipse cx="{X(1420)}" cy="2440" rx="270" ry="250" fill="{B1}" stroke="{INK}" stroke-width="46"/><rect x="{X(1080)}" y="2243" width="330" height="394" fill="{B1}"/><rect x="{X(1080)}" y="2251" width="330" height="290" fill="{B2}"/><ellipse cx="{X(1420)}" cy="2396" rx="205" ry="145" fill="{B2}"/>')
# dip -> right lobe -> crossing -> front
p2=f'M{X(1090)} 830C{X(1230)} 1420 {X(560)} 1870 {X(-60)} 2210C{X(-560)} 2480 {X(-900)} 2440 {X(-1230)} 2420'
b.append(body(p2,'').replace('linecap="round"','linecap="butt"')+P(f'M{X(620)} 470C{X(920)} 460 {X(1130)} 640 {X(1185)} 900','none',B3,42))
# near legs
b.append(leg(X(-1280),2540,310,B2)+leg(X(1440),2560,290,B2))
b.append(P(f'M{X(-1360)} 2500H{X(-1200)}V2600H{X(-1360)}Z',B2)+P(f'M{X(1339)} 2505H{X(1541)}V2600H{X(1339)}Z',B2))
for x in (-1280,1440): b.append(P(f'M{X(x)-30} 2905V2870M{X(x)+40} 2905V2870','none',INK,20))
# neck + head
nk=f'M{X(-1230)} 2410C{X(-1420)} 2340 {X(-1430)} 2100 {X(-1390)} 1900'
b.append(P(nk,'none',INK,BW+86)+P(nk,'none',B2,BW-10))
b.append(P(f'M{X(-1235)} 2425L{X(-985)} 2432','none',B1,BW-6)+P(f'M{X(-1235)} 2378L{X(-985)} 2388','none',B2,BW-110))
hd=f'M{X(-1190)} 1760C{X(-1180)} 1500 {X(-1450)} 1430 {X(-1560)} 1600C{X(-1620)} 1700 {X(-1790)} 1760 {X(-1850)} 1840C{X(-1890)} 1900 {X(-1860)} 2000 {X(-1770)} 2010C{X(-1600)} 2050 {X(-1400)} 2080 {X(-1270)} 2010C{X(-1200)} 1950 {X(-1190)} 1860 {X(-1190)} 1760Z'
b.append(P(hd,B2,INK,46))
b.append(P(f'M{X(-1835)} 1925C{X(-1700)} 1960 {X(-1560)} 1950 {X(-1470)} 1880C{X(-1480)} 1990 {X(-1560)} 2025 {X(-1640)} 2010C{X(-1740)} 2000 {X(-1830)} 1990 {X(-1835)} 1925Z',B3))
b.append(P(f'M{X(-1800)} 1950Q{X(-1610)} 1990 {X(-1480)} 1870','none',INK,28))
b.append(f'<ellipse cx="{X(-1810)}" cy="1830" rx="78" ry="62" fill="{INK}"/>'+dot(X(-1830),1808,17,'#FFFFFF'))
b.append(dot(X(-1510),1700,62,INK)+dot(X(-1530),1678,22,'#FFFFFF')+P(f'M{X(-1590)} 1580Q{X(-1530)} 1545 {X(-1470)} 1580','none',INK,24)+dot(X(-1400),1850,48,PK))
b.append(P(f'M{X(-1330)} 1580C{X(-1160)} 1500 {X(-1010)} 1700 {X(-1010)} 1960C{X(-1010)} 2160 {X(-1190)} 2210 {X(-1250)} 2060C{X(-1290)} 1950 {X(-1380)} 1740 {X(-1330)} 1580Z',B1,INK,46)+P(f'M{X(-1255)} 1650C{X(-1140)} 1660 {X(-1080)} 1820 {X(-1085)} 1960','none',B2,48))
# collar
b.append(P(f'M{X(-1600)} 2150Q{X(-1420)} 2250 {X(-1215)} 2215','none',INK,140)+P(f'M{X(-1600)} 2150Q{X(-1420)} 2250 {X(-1215)} 2215','none',RD,70)+heart(X(-1450),2350,105,'#FFC93C',0,30))
# small hearts
for x,y,r,c,a in ((-1560,700,150,RD,-16),(-1640,1180,85,PK,14),(-1330,330,90,PK,12),(1560,640,150,RD,16),(1650,1130,90,PK,-12),(1330,300,90,PK,-12),(0,330,120,RD,0),(1420,1560,110,RD,14),(0,2720,150,RD,0),(-430,2760,90,PK,-14),(430,2760,90,PK,14)): b.append(heart(X(x),y,r,c,a))
for x,y,r in ((-1760,440,60),(1740,380,60),(1700,1540,50),(-760,2790,45),(760,2790,45)): b.append(star4(X(x),y,r,'#FFC93C',INK,18,.15))
f=font('bowlby-one')
p=envelope(glyph_polys(f,'LONG ON',30)[0],760,W-760,lambda u:3130-70*(1-(2*u-1)**2),lambda u:3530)
b.append(layered_text(d(p),RD,CREAM,INK,54,122,22,48,12,'#8E1230'))
p=envelope(glyph_polys(f,'LOVE',40)[0],430,W-430,lambda u:3690,lambda u:4230)
b.append(layered_text(d(p),PK,CREAM,INK,56,126,22,48,12,'#8E1230'))
save('dachshund-long-on-love',''.join(b))
