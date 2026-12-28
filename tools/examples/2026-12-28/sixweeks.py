import os
os.environ['POD_W']='3531'; os.environ['POD_H']='2352'
from common import *
INK,CREAM='#2A1C16','#FFF8EE'
BR,BR2,BR3='#9A6236','#6E4222','#C98E5C'; RD,RD2='#E0483E','#A82E27'; B1,B2,B3='#2B6CB0','#5AA9E6','#BFE6FF'; YL='#FFC93C'; PK='#FFB3B8'
b=[]; X=lambda x:CX+x
f=font('chango'); g2=font('bowlby-one')
# top: SIX MORE WEEKS arched
t1=envelope(glyph_polys(f,'SIX MORE WEEKS',10)[0],200,W-200,lambda u:110+170*(2*u-1)**2,lambda u:640+120*(2*u-1)**2)
b.append(layered_text(d(t1),B2,CREAM,INK,46,108,0,38,12,B1))
# groundhog in burrow at center
gx,gy=CX,1500
b0=len(b)
# snow mound with hole
mound=f'M{gx-720} {gy+330}Q{gx-560} {gy-40} {gx} {gy-10}Q{gx+560} {gy-40} {gx+720} {gy+330}Z'
b.append(P(mound,'#F4FBFF',INK,36))
b.append(P(f'M{gx-560} {gy+150}Q{gx-300} {gy+60} {gx-120} {gy+150}M{gx+140} {gy+120}Q{gx+340} {gy+60} {gx+540} {gy+170}','none',B3,30))
b.append(f'<ellipse cx="{gx}" cy="{gy+40}" rx="330" ry="90" fill="#3B2A22" stroke="{INK}" stroke-width="30"/>')
# body
bod=f'M{gx-260} {gy+40}Q{gx-300} {gy-420} {gx} {gy-470}Q{gx+300} {gy-420} {gx+260} {gy+40}Z'
b.append(P(bod,BR,INK,34))
b.append(P(f'M{gx-150} {gy+40}Q{gx-170} {gy-230} {gx} {gy-260}Q{gx+170} {gy-230} {gx+150} {gy+40}Z',BR3))
# head
hx,hy=gx,gy-560
for s in (-1,1):
    b.append(dot(hx+s*200,hy-160,62,BR,INK,26)+dot(hx+s*200,hy-160,28,PK))
b.append(f'<ellipse cx="{hx}" cy="{hy}" rx="290" ry="250" fill="{BR}" stroke="{INK}" stroke-width="34"/>')
b.append(f'<ellipse cx="{hx}" cy="{hy+80}" rx="170" ry="120" fill="{BR3}"/>')
# eyes: a little worried
for s in (-1,1):
    b.append(dot(hx+s*110,hy-40,46,INK)+dot(hx+s*110+14,hy-56,16,'#FFFFFF'))
    b.append(P(f'M{hx+s*170} {hy-130}L{hx+s*60} {hy-110}','none',INK,22))
b.append(f'<ellipse cx="{hx}" cy="{hy+40}" rx="52" ry="36" fill="{INK}"/>')
b.append(P(f'M{hx} {hy+76}V{hy+110}M{hx-60} {hy+110}Q{hx} {hy+150} {hx+60} {hy+110}','none',INK,18))
b.append(P(rrect(hx-42,hy+118,84,70,14),'#FFFFFF',INK,14)+P(f'M{hx} {hy+120}V{hy+186}','none',INK,10))
b.append(f'<ellipse cx="{hx-185}" cy="{hy+70}" rx="46" ry="28" fill="{PK}"/><ellipse cx="{hx+185}" cy="{hy+70}" rx="46" ry="28" fill="{PK}"/>')
# beanie
by=hy-170
hat=f'M{hx-260} {by+30}Q{hx-250} {by-300} {hx} {by-310}Q{hx+250} {by-300} {hx+260} {by+30}Z'
b.append(P(hat,RD,INK,32))
for k in range(-3,4): b.append(P(f'M{hx+k*65} {by+10}Q{hx+k*55} {by-160} {hx+k*30} {by-280}','none',RD2,18))
b.append(P(rrect(hx-300,by-20,600,120,50),CREAM,INK,32)+''.join(P(f'M{hx+k*75} {by}V{by+80}','none','#D7E3F0',20) for k in range(-3,4)))
b.append(dot(hx,by-330,88,CREAM,INK,28))
# paws holding the edge
for s in (-1,1):
    b.append(f'<ellipse cx="{gx+s*190}" cy="{gy+10}" rx="95" ry="62" fill="{BR}" stroke="{INK}" stroke-width="26"/>')
    b.append(P(f'M{gx+s*160} {gy+30}v30M{gx+s*200} {gy+34}v30M{gx+s*240} {gy+30}v28','none',INK,12))
gh=''.join(b[b0:]); del b[b0:]
b.append(f'<g transform="translate({gx} {gy+330}) scale(0.72) translate({-gx} {-(gy+330)})">'+gh+'</g>')
# calendar on left showing a heart-free plain page with snowflake, thermometer on right
cx0,cy0=X(-1150),1450
b.append(P(rrect(cx0-280,cy0-300,560,600,60),CREAM,INK,32)+P(rrect(cx0-280,cy0-300,560,170,60),RD,INK,32)+P(f'M{cx0-280} {cy0-160}H{cx0+280}','none',RD,40))
for s in (-1,1): b.append(P(rrect(cx0+s*150-24,cy0-360,48,130,22),'#C9D3DD',INK,20))
# 6 weeks drawn as 6 rows of little boxes x7
for r in range(6):
    for c in range(7):
        x=cx0-225+c*66; y=cy0-90+r*62
        b.append(P(rrect(x,y,48,44,10),B3 if (r+c)%2 else '#E3F1FB','none',0))
b.append(P(f'M{cx0-240} {cy0-100}L{cx0+240} {cy0+290}','none',RD,0))
b.append(flake(cx0,cy0+100,130,'#FFFFFF',INK))
# thermometer right
tx,ty=X(1150),1400
b.append(P(rrect(tx-70,ty-420,140,640,70),CREAM,INK,30)+dot(tx,ty+260,140,B2,INK,30)+P(rrect(tx-30,ty-120,60,360,30),B2)+dot(tx,ty+260,100,B2))
for k in range(6): b.append(P(f'M{tx+70} {ty-360+k*90}h70','none',INK,34)+P(f'M{tx+80} {ty-360+k*90}h50','none',B3,14))
b.append(dot(tx-40,ty+220,30,'#FFFFFF','none',0))
# snowflakes and stars
for x,y,r in ((-1600,700,60),(1600,720,64),(-1650,1300,50),(1650,1300,52),(-620,800,44),(640,800,46),(-800,2150,48),(800,2150,50)):
    b.append(flake(X(x),y,r,B3,INK))
# bottom: OF WINTER
t2=envelope(glyph_polys(g2,'OF WINTER',34)[0],X(-1050),X(1050),lambda u:1880,lambda u:2240)
b.append(layered_text(d(t2),RD,CREAM,INK,34,84,0,28,10,RD2))
save('six-more-weeks-of-winter-hoodie',''.join(b))
