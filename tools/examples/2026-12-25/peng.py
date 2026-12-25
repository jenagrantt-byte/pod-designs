from lib import *
INK,CREAM='#16203A','#FFFFFF'
PB,PB2='#3A4F7E','#2C3D63'; OR,OR2='#FF9A2E','#E0711A'; RD,RD2='#E5484D','#B02E35'; TL,TL2='#2EC4B6','#1B8F85'; ICE,ICE2='#CFEFFF','#8FD3F5'; YL='#FFD23F'
b=[]; X=lambda x:CX+x
def flake(x,y,r,c):
    s=''.join(f'M{x} {y}L{x+r*math.cos(a):.0f} {y+r*math.sin(a):.0f}' for a in [k*math.pi/3+math.pi/6 for k in range(6)])
    t=''.join(f'M{x+r*.6*math.cos(a)-r*.22*math.cos(a+1):.0f} {y+r*.6*math.sin(a)-r*.22*math.sin(a+1):.0f}L{x+r*.6*math.cos(a):.0f} {y+r*.6*math.sin(a):.0f}L{x+r*.6*math.cos(a)-r*.22*math.cos(a-1):.0f} {y+r*.6*math.sin(a)-r*.22*math.sin(a-1):.0f}' for a in [k*math.pi/3+math.pi/6 for k in range(6)])
    return P(s+t,'none',INK,r*.3)+P(s+t,'none',c,r*.13)
# ice floe
b.append(P(f'M{X(-1300)} 2800L{X(-1150)} 2650H{X(1150)}L{X(1300)} 2800L{X(1200)} 2960H{X(-1200)}Z',ICE,INK,44)+P(f'M{X(-1150)} 2650L{X(-1300)} 2800H{X(1300)}L{X(1150)} 2650Z','#F2FBFF',INK,30)+P(f'M{X(-700)} 2840l120 60M{X(400)} 2830l150 70M{X(900)} 2860l80 40','none',ICE2,26))
# penguin, tilted for waddle
g=[]
cx,cy=0,0
# feet
g.append(P('M-330 1150C-420 1150 -470 1230 -380 1250H-170C-130 1230 -170 1150 -250 1140Z',OR,INK,36)+P('M150 1140C70 1150 30 1230 70 1250H300C390 1230 340 1150 250 1150Z',OR,INK,36))
# body
body='M0 -620C380 -620 560 -250 560 250C560 820 360 1170 0 1170C-360 1170 -560 820 -560 250C-560 -250 -380 -620 0 -620Z'
g.insert(0,P(body,'none','#DDEFFF',150)+P('M-520 120C-760 300 -830 560 -780 700C-660 640 -560 520 -500 420Z','none','#DDEFFF',110)+P('M520 120C760 260 850 470 820 620C700 590 590 500 510 420Z','none','#DDEFFF',110))
g.append(P(body,PB,INK,44))
g.append(P('M0 -330C260 -330 400 -40 400 360C400 830 250 1060 0 1060C-250 1060 -400 830 -400 360C-400 -40 -260 -330 0 -330Z',CREAM))
# flippers
g.append(P('M-520 120C-760 300 -830 560 -780 700C-660 640 -560 520 -500 420Z',PB2,INK,38)+P('M520 120C760 260 850 470 820 620C700 590 590 500 510 420Z',PB2,INK,38))
# face mask
g.append(dot(-150,-280,95,CREAM)+dot(150,-280,95,CREAM)+P('M-245 -300Q0 -420 245 -300Q160 -170 0 -170Q-160 -170 -245 -300Z',CREAM))
g.append(dot(-150,-290,48,INK)+dot(150,-290,48,INK)+dot(-135,-308,16,'#FFFFFF')+dot(165,-308,16,'#FFFFFF'))
g.append(P('M-95 -205Q0 -260 95 -205L0 -110Z',OR,INK,24)+P('M-80 -190Q0 -170 80 -190','none',OR2,14))
g.append(f'<ellipse cx="-265" cy="-170" rx="62" ry="38" fill="#FFB0C0"/><ellipse cx="265" cy="-170" rx="62" ry="38" fill="#FFB0C0"/>')
# earmuffs
g.append(P('M-470 -340Q0 -980 470 -340','none',INK,90)+P('M-470 -340Q0 -980 470 -340','none',RD,46))
g.append(dot(-480,-330,120,RD,INK,36)+dot(480,-330,120,RD,INK,36)+dot(-480,-330,60,'#FF8C90')+dot(480,-330,60,'#FF8C90'))
# scarf
g.append(P('M-470 -110Q0 40 470 -110L470 60Q0 210 -470 60Z',TL,INK,38)+P('M-470 -40Q0 110 470 -40','none',CREAM,26,'stroke-dasharray="50 50"'))
g.append(P('M200 70L280 560L470 520L380 30Z',TL,INK,38)+P('M265 470L455 430','none',CREAM,26)+P('M290 560l-20 90M370 545l0 90M450 525l20 90','none',INK,28))
# mug in flipper? sparkle
b.append(f'<g transform="translate({X(-40)} 1500) rotate(-7) scale(.98)">{"".join(g)}</g>')
# motion lines
b.append(P(f'M{X(-1050)} 2070h-260M{X(-1000)} 2270h-360M{X(-1060)} 2470h-230','none',INK,50)+P(f'M{X(-1050)} 2070h-260M{X(-1000)} 2270h-360M{X(-1060)} 2470h-230','none',ICE2,22))
for x,y,r in ((-1600,1300,90),(1600,1250,90),(-1300,850,60),(1350,880,60),(1550,2300,70),(-1650,2000,55),(1700,1800,50)): b.append(flake(X(x),y,r,ICE))
f=font('chango'); g2=font('bowlby-one')
t1=envelope(glyph_polys(f,'WADDLE',14)[0],330,W-330,lambda u:90+250*(2*u-1)**2,lambda u:760+180*(2*u-1)**2)
t2=envelope(glyph_polys(g2,'INTO',30)[0],1350,W-1350,lambda u:3060,lambda u:3310)
t3=envelope(glyph_polys(f,'WINTER',12)[0],300,W-300,lambda u:3600-90*(1-(2*u-1)**2),lambda u:4260)
b.append(layered_text(d(t1),'#7FC4FF',CREAM,INK,54,124,20,46,12,'#2F6FB3'))
b.append(layered_text(d(t2),YL,CREAM,INK,40,96,14,34,10,OR2))
b.append(layered_text(d(t3),TL,CREAM,INK,54,124,20,46,12,TL2))
save('waddle-into-winter-penguin',''.join(b))
