from lib import *
def flake(x,y,r,c,ink):
    s=''.join(f'M{x} {y}L{x+r*math.cos(a):.0f} {y+r*math.sin(a):.0f}' for a in [k*math.pi/3+math.pi/6 for k in range(6)])
    t=''.join(f'M{x+r*.6*math.cos(a)-r*.22*math.cos(a+1):.0f} {y+r*.6*math.sin(a)-r*.22*math.sin(a+1):.0f}L{x+r*.6*math.cos(a):.0f} {y+r*.6*math.sin(a):.0f}L{x+r*.6*math.cos(a)-r*.22*math.cos(a-1):.0f} {y+r*.6*math.sin(a)-r*.22*math.sin(a-1):.0f}' for a in [k*math.pi/3+math.pi/6 for k in range(6)])
    return P(s+t,'none',ink,r*.3)+P(s+t,'none',c,r*.13)
def rrect(x,y,w,h,r):
    return f'M{x+r} {y}H{x+w-r}Q{x+w} {y} {x+w} {y+r}V{y+h-r}Q{x+w} {y+h} {x+w-r} {y+h}H{x+r}Q{x} {y+h} {x} {y+h-r}V{y+r}Q{x} {y} {x+r} {y}Z'
