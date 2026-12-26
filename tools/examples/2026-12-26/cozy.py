import os
os.environ['POD_W']='3531'; os.environ['POD_H']='2352'
from common import *
INK,CREAM='#2B1A14','#FFF6E8'
RD,RD2='#E0483E','#A82E27'; OR='#F59E3B'; YL='#FFD166'; GR,GR2='#3E8E6E','#2A6650'; BR='#8E5232'; BL='#9ED2FF'
b=[]; X=lambda x:CX+x
f=font('chango'); g2=font('bowlby-one')
t1=envelope(glyph_polys(f,'COZY SEASON',10)[0],230,W-230,lambda u:90+110*(2*u-1)**2,lambda u:680+50*(2*u-1)**2)
b.append(layered_text(d(t1),OR,CREAM,INK,48,110,16,40,12,RD2))
# loading bar
bx,by,bw,bh=X(-1350),1110,2700,400
b.append(P(rrect(bx-40,by-40,bw+80,bh+80,110),INK)+P(rrect(bx,by,bw,bh,80),CREAM))
n,fill=10,8
gap=34; sw=(bw-60-gap*(n-1))/n
cols=['#E0483E','#E8573B','#EE6A39','#F27D38','#F59E3B','#F7B144','#F9C24F','#FBD25C']
for i in range(fill):
    x=bx+30+i*(sw+gap)
    b.append(P(rrect(x,by+30,sw,bh-60,40),cols[i],INK,18)+P(rrect(x+22,by+52,sw-44,60,30),'#FFFFFF','none',0,'opacity="0.35"'))
for i in range(fill,n):
    x=bx+30+i*(sw+gap)
    b.append(P(rrect(x,by+30,sw,bh-60,40),'none','#D9C8B4',18,'stroke-dasharray="40 30"'))
# percent bubble
px=bx+30+fill*(sw+gap)-gap/2
b.append(P(f'M{px-190} {by-330}H{px+190}Q{px+240} {by-330} {px+240} {by-280}V{by-150}Q{px+240} {by-100} {px+190} {by-100}H{px+50}L{px} {by-40}L{px-50} {by-100}H{px-190}Q{px-240} {by-100} {px-240} {by-150}V{by-280}Q{px-240} {by-330} {px-190} {by-330}Z',GR,INK,30))
pt=envelope(glyph_polys(g2,'80%',20)[0],px-170,px+170,lambda u:by-300,lambda u:by-130)
b.append(P(d(pt),CREAM))
# icons left: mug, right: pine tree; small socks and snowflakes
def mug(x,y,s):
    body=f'M{x-150*s} {y-150*s}H{x+150*s}L{x+130*s} {y+150*s}Q{x+125*s} {y+190*s} {x+85*s} {y+190*s}H{x-85*s}Q{x-125*s} {y+190*s} {x-130*s} {y+150*s}Z'
    hd=f'M{x+140*s} {y-80*s}C{x+250*s} {y-90*s} {x+250*s} {y+110*s} {x+135*s} {y+110*s}'
    o=P(hd,'none',INK,70*s)+P(hd,'none',RD,34*s)+P(body,RD,INK,24)
    o+=P(f'M{x-145*s} {y+20*s}H{x+145*s}','none',CREAM,30*s,'stroke-dasharray="30 26"')
    o+=f'<ellipse cx="{x}" cy="{y-150*s}" rx="{150*s}" ry="{34*s}" fill="{BR}" stroke="{INK}" stroke-width="22"/>'
    for sx in (-60,40):
        st=f'M{x+sx*s} {y-210*s}c-30 -40 30 -60 0 -110'
        o+=P(st,'none',INK,30)+P(st,'none','#FFFFFF',12)
    return o
def tree(x,y,s):
    return P(f'M{x} {y-330*s}L{x+150*s} {y-130*s}H{x+80*s}L{x+210*s} {y+70*s}H{x-210*s}L{x-80*s} {y-130*s}H{x-150*s}Z',GR,INK,24)+P(f'M{x-30*s} {y+70*s}V{y+150*s}H{x+30*s}V{y+70*s}',BR,INK,18)+P(f'M{x} {y-330*s}L{x+60*s} {y-250*s}L{x} {y-265*s}L{x-60*s} {y-250*s}Z',CREAM)+P(f'M{x-150*s} {y-130*s}L{x-100*s} {y-90*s}L{x-40*s} {y-125*s}L{x+30*s} {y-90*s}L{x+100*s} {y-125*s}L{x+150*s} {y-130*s}',CREAM)
b.append(mug(X(-1300),1930,1.0)+tree(X(1300),1985,0.9))
t2=envelope(glyph_polys(g2,'LOADING...',30)[0],X(-880),X(880),lambda u:1690,lambda u:2060)
b.append(layered_text(d(t2),RD,CREAM,INK,34,80,10,26,10,RD2))
for x,y,r in ((-1620,560,55),(1620,600,60),(-1650,1250,45),(1650,1200,48),(-760,2200,40),(760,2210,42)):
    b.append(flake(X(x),y,r,BL,INK))
save('cozy-season-loading-hoodie',''.join(b))
