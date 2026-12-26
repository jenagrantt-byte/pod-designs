import os
os.environ['POD_W']='2475'; os.environ['POD_H']='1155'
from common import *
INK,CREAM='#2A1712','#FFF4E2'
BR1,BR2,BR3='#5C3220','#8E5232','#C98A55'; TL,TL2='#2FA39A','#1E7069'; RD,RD2='#D7263D','#A31A2E'; YL='#FFC93C'; PK='#FFB3B8'
b=[]
mx,my=620,640
# saucer
b.append(f'<ellipse cx="{mx}" cy="{my+330}" rx="470" ry="80" fill="{CREAM}" stroke="{INK}" stroke-width="26"/>')
# handle
h=f'M{mx+270} {my-120}C{mx+460} {my-140} {mx+470} {my+190} {mx+260} {my+190}'
b.append(P(h,'none',INK,110)+P(h,'none',TL,58))
body=f'M{mx-300} {my-220}H{mx+300}L{mx+265} {my+260}Q{mx+255} {my+330} {mx+185} {my+330}H{mx-185}Q{mx-255} {my+330} {mx-265} {my+260}Z'
b.append(P(body,TL,INK,28))
b.append(f'<clipPath id="mb"><path d="{body}"/></clipPath><g clip-path="url(#mb)">'+P(f'M{mx+150} {my-230}L{mx+120} {my+340}','none','#5CC8BF',60)+P(f'M{mx-330} {my+240}H{mx+330}','none',TL2,50)+'</g>'+P(body,'none',INK,28))
# rim and cocoa
b.append(f'<ellipse cx="{mx}" cy="{my-220}" rx="300" ry="60" fill="{CREAM}" stroke="{INK}" stroke-width="28"/><ellipse cx="{mx}" cy="{my-215}" rx="258" ry="40" fill="{BR1}"/>')
# marshmallows peeking
for x,y,r in ((-130,-250,-12),(40,-262,8),(170,-245,18)):
    b.append(f'<rect x="-52" y="-38" width="104" height="76" rx="22" transform="translate({mx+x} {my+y}) rotate({r})" fill="#FFFFFF" stroke="{INK}" stroke-width="16"/>')
# face on mug
for ex in (-110,110):
    b.append(dot(mx+ex,my-40,40,INK)+dot(mx+ex+12,my-54,13,'#FFFFFF'))
b.append(P(f'M{mx-55} {my+20}Q{mx} {my+80} {mx+55} {my+20}','none',INK,20))
b.append(f'<ellipse cx="{mx-185}" cy="{my+25}" rx="48" ry="30" fill="{PK}"/><ellipse cx="{mx+185}" cy="{my+25}" rx="48" ry="30" fill="{PK}"/>')
# bow tie + pro badge
b.append(P(f'M{mx} {my+130}L{mx-110} {my+80}V{my+180}Z',RD,INK,18)+P(f'M{mx} {my+130}L{mx+110} {my+80}V{my+180}Z',RD,INK,18)+dot(mx,my+130,32,RD2,INK,16))
b.append(dot(mx-180,my+190,62,YL,INK,16)+star4(mx-180,my+190,34,CREAM,None,0,.2))
# steam
for sx in (-110,10,120):
    s=f'M{mx+sx} {my-300}c-45 -50 45 -80 0 -140'
    b.append(P(s,'none',INK,40)+P(s,'none','#FFFFFF',18))
for x,y,r in ((160,250,46),(1090,230,42),(170,880,40),(1100,860,48)): b.append(star4(x,y,r,YL,INK,10,.16))
# text right half
f=font('chango'); g2=font('bowlby-one')
p0=envelope(glyph_polys(g2,'PROFESSIONAL',18)[0],1390,2290,lambda u:250,lambda u:420)
p1=envelope(glyph_polys(f,'HOT COCOA',8)[0],1330,2350,lambda u:470-30*(1-(2*u-1)**2),lambda u:760-10*(1-(2*u-1)**2))
p2=envelope(glyph_polys(g2,'DRINKER',26)[0],1450,2230,lambda u:820,lambda u:1010)
b.append(layered_text(d(p0),TL,CREAM,INK,20,46,6,14,8,TL2))
b.append(layered_text(d(p1),BR3,CREAM,INK,24,56,10,20,10,BR1))
b.append(layered_text(d(p2),RD,CREAM,INK,22,50,8,18,8,RD2))
save('professional-hot-cocoa-drinker-mug',''.join(b))
