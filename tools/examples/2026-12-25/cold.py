import os
os.environ['POD_W']='3531'; os.environ['POD_H']='2352'
from lib import *
INK,CREAM='#14223F','#F4FBFF'
IC1,IC2,IC3='#2F6FB3','#5FA8E8','#BFE3FF'; RD,RD2='#E0403A','#A8271F'; YL='#FFD23F'
b=[]
def flake(x,y,r,c):
    s=''.join(f'M{x} {y}L{x+r*math.cos(a):.0f} {y+r*math.sin(a):.0f}' for a in [k*math.pi/3+math.pi/6 for k in range(6)])
    t=''.join(f'M{x+r*.6*math.cos(a)-r*.22*math.cos(a+1):.0f} {y+r*.6*math.sin(a)-r*.22*math.sin(a+1):.0f}L{x+r*.6*math.cos(a):.0f} {y+r*.6*math.sin(a):.0f}L{x+r*.6*math.cos(a)-r*.22*math.cos(a-1):.0f} {y+r*.6*math.sin(a)-r*.22*math.sin(a-1):.0f}' for a in [k*math.pi/3+math.pi/6 for k in range(6)])
    return P(s+t,'none',INK,r*.3)+P(s+t,'none',c,r*.13)
# thermometer character, left
tx,ty=760,1180
tube=f'M{tx-170} {ty+420}V{ty-640}A170 170 0 0 1 {tx+170} {ty-640}V{ty+420}'
b.append(P(f'{tube}A300 300 0 1 1 {tx-170} {ty+420}Z',CREAM,INK,50))
b.append(P(f'M{tx-70} {ty+450}V{ty+250}A70 70 0 0 1 {tx+70} {ty+250}V{ty+450}A190 190 0 1 1 {tx-70} {ty+450}Z',IC2))
b.append(dot(tx-60,ty+560,60,'#FFFFFF'))
for i in range(7): b.append(P(f'M{tx+60} {ty-560+i*120}H{tx+(140 if i%2 else 110)}','none',INK,26))
# face on bulb area above: put face in tube
b.append(dot(tx-55,ty-150,34,INK)+dot(tx+55,ty-150,34,INK)+dot(tx-45,ty-162,10,'#FFFFFF')+dot(tx+65,ty-162,10,'#FFFFFF'))
b.append(P(f'M{tx-95} {ty-215}L{tx-30} {ty-195}M{tx+95} {ty-215}L{tx+30} {ty-195}','none',INK,22))
# chattering teeth mouth
b.append(P(f'M{tx-80} {ty-70}H{tx+80}V{ty+10}H{tx-80}Z','#FFFFFF',INK,22)+P(f'M{tx-80} {ty-30}H{tx+80}M{tx-40} {ty-70}V{ty+10}M{tx} {ty-70}V{ty+10}M{tx+40} {ty-70}V{ty+10}','none',INK,14))
b.append(f'<ellipse cx="{tx-110}" cy="{ty-90}" rx="40" ry="26" fill="#9FD0FF"/><ellipse cx="{tx+110}" cy="{ty-90}" rx="40" ry="26" fill="#9FD0FF"/>')
# scarf
b.append(P(f'M{tx-200} {ty+90}Q{tx} {ty+170} {tx+200} {ty+90}L{tx+200} {ty+210}Q{tx} {ty+290} {tx-200} {ty+210}Z',RD,INK,34))
b.append(P(f'M{tx+80} {ty+190}L{tx+150} {ty+520}L{tx+300} {ty+480}L{tx+210} {ty+170}Z',RD,INK,34)+P(f'M{tx+150} {ty+500}l-20 70M{tx+210} {ty+485}l0 70M{tx+270} {ty+470}l20 70','none',INK,24))
b.append(P(f'M{tx-180} {ty+150}Q{tx} {ty+220} {tx+180} {ty+150}','none',YL,24,'stroke-dasharray="30 30"'))
# beanie
b.append(P(f'M{tx-215} {ty-560}C{tx-215} {ty-900} {tx+215} {ty-900} {tx+215} {ty-560}Z',IC1,INK,40))
b.append(P(f'M{tx-245} {ty-600}H{tx+245}V{ty-480}H{tx-245}Z',CREAM,INK,36))
for k in range(-200,240,80): b.append(P(f'M{tx+k} {ty-590}V{ty-490}','none',IC3,18))
b.append(dot(tx,ty-880,85,CREAM,INK,34))
# shiver lines + icicle drips
b.append(P(f'M{tx-330} {ty-300}q-40 40 0 80q40 40 0 80M{tx+330} {ty-300}q40 40 0 80q-40 40 0 80M{tx-390} {ty-260}q-40 40 0 80M{tx+390} {ty-260}q40 40 0 80','none',INK,22))
for x,y,r in ((210,300,90),(1300,260,70),(240,2050,70),(1350,2080,90),(1450,1200,50),(110,1150,50)): b.append(flake(x,y,r,IC3))
# text right
f=font('chango'); g2=font('bowlby-one')
L,R=1650,3400
t1=envelope(glyph_polys(f,'TOO COLD',10)[0],L,R,lambda u:330,lambda u:1000)
t2=envelope(glyph_polys(g2,'TO ADULT',24)[0],L+60,R-60,lambda u:1350,lambda u:1880)
b.append(layered_text(d(t1),IC2,CREAM,INK,40,96,16,36,12,IC1))
# icicles under TOO COLD
ic=''
random.seed(3)
for i in range(16):
    x=L+60+i*(R-L-120)/15; l=random.choice((120,180,240,150))
    ic+=f'M{x-38:.0f} 1060L{x:.0f} {1060+l}L{x+38:.0f} 1060Z'
b.append(P(f'M{L+20} 1030Q{(L+R)/2} 1090 {R-20} 1030L{R-20} 1080Q{(L+R)/2} 1140 {L+20} 1080Z',CREAM,INK,30)+P(ic,IC3,INK,24))
b.append(layered_text(d(t2),RD,CREAM,INK,38,92,16,36,12,RD2))
b.append(star4(L-20,1990,70,YL,INK,18,.16)+star4(R+40,1980,60,YL,INK,18,.16)+flake((L+R)/2,2120,70,IC3))
save('too-cold-to-adult-hoodie',''.join(b))
