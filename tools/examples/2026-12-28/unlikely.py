from common import *
INK,CREAM='#1F1A2E','#FFF7EA'
PU,PU2='#7B5CD6','#4E3699'; TL,TL2='#2FA39A','#1E7069'; OR,OR2='#F58A3A','#C2601E'; YL='#FFC93C'; PK='#FFB3B8'; BR,BR2,BR3='#8C6A4F','#5E4532','#C9A27E'
b=[]; X=lambda x:CX+x
f=font('chango'); g2=font('bowlby-one')
# top line
t0=envelope(glyph_polys(g2,'I MAY BE WRONG',24)[0],X(-1550),X(1550),lambda u:260,lambda u:700)
b.append(layered_text(d(t0),TL,CREAM,INK,36,86,0,30,10,TL2))
# smug owl in the middle
ox,oy=CX,1750
# branch
br=f'M{X(-1300)} {oy+620}Q{CX} {oy+520} {X(1300)} {oy+600}'
b.append(P(br,'none',INK,150)+P(br,'none',BR2,96))
for x,s in ((-1000,-1),(950,1)):
    lf=f'M{X(x)} {oy+580}q{s*120} -160 {s*300} -110q{-s*60} 170 {-s*300} 110z'
    b.append(P(lf,'#5DB35D',INK,22))
# body
body=f'M{ox-520} {oy+560}Q{ox-640} {oy-80} {ox-430} {oy-430}Q{ox} {oy-620} {ox+430} {oy-430}Q{ox+640} {oy-80} {ox+520} {oy+560}Z'
b.append(P(body,PU,INK,44))
b.append(P(f'M{ox-330} {oy+560}Q{ox-420} {oy+60} {ox} {oy-40}Q{ox+420} {oy+60} {ox+330} {oy+560}Z',CREAM))
for r in range(4):
    for c in range(-2+r%2,3,2):
        x=ox+c*90; y=oy+110+r*110
        b.append(P(f'M{x-40} {y}q40 50 80 0','none','#D9C8E8',20))
# wings
for s in (-1,1):
    w=f'M{ox+s*470} {oy-120}Q{ox+s*690} {oy+200} {ox+s*500} {oy+520}Q{ox+s*400} {oy+250} {ox+s*430} {oy-60}Z'
    b.append(P(w,PU2,INK,34))
# ear tufts
for s in (-1,1):
    b.append(P(f'M{ox+s*300} {oy-440}L{ox+s*470} {oy-720}L{ox+s*480} {oy-380}Z',PU,INK,36))
# eye discs + glasses
for s in (-1,1):
    b.append(dot(ox+s*210,oy-250,215,CREAM,INK,34))
# smug half-closed eyes
for s in (-1,1):
    ex,ey=ox+s*210,oy-240
    b.append(P(f'M{ex-95} {ey}A95 95 0 0 0 {ex+95} {ey}Z',INK)+dot(ex+s*-10+20,ey+40,20,'#FFFFFF'))
    b.append(P(f'M{ex-115} {ey-10}H{ex+115}','none',INK,40))
    b.append(P(f'M{ex-110} {ey-40}Q{ex} {ey-70} {ex+110} {ey-40}','none',PU2,24))
# one raised brow
b.append(P(f'M{ox+80} {oy-520}Q{ox+220} {oy-600} {ox+360} {oy-520}','none',INK,36))
b.append(P(f'M{ox-360} {oy-470}Q{ox-220} {oy-480} {ox-80} {oy-460}','none',INK,36))
# glasses frame
for s in (-1,1):
    b.append(f'<circle cx="{ox+s*210}" cy="{oy-250}" r="190" fill="none" stroke="{OR}" stroke-width="44"/>'+f'<circle cx="{ox+s*210}" cy="{oy-250}" r="190" fill="none" stroke="{INK}" stroke-width="12" stroke-opacity="0.9"/>')
b.append(P(f'M{ox-40} {oy-270}Q{ox} {oy-310} {ox+40} {oy-270}','none',OR,40))
b.append(P(f'M{ox+120} {oy-380}l70 -40M{ox-300} {oy-380}l70 -40','none','#FFFFFF',26,'opacity="0.8"'))
# beak
b.append(P(f'M{ox-80} {oy-60}Q{ox} {oy-110} {ox+80} {oy-60}L{ox} {oy+70}Z',YL,INK,28))
# feet on branch
for s in (-1,1):
    for k in (-1,0,1):
        b.append(P(f'M{ox+s*230+k*45} {oy+540}v70','none',INK,46)+P(f'M{ox+s*230+k*45} {oy+540}v70','none',OR,24))
# sparkles
for x,y,r in ((-1550,1150,90),(1550,1100,100),(-1600,2050,70),(1620,2050,76),(-950,950,60),(980,950,64)):
    b.append(star4(X(x),y,r,YL,INK,20,.16))
# bottom lines
t1=envelope(glyph_polys(g2,"BUT IT'S HIGHLY",22)[0],X(-1600),X(1600),lambda u:2600,lambda u:3060)
t2=envelope(glyph_polys(f,'UNLIKELY',10)[0],X(-1700),X(1700),lambda u:3130+90*(2*u-1)**2,lambda u:4080-110*(1-(2*u-1)**2))
b.append(layered_text(d(t1),OR,CREAM,INK,36,86,0,30,10,OR2))
b.append(layered_text(d(t2),PU,CREAM,INK,46,110,0,42,12,PU2))
save('i-may-be-wrong-highly-unlikely',''.join(b))
