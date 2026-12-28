import os
os.environ['POD_W']='2475'; os.environ['POD_H']='1155'
from common import *
INK,CREAM='#2B1D3A','#FFF6E9'
PU,PU2='#7B5CD6','#4E3699'; TL,TL2='#2FA39A','#1E7069'; OR,OR2='#F58A3A','#C2601E'; YL='#FFC93C'; PK='#FFB3B8'; SKY='#BFE6FF'
b=[]
# ---- left: window with a crowd outside and a sleepy cat inside under a blanket
wx,wy,ww,wh=150,150,1000,760
b.append(P(rrect(wx-40,wy-40,ww+80,wh+80,70),INK))
b.append(P(rrect(wx,wy,ww,wh,50),SKY))
# crowd outside (simple round people)
b.append(f'<clipPath id="win"><path d="{rrect(wx,wy,ww,wh,50)}"/></clipPath><g clip-path="url(#win)">')
cols=['#E5484D','#FFC93C','#2FA39A','#F58A3A','#7B5CD6','#FF8FB1','#5AA9E6','#8BC34A']
import random
random.seed(7)
rows=[(wy+170,120,62),(wy+330,140,78),(wy+500,165,96)]
k=0
for ry,step,r in rows:
    x=wx-40+random.randint(0,60)
    while x<wx+ww+80:
        c=cols[k%len(cols)]; k+=1
        b.append(P(f'M{x-r*1.1} {ry+r*2.6}Q{x-r*1.1} {ry+r*.6} {x} {ry+r*.6}Q{x+r*1.1} {ry+r*.6} {x+r*1.1} {ry+r*2.6}Z',c,INK,14))
        b.append(dot(x,ry,r*.72,'#F2C9A0',INK,14))
        b.append(dot(x-r*.25,ry-r*.05,r*.08,INK)+dot(x+r*.25,ry-r*.05,r*.08,INK))
        x+=step+random.randint(0,40)
b.append('</g>')
# muntins + frame
b.append(P(f'M{wx+ww/2} {wy}V{wy+wh}M{wx} {wy+wh*0.45}H{wx+ww}','none',INK,44)+P(f'M{wx+ww/2} {wy}V{wy+wh}M{wx} {wy+wh*0.45}H{wx+ww}','none',CREAM,20))
b.append(P(rrect(wx,wy,ww,wh,50),'none',CREAM,22))
# curtains
for s in (-1,1):
    x0=wx+ww/2+s*(ww/2+40)
    cur=f'M{x0} {wy-70}L{x0-s*190} {wy-70}Q{x0-s*110} {wy+320} {x0-s*210} {wy+wh+40}L{x0} {wy+wh+40}Z'
    b.append(P(cur,PU,INK,26)+P(f'M{x0-s*80} {wy-40}Q{x0-s*50} {wy+360} {x0-s*100} {wy+wh}','none',PU2,22))
b.append(P(rrect(wx-110,wy-110,ww+220,70,35),OR,INK,22))
# sill
b.append(P(rrect(wx-110,wy+wh+20,ww+220,90,40),OR,INK,24))
# sleepy cat in blanket on the sill
cx,cy=wx+ww/2-60,wy+wh+10
blk=f'M{cx-360} {cy+90}Q{cx-380} {cy-170} {cx-120} {cy-200}Q{cx+200} {cy-230} {cx+330} {cy-60}Q{cx+380} {cy+60} {cx+340} {cy+90}Z'
b.append(P(blk,TL,INK,26))
for k in range(-2,3): b.append(P(f'M{cx+k*120} {cy-180}Q{cx+k*110-20} {cy-40} {cx+k*120} {cy+80}','none',TL2,18,'stroke-dasharray="26 22"'))
hx,hy=cx-210,cy-210
b.append(P(f'M{hx-140} {hy-40}L{hx-120} {hy-200}L{hx-30} {hy-110}Z',OR,INK,22)+P(f'M{hx+140} {hy-40}L{hx+120} {hy-200}L{hx+30} {hy-110}Z',OR,INK,22))
b.append(f'<ellipse cx="{hx}" cy="{hy}" rx="170" ry="140" fill="{OR}" stroke="{INK}" stroke-width="24"/>')
b.append(P(f'M{hx-118} {hy-150}l40 -10M{hx+80} {hy-150}l38 10','none',OR2,14))
for ex in (-70,70): b.append(P(f'M{hx+ex-38} {hy-10}Q{hx+ex} {hy+22} {hx+ex+38} {hy-10}','none',INK,18))
b.append(f'<ellipse cx="{hx-110}" cy="{hy+45}" rx="34" ry="22" fill="{PK}"/><ellipse cx="{hx+110}" cy="{hy+45}" rx="34" ry="22" fill="{PK}"/>')
b.append(P(f'M{hx-16} {hy+30}h32l-16 18z',PK,INK,8)+P(f'M{hx} {hy+48}q-20 26 -44 10M{hx} {hy+48}q20 26 44 10','none',INK,10))
# little mug on sill
mx,my=cx+250,cy-90
b.append(P(f'M{mx+50} {my-40}c60 0 60 70 0 70','none',INK,34)+P(f'M{mx+50} {my-40}c60 0 60 70 0 70','none',YL,14))
b.append(P(f'M{mx-60} {my-70}H{mx+60}L{mx+52} {my+50}H{mx-52}Z',YL,INK,18))
for sx in (-25,25):
    st=f'M{mx+sx} {my-100}c-20 -25 20 -40 0 -70'
    b.append(P(st,'none',INK,20)+P(st,'none','#FFFFFF',8))
# zzz
f=font('chango'); g2=font('bowlby-one')
for i,(x,y,s) in enumerate(((cx-420,wy+560,55),(cx-480,wy+450,75))):
    zp=envelope(glyph_polys(g2,'Z')[0],x-s/2,x+s/2,lambda u,y=y,s=s:y-s,lambda u,y=y:y)
    b.append(P(d(zp),CREAM,INK,14))
for x,y,r in ((90,1010,34),(1240,1030,38),(1260,110,30),(70,90,30)): b.append(star4(x,y,r,YL,INK,8,.16))
# ---- right: lettering
p0=envelope(glyph_polys(g2,"IT'S TOO",22)[0],1470,2230,lambda u:150,lambda u:350)
p1=envelope(glyph_polys(f,'PEOPLEY',8)[0],1340,2360,lambda u:420-40*(1-(2*u-1)**2),lambda u:720-12*(1-(2*u-1)**2))
p2=envelope(glyph_polys(g2,'OUTSIDE',24)[0],1450,2250,lambda u:790,lambda u:1000)
b.append(layered_text(d(p0),TL,CREAM,INK,20,46,6,14,8,TL2))
b.append(layered_text(d(p1),PU,CREAM,INK,24,56,10,20,10,PU2))
b.append(layered_text(d(p2),OR,CREAM,INK,22,50,8,18,8,OR2))
for x,y,r in ((1380,270,36),(2340,240,40),(1390,900,34),(2350,920,38)): b.append(star4(x,y,r,YL,INK,8,.16))
save('its-too-peopley-outside-mug',''.join(b))
