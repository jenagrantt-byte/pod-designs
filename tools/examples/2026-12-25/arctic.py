from lib import *
INK,CREAM='#101A33','#FFF8EC'
B1,B2,B3='#1F4E8C','#3F86D1','#9ED2FF'; ICE='#E3F4FF'; RD,RD2='#E2463F','#A92B25'; YL='#FFC93C'
b=[]; X=lambda x:CX+x
CY=1950; R=1650
def flake(x,y,r,c,ink=INK):
    s=''.join(f'M{x} {y}L{x+r*math.cos(a):.0f} {y+r*math.sin(a):.0f}' for a in [k*math.pi/3+math.pi/6 for k in range(6)])
    t=''.join(f'M{x+r*.6*math.cos(a)-r*.22*math.cos(a+1):.0f} {y+r*.6*math.sin(a)-r*.22*math.sin(a+1):.0f}L{x+r*.6*math.cos(a):.0f} {y+r*.6*math.sin(a):.0f}L{x+r*.6*math.cos(a)-r*.22*math.cos(a-1):.0f} {y+r*.6*math.sin(a)-r*.22*math.sin(a-1):.0f}' for a in [k*math.pi/3+math.pi/6 for k in range(6)])
    return P(s+t,'none',ink,r*.3)+P(s+t,'none',c,r*.13)
# outer badge rings
b.append(dot(CX,CY,R+60,INK)+dot(CX,CY,R,CREAM)+dot(CX,CY,R-40,INK)+dot(CX,CY,R-80,B1))
b.append(dot(CX,CY,R-430,INK)+dot(CX,CY,R-470,B3))
# inner scene clipped
inner=R-470
sc=[]
sc.append(f'<rect x="0" y="0" width="{W}" height="{H}" fill="{B3}"/>')
# aurora bands
sc.append(P(f'M{X(-1300)} {CY-500}C{X(-600)} {CY-900} {X(300)} {CY-300} {X(1300)} {CY-750}','none','#7FE3C8',120,'opacity="0.9"'))
sc.append(P(f'M{X(-1300)} {CY-300}C{X(-500)} {CY-650} {X(300)} {CY-100} {X(1300)} {CY-500}','none','#B9F0FF',70))
# mountains
sc.append(P(f'M{X(-1300)} {CY+500}L{X(-650)} {CY-280}L{X(-350)} {CY+60}L{X(80)} {CY-520}L{X(650)} {CY+200}L{X(900)} {CY-80}L{X(1300)} {CY+500}Z',B2,INK,40))
sc.append(P(f'M{X(-650)} {CY-280}L{X(-500)} {CY-100}L{X(-600)} {CY-60}L{X(-720)} {CY-190}Z',ICE)+P(f'M{X(80)} {CY-520}L{X(290)} {CY-260}L{X(160)} {CY-300}L{X(60)} {CY-200}L{X(-90)} {CY-310}Z',ICE)+P(f'M{X(900)} {CY-80}L{X(1000)} {CY+40}L{X(880)} {CY+20}Z',ICE))
sc.append(P(f'M{X(-1300)} {CY+420}C{X(-700)} {CY+300} {X(-200)} {CY+460} {X(300)} {CY+380}C{X(700)} {CY+320} {X(1000)} {CY+420} {X(1300)} {CY+380}V{CY+1300}H{X(-1300)}Z',ICE,INK,40))
# pine trees
def tree(x,y,s):
    return P(f'M{x} {y-420*s}L{x+170*s} {y-180*s}H{x+90*s}L{x+230*s} {y+40*s}H{x-230*s}L{x-90*s} {y-180*s}H{x-170*s}Z','#1F6B5A',INK,26)+P(f'M{x} {y-420*s}L{x+80*s} {y-300*s}L{x} {y-320*s}L{x-80*s} {y-300*s}Z',ICE)+P(f'M{x-25*s} {y+40*s}V{y+110*s}H{x+25*s}V{y+40*s}','#6B4226',INK,16)
sc.append(tree(X(-720),CY+420,1.0)+tree(X(-470),CY+440,.75)+tree(X(780),CY+400,.95)+tree(X(560),CY+430,.7))
# wind gusts
for y,x0,x1 in ((CY-120,-1100,-200),(CY+40,-1000,100),(CY+200,-950,-300)):
    w=f'M{X(x0)} {y}H{X(x1)}c120 0 160 -170 40 -190c-80 -10 -110 70 -60 100'
    sc.append(P(w,'none',INK,56)+P(w,'none','#FFFFFF',26))
for x,y,r in ((-300,-650,60),(500,-560,48),(-900,-200,45),(950,-350,40),(250,-150,35)): sc.append(flake(X(x),CY+y,r,'#FFFFFF'))
b.append(f'<clipPath id="in"><circle cx="{CX}" cy="{CY}" r="{inner}"/></clipPath><g clip-path="url(#in)">{"".join(sc)}</g>'+P(f'M{CX-inner} {CY}A{inner} {inner} 0 1 0 {CX+inner} {CY}A{inner} {inner} 0 1 0 {CX-inner} {CY}','none',INK,40))
# arc text on ring
f=font('chango'); g2=font('bowlby-one')
pt,asp=glyph_polys(g2,'ARCTIC BLAST',40)
b.append(layered_text(d(on_arc(pt,CX,CY,R-385,290,-62,62)),CREAM,CREAM,INK,10,40,0,0,2))
for a in (-78,78):
    x=CX+(R-240)*math.sin(math.radians(a)); y=CY-(R-240)*math.cos(math.radians(a))
    b.append(star4(x,y,95,YL,INK,20,.18))
# ribbon banner
rb_y=CY+700
band=f'M{X(-1760)} {rb_y-260}H{X(1760)}L{X(1600)} {rb_y+20}L{X(1760)} {rb_y+300}H{X(-1760)}L{X(-1600)} {rb_y+20}Z'
b.append(P(f'M{X(-1760)} {rb_y-180}L{X(-1880)} {rb_y+40}L{X(-1760)} {rb_y+260}','none','none'))
b.append(P(band,RD,INK,46)+P(f'M{X(-1660)} {rb_y-200}H{X(1660)}M{X(-1660)} {rb_y+240}H{X(1660)}','none',RD2,24))
t=envelope(glyph_polys(f,'SURVIVOR',14)[0],X(-1450),X(1450),lambda u:rb_y-190,lambda u:rb_y+220)
b.append(layered_text(d(t),CREAM,CREAM,INK,8,64,8,18,6,'#5E1612'))
# year plate
yy=CY+1270
b.append(P(f'M{X(-560)} {yy-170}H{X(560)}Q{X(640)} {yy-170} {X(640)} {yy-90}V{yy+120}Q{X(640)} {yy+200} {X(560)} {yy+200}H{X(-560)}Q{X(-640)} {yy+200} {X(-640)} {yy+120}V{yy-90}Q{X(-640)} {yy-170} {X(-560)} {yy-170}Z',YL,INK,40))
t2=envelope(glyph_polys(g2,'WINTER 2026',24)[0],X(-500),X(500),lambda u:yy-110,lambda u:yy+140)
b.append(P(d(t2),INK))
# side icicles from ring bottom
save('arctic-blast-survivor',''.join(b))
