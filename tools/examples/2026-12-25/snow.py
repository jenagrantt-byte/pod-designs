from lib import *
INK,CREAM='#1B2340','#FFFFFF'
SN,SN2='#F2F7FF','#C9DAF2'; RD,RD2='#E23B3B','#A82424'; GR,GR2='#2E9E6A','#1D6E49'; BL,BL2='#3E7FD6','#28589C'; YL,OR='#FFD23F','#FF8A2A'
b=[]; X=lambda x:CX+x
def flake(x,y,r,c):
    s=''.join(f'M{x} {y}L{x+r*math.cos(a):.0f} {y+r*math.sin(a):.0f}' for a in [k*math.pi/3+math.pi/6 for k in range(6)])
    t=''.join(f'M{x+r*.6*math.cos(a)-r*.22*math.cos(a+1):.0f} {y+r*.6*math.sin(a)-r*.22*math.sin(a+1):.0f}L{x+r*.6*math.cos(a):.0f} {y+r*.6*math.sin(a):.0f}L{x+r*.6*math.cos(a)-r*.22*math.cos(a-1):.0f} {y+r*.6*math.sin(a)-r*.22*math.sin(a-1):.0f}' for a in [k*math.pi/3+math.pi/6 for k in range(6)])
    return P(s+t,'none',INK,r*.3)+P(s+t,'none',c,r*.13)
def snowman(cx,base,s,hat,hc,hc2,sc,sc2,mood):
    g=[]
    r1,r2=330*s,250*s
    y1=base-r1; y2=y1-r1*.8-r2*.75
    g.append(dot(cx,y1,r1,SN,INK,40)+P(f'M{cx-r1*.7} {y1+r1*.35}Q{cx} {y1+r1*.75} {cx+r1*.7} {y1+r1*.35}','none',SN2,30*s))
    for k in (-.3,.05,.4): g.append(dot(cx,y1+k*r1,26*s,INK))
    # arms
    g.append(P(f'M{cx-r1*.85} {y1-r1*.55}L{cx-r1*1.5} {y1-r1*1.05}M{cx-r1*1.3} {y1-r1*.9}L{cx-r1*1.42} {y1-r1*1.25}','none','#7A4A26',34*s)+P(f'M{cx+r1*.85} {y1-r1*.55}L{cx+r1*1.5} {y1-r1*1.05}M{cx+r1*1.3} {y1-r1*.9}L{cx+r1*1.28} {y1-r1*1.3}','none','#7A4A26',34*s))
    g.append(dot(cx,y2,r2,SN,INK,40))
    # scarf
    g.append(P(f'M{cx-r2*.95} {y2+r2*.55}Q{cx} {y2+r2*1.0} {cx+r2*.95} {y2+r2*.55}L{cx+r2*.9} {y2+r2*.85}Q{cx} {y2+r2*1.3} {cx-r2*.9} {y2+r2*.85}Z',sc,INK,28))
    g.append(P(f'M{cx+r2*.35} {y2+r2*1.0}L{cx+r2*.55} {y2+r2*1.95}L{cx+r2*.95} {y2+r2*1.8}L{cx+r2*.7} {y2+r2*.9}Z',sc,INK,28)+P(f'M{cx+r2*.42} {y2+r2*1.4}L{cx+r2*.82} {y2+r2*1.3}','none',sc2,22))
    # face
    e=r2*.34
    if mood=='cool':
        g.append(P(f'M{cx-e-95*s} {y2-r2*.18}H{cx+e+95*s}V{y2-r2*.05}Q{cx+e+80*s} {y2+r2*.22} {cx+e-10*s} {y2+r2*.12}L{cx+20*s} {y2-r2*.02}H{cx-20*s}L{cx-e+10*s} {y2+r2*.12}Q{cx-e-80*s} {y2+r2*.22} {cx-e-95*s} {y2-r2*.05}Z',INK)+P(f'M{cx-e-40*s} {y2-r2*.1}l40 0','none','#8FB8FF',14*s))
    else:
        g.append(dot(cx-e,y2-r2*.15,24*s,INK)+dot(cx+e,y2-r2*.15,24*s,INK))
    if mood=='wink':
        g=g[:-1]+[dot(cx-e,y2-r2*.15,24*s,INK)+P(f'M{cx+e-30*s} {y2-r2*.15}h60','none',INK,18*s)]
    g.append(P(f'M{cx-10*s} {y2+r2*.08}L{cx+170*s} {y2+r2*.2}L{cx-10*s} {y2+r2*.3}Z',OR,INK,16*s))
    g.append(P(f'M{cx-r2*.4} {y2+r2*.42}Q{cx} {y2+r2*.65} {cx+r2*.4} {y2+r2*.42}','none',INK,20*s))
    g.append(f'<ellipse cx="{cx-r2*.58}" cy="{y2+r2*.18}" rx="{42*s}" ry="{26*s}" fill="#FFB3C1"/><ellipse cx="{cx+r2*.62}" cy="{y2+r2*.18}" rx="{42*s}" ry="{26*s}" fill="#FFB3C1"/>')
    ht=y2-r2*.72
    if hat=='beanie':
        g.append(P(f'M{cx-r2*.82} {ht}C{cx-r2*.82} {ht-r2*1.05} {cx+r2*.82} {ht-r2*1.05} {cx+r2*.82} {ht}Z',hc,INK,30)+P(f'M{cx-r2*.95} {ht-25*s}H{cx+r2*.95}V{ht+60*s}H{cx-r2*.95}Z',hc2,INK,28)+dot(cx,ht-r2*.9,60*s,CREAM,INK,26))
    elif hat=='top':
        g.append(P(f'M{cx-r2*.6} {ht+10*s}V{ht-r2*.95}H{cx+r2*.6}V{ht+10*s}Z',hc,INK,30)+P(f'M{cx-r2*.6} {ht-r2*.25}H{cx+r2*.6}V{ht-r2*.05}H{cx-r2*.6}Z',hc2)+P(f'M{cx-r2*.95} {ht+10*s}H{cx+r2*.95}','none',INK,64*s)+P(f'M{cx-r2*.93} {ht+10*s}H{cx+r2*.93}','none',hc,30*s)+P(f'M{cx+r2*.25} {ht-r2*.18}l40 -60l30 50z',GR,INK,10))
    else:  # earmuffs
        g.append(P(f'M{cx-r2*.92} {y2-r2*.3}Q{cx} {y2-r2*1.55} {cx+r2*.92} {y2-r2*.3}','none',INK,60*s)+P(f'M{cx-r2*.92} {y2-r2*.3}Q{cx} {y2-r2*1.55} {cx+r2*.92} {y2-r2*.3}','none',hc2,28*s)+dot(cx-r2*.95,y2-r2*.25,80*s,hc,INK,26)+dot(cx+r2*.95,y2-r2*.25,80*s,hc,INK,26))
    return ''.join(g)
