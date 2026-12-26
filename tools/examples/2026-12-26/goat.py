import os
os.environ['POD_W']='2475'; os.environ['POD_H']='1155'
from common import *
INK,CREAM='#3A1410','#FFF7EA'
RD,RD2='#D7263D','#9E1B2C'; GD,GD2='#F2B632','#B8801B'; PK,PK2='#FF9DB5','#E0668A'; TN='#E8D3B4'; BRN='#7A4A2B'
b=[]
gx,gy=600,600
def blossom(x,y,r):
    o=''
    for k in range(5):
        a=math.radians(k*72-90)
        o+=dot(x+r*.62*math.cos(a),y+r*.62*math.sin(a),r*.5,PK,INK,10)
    return o+dot(x,y,r*.32,GD,INK,8)
# branch
br=f'M60 160C300 210 420 120 620 150S900 120 1100 70'
b.append(P(br,'none',INK,46)+P(br,'none',BRN,22))
for x,y,r in ((180,170,62),(420,150,54),(760,135,60),(1010,95,52),(300,250,38),(900,190,36)): b.append(blossom(x,y,r))
# lantern hanging right
lx,ly=1110,470
b.append(P(f'M{lx} 110V{ly-190}','none',INK,14))
b.append(P(rrect(lx-70,ly-210,140,46,12),GD,INK,14)+P(rrect(lx-70,ly+170,140,46,12),GD,INK,14))
b.append(f'<ellipse cx="{lx}" cy="{ly}" rx="125" ry="180" fill="{RD}" stroke="{INK}" stroke-width="22"/>')
for k in (-0.55,0,0.55): b.append(f'<ellipse cx="{lx}" cy="{ly}" rx="{125*abs(k) if k else 1}" ry="185" fill="none" stroke="{RD2}" stroke-width="10"/>')
b.append(P(f'M{lx-30} {ly+216}V{ly+330}M{lx} {ly+216}V{ly+350}M{lx+30} {ly+216}V{ly+330}','none',GD2,14))
# goat body
body=f'M{gx-260} {gy+460}C{gx-300} {gy+200} {gx-200} {gy+80} {gx} {gy+80}C{gx+200} {gy+80} {gx+300} {gy+200} {gx+260} {gy+460}Z'
b.append(P(body,CREAM,INK,26))
b.append(P(f'M{gx-140} {gy+190}Q{gx} {gy+260} {gx+140} {gy+190}L{gx+120} {gy+250}Q{gx} {gy+320} {gx-120} {gy+250}Z',RD,INK,16)+dot(gx,gy+300,34,GD,INK,12))

for hx in (-130,130): b.append(P(rrect(gx+hx-70,gy+400,140,80,30),TN,INK,20)+P(f'M{gx+hx} {gy+410}V{gy+478}','none',INK,12))
# horns (curled)
for s in (-1,1):
    hn=f'M{gx+s*90} {gy-250}C{gx+s*120} {gy-430} {gx+s*330} {gy-420} {gx+s*330} {gy-290}C{gx+s*330} {gy-210} {gx+s*240} {gy-200} {gx+s*230} {gy-260}'
    b.append(P(hn,'none',INK,78)+P(hn,'none',TN,46)+P(hn,'none',GD2,10,'stroke-dasharray="14 26"'))
# ears
for s in (-1,1):
    ear=f'M{gx+s*170} {gy-150}C{gx+s*330} {gy-200} {gx+s*400} {gy-120} {gx+s*360} {gy-70}C{gx+s*300} {gy-40} {gx+s*220} {gy-70} {gx+s*170} {gy-90}Z'
    b.append(P(ear,CREAM,INK,22)+P('M0 0'))
    b.append(f'<ellipse cx="{gx+s*290}" cy="{gy-110}" rx="55" ry="22" fill="{PK}" transform="rotate({s*-12} {gx+s*290} {gy-110})"/>')
# head
head=f'M{gx} {gy-300}C{gx+160} {gy-300} {gx+200} {gy-190} {gx+180} {gy-60}C{gx+160} {gy+60} {gx+110} {gy+150} {gx} {gy+150}C{gx-110} {gy+150} {gx-160} {gy+60} {gx-180} {gy-60}C{gx-200} {gy-190} {gx-160} {gy-300} {gx} {gy-300}Z'
b.append(P(head,CREAM,INK,26))
b.append(P(f'M{gx-70} {gy-300}Q{gx-20} {gy-360} {gx} {gy-300}Q{gx+30} {gy-370} {gx+80} {gy-295}','none',INK,18))
# eyes, muzzle, beard
for s in (-1,1): b.append(dot(gx+s*85,gy-110,34,INK)+dot(gx+s*85+10,gy-122,11,'#FFFFFF'))
b.append(f'<ellipse cx="{gx}" cy="{gy+70}" rx="95" ry="70" fill="{TN}" stroke="{INK}" stroke-width="16"/>')
b.append(P(f'M{gx-45} {gy+45}l18 22M{gx+45} {gy+45}l-18 22','none',INK,12)+P(f'M{gx-30} {gy+95}Q{gx} {gy+118} {gx+30} {gy+95}','none',INK,12))
b.append(f'<ellipse cx="{gx-150}" cy="{gy-30}" rx="40" ry="24" fill="{PK}"/><ellipse cx="{gx+150}" cy="{gy-30}" rx="40" ry="24" fill="{PK}"/>')
b.append(P(f'M{gx-55} {gy+140}Q{gx-30} {gy+290} {gx} {gy+330}Q{gx+30} {gy+290} {gx+55} {gy+140}Z','#FFFFFF',INK,16)+P(f'M{gx} {gy+170}V{gy+290}','none','#E6DACB',10))
# coins / sparkles
for x,y,r in ((150,560,44),(170,900,36),(1150,960,40)): b.append(star4(x,y,r,GD,INK,10,.18))
b.append(dot(260,1000,52,GD,INK,14)+P(rrect(238,978,44,44,6),RD,INK,8))
# text right
f=font('chango'); g2=font('bowlby-one')
p0=envelope(glyph_polys(g2,'YEAR OF THE',22)[0],1460,2240,lambda u:150,lambda u:310)
p1=envelope(glyph_polys(f,'GOAT',14)[0],1380,2320,lambda u:360-40*(1-(2*u-1)**2),lambda u:760-10*(1-(2*u-1)**2))
p2=envelope(glyph_polys(g2,'2027',40)[0],1560,2140,lambda u:820,lambda u:1030)
b.append(layered_text(d(p0),GD,CREAM,INK,20,46,6,14,8,GD2))
b.append(layered_text(d(p1),RD,CREAM,INK,26,60,10,22,10,RD2))
b.append(layered_text(d(p2),GD,CREAM,INK,22,52,8,18,8,GD2))
for x,y in ((1420,925),(2280,925)): b.append(blossom(x,y,52))
save('year-of-the-goat-2027-mug',''.join(b))
