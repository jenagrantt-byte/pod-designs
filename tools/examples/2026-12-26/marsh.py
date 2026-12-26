from common import *
INK,CREAM='#2A1712','#FFFFFF'
BR1,BR2,BR3='#5C3220','#8E5232','#C98A55'; PKk,PK2='#FF8FB1','#D9507E'; BL,BL2='#7EC8F2','#3F8FC4'; YL='#FFC93C'; CH='#FFB3C1'
b=[]; X=lambda x:CX+x
f=font('chango'); g2=font('bowlby-one')
t1=envelope(glyph_polys(f,'MARSHMALLOW',8)[0],230,W-230,lambda u:140+300*(2*u-1)**2,lambda u:800+230*(2*u-1)**2)
b.append(layered_text(d(t1),PKk,CREAM,INK,52,120,18,44,12,PK2))
mx,my=CX-120,2350
# handle
h=f'M{mx+760} {my-250}C{mx+1220} {my-280} {mx+1240} {my+520} {mx+720} {my+520}'
b.append(P(h,'none',INK,250)+P(h,'none',BL,140))
body=f'M{mx-820} {my-500}H{mx+820}L{mx+730} {my+700}Q{mx+710} {my+880} {mx+520} {my+880}H{mx-520}Q{mx-710} {my+880} {mx-730} {my+700}Z'
b.append(P(body,BL,INK,60))
inner=f'<clipPath id="mb"><path d="{body}"/></clipPath><g clip-path="url(#mb)">'
inner+=P(f'M{mx+480} {my-520}L{mx+400} {my+900}','none','#B5E2FA',120)
for i in range(7):
    inner+=dot(mx-600+i*200,my+380,46,'#FFFFFF','none')
inner+=P(f'M{mx-900} {my+700}H{mx+900}','none',BL2,110)+'</g>'
b.append(inner+P(body,'none',INK,60))
# hearts on mug
def heart(x,y,s,c):
    return P(f'M{x} {y+60*s}C{x-130*s} {y-40*s} {x-80*s} {y-150*s} {x} {y-80*s}C{x+80*s} {y-150*s} {x+130*s} {y-40*s} {x} {y+60*s}Z',c,INK,16)
b.append(heart(mx-380,my+120,1.4,PKk)+heart(mx,my+40,1.6,'#FFFFFF')+heart(mx+380,my+120,1.4,PKk))
# rim + cocoa
b.append(f'<ellipse cx="{mx}" cy="{my-500}" rx="820" ry="150" fill="{CREAM}" stroke="{INK}" stroke-width="60"/><ellipse cx="{mx}" cy="{my-490}" rx="730" ry="105" fill="{BR1}"/>')
# marshmallow characters
def mm(x,y,w,h,rot,face):
    o=f'<g transform="translate({x} {y}) rotate({rot})">'
    o+=f'<rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" rx="{w*.22}" fill="#FFFDF8" stroke="{INK}" stroke-width="44"/>'
    o+=f'<ellipse cx="0" cy="{-h/2+h*.12}" rx="{w*.42}" ry="{h*.1}" fill="#FFFFFF" stroke="#EFE4D6" stroke-width="18"/>'
    o+=P(f'M{-w/2+40} {h*.3}H{w/2-40}','none','#F1E5D8',30)
    if face=='happy':
        o+=dot(-w*.18,0,30,INK)+dot(w*.18,0,30,INK)+dot(-w*.18+10,-10,10,'#FFFFFF')+dot(w*.18+10,-10,10,'#FFFFFF')
        o+=P(f'M{-w*.1} {h*.12}Q0 {h*.25} {w*.1} {h*.12}','none',INK,18)
    elif face=='wink':
        o+=P(f'M{-w*.26} 0Q{-w*.18} -40 {-w*.1} 0','none',INK,20)+dot(w*.18,0,30,INK)+dot(w*.18+10,-10,10,'#FFFFFF')
        o+=P(f'M{-w*.12} {h*.1}Q0 {h*.3} {w*.12} {h*.1}Z',PK2,INK,14)
    else:
        o+=P(f'M{-w*.26} 0Q{-w*.18} 40 {-w*.1} 0M{w*.1} 0Q{w*.18} 40 {w*.26} 0','none',INK,20)
        o+=f'<ellipse cx="0" cy="{h*.16}" rx="{w*.06}" ry="{h*.06}" fill="{INK}"/>'
    o+=f'<ellipse cx="{-w*.3}" cy="{h*.12}" rx="{w*.08}" ry="{h*.05}" fill="{CH}"/><ellipse cx="{w*.3}" cy="{h*.12}" rx="{w*.08}" ry="{h*.05}" fill="{CH}"/>'
    return o+'</g>'
b.append(mm(mx-430,my-720,420,380,-14,'sleep')+mm(mx+430,my-740,420,380,12,'wink'))
b.append(mm(mx,my-860,470,430,0,'happy'))
# waving arm on center one

# steam + sparkles
for sx in (-260,260):
    s=f'M{mx+sx} {my-1130}c-60 -60 60 -100 0 -170'
    b.append(P(s,'none',INK,60)+P(s,'none','#FFFFFF',26))
for x,y,r in ((-1600,1500,100),(1550,1350,90),(-1650,2600,80),(1700,2500,70),(1300,3200,60),(-1300,3250,60)):
    b.append(star4(X(x),y,r,YL,INK,22,.16))
t2=envelope(glyph_polys(g2,'ENTHUSIAST',26)[0],300,W-300,lambda u:3500-120*(1-(2*u-1)**2),lambda u:4250-40*(1-(2*u-1)**2))
b.append(layered_text(d(t2),BR3,CREAM,INK,50,116,16,40,12,BR1))
save('marshmallow-enthusiast',''.join(b))
