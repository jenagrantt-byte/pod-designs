from common import *
INK,CREAM='#12203F','#FFFFFF'
B1,B2,B3='#2B6CB0','#5AA9E6','#BFE6FF'; RD,RD2='#E5484D','#A8282D'; YL='#FFC93C'; PK='#FFB3C1'
b=[]; X=lambda x:CX+x
f=font('chango'); g2=font('bowlby-one')
# top text
t1=envelope(glyph_polys(f,'WIND CHILL',10)[0],260,W-260,lambda u:180+260*(2*u-1)**2,lambda u:900+200*(2*u-1)**2)
b.append(layered_text(d(t1),B2,CREAM,INK,54,124,18,44,12,B1))
# cloud face
cx,cy=X(-520),2150
circ=[(-420,60,330),(-80,-200,420),(330,-60,380),(560,180,280),(-640,250,240),(0,200,420),(-330,300,300),(330,280,300)]
g=''.join(dot(cx+x,cy+y,r+46,INK) for x,y,r in circ)
g+=''.join(dot(cx+x,cy+y,r,'#F4FBFF') for x,y,r in circ)
g+=P(f'M{cx-700} {cy+330}Q{cx} {cy+560} {cx+700} {cy+300}','none','#D6ECFA',70,'opacity="0.9"')
# closed squinting eyes
for ex in (-250,130):
    g+=P(f'M{cx+ex-90} {cy-80}Q{cx+ex} {cy-170} {cx+ex+90} {cy-80}','none',INK,40)
g+=P(f'M{cx-330} {cy-220}l140 -50M{cx+50} {cy-270}l150 40','none',INK,34)
# puffed cheeks
g+=f'<ellipse cx="{cx-310}" cy="{cy+60}" rx="120" ry="80" fill="{PK}"/><ellipse cx="{cx+230}" cy="{cy+50}" rx="120" ry="80" fill="{PK}"/>'
# blowing mouth
g+=f'<ellipse cx="{cx+330}" cy="{cy+90}" rx="70" ry="95" fill="{INK}"/><ellipse cx="{cx+330}" cy="{cy+90}" rx="34" ry="52" fill="#3B4F7A"/>'
# knit beanie on cloud
bx,by=cx-80,cy-520
hat=f'M{bx-330} {by+40}Q{bx-320} {by-380} {bx} {by-400}Q{bx+320} {by-380} {bx+330} {by+40}Z'
g+=P(hat,RD,INK,40)
for k in range(-3,4): g+=P(f'M{bx+k*85} {by+20}Q{bx+k*70} {by-200} {bx+k*40} {by-360}','none',RD2,22)
g+=P(rrect(bx-380,by-20,760,150,60),CREAM,INK,40)+''.join(P(f'M{bx+k*95} {by+5}V{by+105}','none','#D7E3F0',24) for k in range(-3,4))
g+=dot(bx,by-430,110,CREAM,INK,36)
b.append(g)
# wind gusts with curls
gusts=[(cy-260,X(-60),X(1500),-1),(cy+90,X(0),X(1650),1),(cy+440,X(-80),X(1450),-1)]
for y,x0,x1,s in gusts:
    w=f'M{x0} {y}C{x0+500} {y-120*s} {x1-600} {y+120*s} {x1} {y}c140 0 170 -190 30 -210c-90 -10 -130 80 -60 120'
    b.append(P(w,'none',INK,90)+P(w,'none',B3,44))
for x,y,r in ((600,-420,95),(1050,-120,80),(1450,250,90),(800,320,70),(1250,620,75),(-1550,-500,70),(-1550,700,85),(1650,-700,60)):
    b.append(flake(X(x),cy+y,r,'#FFFFFF',INK))
# ribbon with CLUB
ry=3600
band=f'M{X(-1500)} {ry-330}H{X(1500)}L{X(1350)} {ry}L{X(1500)} {ry+330}H{X(-1500)}L{X(-1350)} {ry}Z'
tails=f'M{X(-1500)} {ry-230}L{X(-1820)} {ry-230}L{X(-1650)} {ry+40}L{X(-1820)} {ry+300}L{X(-1500)} {ry+300}Z'
b.append(P(tails,RD2,INK,46))
b.append(P(f'M{X(1500)} {ry-230}L{X(1820)} {ry-230}L{X(1650)} {ry+40}L{X(1820)} {ry+300}L{X(1500)} {ry+300}Z',RD2,INK,46))
b.append(P(band,RD,INK,50)+P(f'M{X(-1380)} {ry-260}H{X(1380)}M{X(-1380)} {ry+260}H{X(1380)}','none','#FF7A7E',26,'stroke-dasharray="70 50"'))
t2=envelope(glyph_polys(f,'CLUB',40)[0],X(-900),X(900),lambda u:ry-250,lambda u:ry+250)
b.append(layered_text(d(t2),CREAM,CREAM,INK,8,70,10,22,8,'#5E1612'))
for x in (-1150,1150): b.append(star4(X(x),ry,120,YL,INK,22,.18))
save('wind-chill-club',''.join(b))
