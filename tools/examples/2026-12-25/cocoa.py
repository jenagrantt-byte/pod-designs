import os
os.environ['POD_W']='2475'; os.environ['POD_H']='1155'
from lib import *
INK,CREAM='#2A1712','#FFF4E2'
BR1,BR2,BR3='#6B3A22','#9A5A33','#C98A55'; RD,RD2='#D7263D','#A31A2E'; MINT='#7FD1C7'; SKY='#9CC9F0'
b=[]
# --- left half: mug of cocoa (center ~620)
mx,my=640,700
def mug(mx,my):
    g=[]
    # handle
    g.append(P(f'M{mx+250} {my-120}C{mx+430} {my-130} {mx+440} {my+170} {mx+250} {my+170}','none',INK,110)+P(f'M{mx+250} {my-120}C{mx+430} {my-130} {mx+440} {my+170} {mx+250} {my+170}','none',RD,60))
    body=f'M{mx-300} {my-210}H{mx+300}L{mx+270} {my+300}Q{mx+265} {my+360} {mx+200} {my+360}H{mx-200}Q{mx-265} {my+360} {mx-270} {my+300}Z'
    g.append(P(body,RD,INK,30))
    # band pattern: white stripes zigzag + hearts
    g.append(f'<clipPath id="mb"><path d="{body}"/></clipPath><g clip-path="url(#mb)">'+P('M'+' L'.join(f'{mx-320+i*40} {my+80+(30 if i%2 else -30)}' for i in range(17)),'none',CREAM,26)+P(f'M{mx-320} {my+250}H{mx+320}','none',RD2,60)+'</g>'+P(body,'none',INK,30))
    for k in (-180,0,180): g.append(star4(mx+k,my-40,48,CREAM,INK,10,.18))
    # rim + cocoa
    g.append(f'<ellipse cx="{mx}" cy="{my-210}" rx="300" ry="62" fill="{CREAM}" stroke="{INK}" stroke-width="30"/>')
    g.append(f'<ellipse cx="{mx}" cy="{my-205}" rx="255" ry="42" fill="{BR1}"/>')
    # whipped cream + marshmallows
    g.append(P(f'M{mx-230} {my-215}C{mx-260} {my-300} {mx-180} {my-340} {mx-120} {my-320}C{mx-110} {my-420} {mx+20} {my-440} {mx+60} {my-360}C{mx+140} {my-400} {mx+240} {my-330} {mx+215} {my-235}C{mx+120} {my-180} {mx-120} {my-180} {mx-230} {my-215}Z','#FFFFFF',INK,24))
    for x,y,r in ((-150,-270,0),(80,-250,25),(170,-300,-20),(-40,-330,12)):
        g.append(f'<rect x="-48" y="-36" width="96" height="72" rx="20" transform="translate({mx+x} {my+y}) rotate({r})" fill="#FFE1EC" stroke="{INK}" stroke-width="16"/>')
    g.append(P(f'M{mx-30} {my-430}q20 -30 50 -10','none',INK,16))
    # candy cane
    cc=f'M{mx+150} {my-200}L{mx+190} {my-470}Q{mx+205} {my-560} {mx+280} {my-545}Q{mx+340} {my-520} {mx+320} {my-460}'
    g.append(P(cc,'none',INK,74)+P(cc,'none',CREAM,44)+P(cc,'none',RD,44,'stroke-dasharray="40 40"'))
    # steam
    for sx in (-120,0,110):
        s=f'M{mx+sx} {my-470}c-45 -50 45 -80 0 -130'
        g.append(P(s,'none',INK,44)+P(s,'none','#FFFFFF',22))
    return ''.join(g)
b.append(mug(mx,my))
# snowflakes
def flake(x,y,r,c):
    s=''.join(f'M{x} {y}L{x+r*math.cos(a):.0f} {y+r*math.sin(a):.0f}' for a in [k*math.pi/3 for k in range(6)])
    t=''.join(f'M{x+r*.6*math.cos(a)-r*.2*math.cos(a+1):.0f} {y+r*.6*math.sin(a)-r*.2*math.sin(a+1):.0f}L{x+r*.6*math.cos(a):.0f} {y+r*.6*math.sin(a):.0f}L{x+r*.6*math.cos(a)-r*.2*math.cos(a-1):.0f} {y+r*.6*math.sin(a)-r*.2*math.sin(a-1):.0f}' for a in [k*math.pi/3 for k in range(6)])
    return P(s+t,'none',INK,r*.32)+P(s+t,'none',c,r*.14)
for x,y,r in ((180,230,70),(1080,250,60),(210,950,55),(1090,930,70),(1180,560,45),(110,600,40)): b.append(flake(x,y,r,SKY))
# --- right half: text
f=font('chango'); g2=font('bowlby-one')
p=envelope(glyph_polys(f,'HOT COCOA',8)[0],1320,2360,lambda u:560-50*(1-(2*u-1)**2),lambda u:820-20*(1-(2*u-1)**2))
q=envelope(glyph_polys(g2,'SEASON',30)[0],1480,2200,lambda u:1050,lambda u:870)
# swap y-orientation: envelope maps v=0 at bot; use top/bot accordingly
p=envelope(glyph_polys(f,'HOT COCOA',8)[0],1320,2360,lambda u:300-50*(1-(2*u-1)**2),lambda u:640-20*(1-(2*u-1)**2))
q=envelope(glyph_polys(g2,'SEASON',30)[0],1480,2200,lambda u:740,lambda u:930)
b.append(layered_text(d(p),BR3,CREAM,INK,26,60,10,22,10,BR1))
b.append(layered_text(d(q),RD,CREAM,INK,24,56,10,22,10,RD2))
b.append(star4(1370,840,46,MINT,INK,10,.16)+star4(2310,840,46,MINT,INK,10,.16)+flake(1360,1040,40,SKY)+flake(2320,1040,40,SKY)+flake(1840,1060,30,SKY))
save('hot-cocoa-season-mug',''.join(b))