# ground snow drift
b.append(P(f'M{X(-1750)} 3060C{X(-1300)} 2920 {X(-700)} 2960 {X(0)} 2990C{X(700)} 2960 {X(1300)} 2920 {X(1750)} 3060Q{X(1700)} 3170 {X(1500)} 3170H{X(-1500)}Q{X(-1700)} 3170 {X(-1750)} 3060Z',SN,INK,40))
b.append(snowman(X(-1120),3020,1.0,'beanie',RD,CREAM,GR,GR2,'wink'))
b.append(snowman(X(1120),3020,1.0,'muff',BL,CREAM,RD,RD2,'happy'))
b.append(snowman(X(0),3060,1.18,'top','#2B2B3A','#E23B3B',BL,BL2,'cool'))
for x,y,r in ((-1700,1500,80),(1700,1450,80),(-1550,2200,60),(1580,2250,60),(-600,1420,50),(620,1400,50),(-1300,3380,50),(1300,3380,50)): b.append(flake(X(x),y,r,'#BFE3FF'))
f=font('chango'); g2=font('bowlby-one')
t1=envelope(glyph_polys(f,"CHILLIN'",12)[0],330,W-330,lambda u:380+170*(2*u-1)**2,lambda u:1140+120*(2*u-1)**2)
t2=envelope(glyph_polys(g2,'WITH MY',30)[0],1100,W-1100,lambda u:3240,lambda u:3520)
t3=envelope(glyph_polys(f,'SNOWMIES',10)[0],260,W-260,lambda u:3660-80*(1-(2*u-1)**2),lambda u:4250)
b.append(layered_text(d(t1),'#7FC4FF',CREAM,INK,54,124,20,46,12,BL2))
b.append(layered_text(d(t2),YL,CREAM,INK,40,96,14,34,10,OR))
b.append(layered_text(d(t3),RD,CREAM,INK,54,124,20,46,12,RD2))
save('chillin-with-my-snowmies',''.join(b))
