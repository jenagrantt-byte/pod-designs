from common import *
INK,CREAM='#2A1A2E','#FFF6E8'
RD,RD2='#D94B4B','#9E2E2E'; TL,TL2='#2F9C95','#1F6C67'; MU,MU2='#E9B23C','#B5821B'; PU,PU2='#8A63D2','#5E3FA0'; PK,PK2='#F49AB5','#C9658A'; NV,NV2='#3A5BA0','#263E73'
b=[]; X=lambda x:CX+x
f=font('chango'); g2=font('bowlby-one')
# top line arched
t1=on_arc(glyph_polys(g2,'MY  WEEKEND  IS',30)[0],CX,2150,1450,340,-60,60)
b.append(layered_text(d(t1),TL,CREAM,INK,40,96,0,34,10,TL2))
# stack of books
books=[(1150,2150,300,RD,RD2,-2),(1040,2450,280,NV,NV2,3),(1200,2730,300,MU,MU2,-1),(980,3010,260,PU,PU2,2),(1120,3270,280,PK,PK2,-3)]
yb=3520
stack=[]
for w,_,h,c,c2,rot in books[::-1]:
    yb-=h
    stack.append((w,yb,h,c,c2,rot))
g=''
for w,y,h,c,c2,rot in stack:
    x=CX-w
    ww=2*w
    o=f'<g transform="rotate({rot} {CX} {y+h/2})">'
    o+=P(rrect(x,y,ww,h,40),c,INK,40)
    # pages edge on right
    o+=P(rrect(x+ww-150,y+40,120,h-80,20),CREAM,INK,22)+''.join(P(f'M{x+ww-140} {y+60+k*(h-120)/4}H{x+ww-40}','none','#D9C8B4',10) for k in range(1,4))
    # spine bands
    o+=P(f'M{x+140} {y+18}V{y+h-18}M{x+220} {y+18}V{y+h-18}','none',c2,30)
    o+=P(rrect(x+380,y+h/2-55,ww-760,110,50),CREAM,INK,18)
    o+=P(f'M{x+430} {y+h/2}H{x+ww-430}','none',c2,26,'stroke-dasharray="90 40"')
    o+=P(f'M{x+60} {y+40}Q{x+ww/2} {y+20} {x+ww-170} {y+40}','none','#FFFFFF',18,'opacity="0.35"')
    o+='</g>'
    g+=o
b.append(g)
# mug on top of stack + cat reading? keep: mug with heart and steam, plus bookmark ribbon
topy=stack[-1][1]
mx,my=X(-420),topy-260
body=f'M{mx-230} {my-200}H{mx+230}L{mx+200} {my+220}Q{mx+190} {my+260} {mx+140} {my+260}H{mx-140}Q{mx-190} {my+260} {mx-200} {my+220}Z'
hd=f'M{mx+215} {my-110}C{mx+400} {my-120} {mx+400} {my+170} {mx+205} {my+160}'
b.append(P(hd,'none',INK,110)+P(hd,'none',RD,56)+P(body,RD,INK,36))
b.append(f'<ellipse cx="{mx}" cy="{my-200}" rx="230" ry="52" fill="#7A4A2E" stroke="{INK}" stroke-width="34"/>')
hx,hy=mx,my+40
b.append(P(f'M{hx} {hy+90}C{hx-150} {hy-10} {hx-110} {hy-120} {hx} {hy-50}C{hx+110} {hy-120} {hx+150} {hy-10} {hx} {hy+90}Z',CREAM,INK,20))
for sx in (-90,60):
    st=f'M{mx+sx} {my-290}c-60 -70 60 -110 0 -200'
    b.append(P(st,'none',INK,48)+P(st,'none','#FFFFFF',20))
# reading glasses on top book
gx,gy=X(380),topy-70
for s in (-1,1):
    b.append(f'<circle cx="{gx+s*150}" cy="{gy}" r="120" fill="#CDEBFF" fill-opacity="0.75" stroke="{INK}" stroke-width="38"/>')
b.append(P(f'M{gx-40} {gy-10}Q{gx} {gy-50} {gx+40} {gy-10}','none',INK,34)+P(f'M{gx-270} {gy-20}L{gx-420} {gy+40}M{gx+270} {gy-20}L{gx+420} {gy+40}','none',INK,34))
b.append(P(f'M{gx-200} {gy-60}l60 -30','none','#FFFFFF',22)+P(f'M{gx+100} {gy-60}l60 -30','none','#FFFFFF',22))
# hearts + stars around
def heart(x,y,s,c):
    return P(f'M{x} {y+70*s}C{x-120*s} {y-10*s} {x-90*s} {y-100*s} {x} {y-40*s}C{x+90*s} {y-100*s} {x+120*s} {y-10*s} {x} {y+70*s}Z',c,INK,22)
for x,y,s,c in ((-1500,1950,1.3,PK),(1500,1900,1.1,RD),(-1600,3150,1.0,MU),(1580,3200,1.2,PK)): b.append(heart(X(x),y,s,c))
for x,y,r in ((-1720,1180,70),(1720,1180,80),(-1650,2550,60),(1650,2600,64)): b.append(star4(X(x),y,r,MU,INK,18,.16))
# bottom words
t2=envelope(glyph_polys(f,'FULLY',14)[0],X(-1250),X(1250),lambda u:3620+60*(2*u-1)**2,lambda u:3950)
t3=envelope(glyph_polys(f,'BOOKED',12)[0],X(-1650),X(1650),lambda u:3980,lambda u:4230-70*(2*u-1)**2)
b.append(layered_text(d(t2),MU,CREAM,INK,40,96,0,34,10,MU2))
b.append(layered_text(d(t3),RD,CREAM,INK,44,104,0,38,10,RD2))
save('my-weekend-is-fully-booked',''.join(b))
