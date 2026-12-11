# Code-drawn Lumi (paper-lantern character) cards for 026 The Drive-In Movie, 1080x1920 SVG -> PNG via render_svg.js
# usage: python3 tools/draw/026_lumi_svg.py OUTDIR && node tools/draw/render_svg.js OUTDIR OUTDIR/card*.svg
import os, sys, random
W, H = 1080, 1920
OUT = sys.argv[1]
DEFS = '''<defs>
 <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0a1430"/><stop offset=".6" stop-color="#13234a"/><stop offset="1" stop-color="#1c2f58"/></linearGradient>
 <linearGradient id="field" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#16241f"/><stop offset="1" stop-color="#0a120f"/></linearGradient>
 <linearGradient id="truck" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4f7fb5"/><stop offset="1" stop-color="#2c4f7d"/></linearGradient>
 <linearGradient id="truckdark" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2f5384"/><stop offset="1" stop-color="#1b3354"/></linearGradient>
 <linearGradient id="bed" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6b4630"/><stop offset="1" stop-color="#3b2418"/></linearGradient>
 <linearGradient id="lantern" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#ff8a2a"/><stop offset=".45" stop-color="#ffc160"/><stop offset="1" stop-color="#f27a22"/></linearGradient>
 <radialGradient id="glow" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ffc56b" stop-opacity=".75"/><stop offset=".4" stop-color="#ff9e45" stop-opacity=".28"/><stop offset="1" stop-color="#ff8a30" stop-opacity="0"/></radialGradient>
 <radialGradient id="screenglow" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ffe7b8" stop-opacity=".45"/><stop offset="1" stop-color="#ffd08c" stop-opacity="0"/></radialGradient>
 <linearGradient id="screen" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff1d2"/><stop offset="1" stop-color="#f3cf92"/></linearGradient>
 <linearGradient id="sleeve" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#8a5a3c"/><stop offset="1" stop-color="#a8704a"/></linearGradient>
 <linearGradient id="tarp" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e0a24a"/><stop offset="1" stop-color="#b8782e"/></linearGradient>
 <filter id="paper" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".012 .02" numOctaves="4" seed="7"/><feColorMatrix values="0 0 0 0 .5  0 0 0 0 .45  0 0 0 0 .4  0 0 0 .55 0"/></filter>
 <filter id="brush" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".035" numOctaves="2" seed="3" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="4"/></filter>
 <filter id="blur3"><feGaussianBlur stdDeviation="3"/></filter>
 <filter id="blur10"><feGaussianBlur stdDeviation="10"/></filter>
</defs>'''

def svg(body, paper=.33):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{DEFS}{body}'
            f'<rect width="{W}" height="{H}" filter="url(#paper)" opacity="{paper}" style="mix-blend-mode:soft-light"/></svg>')

def sky(): return f'<rect width="{W}" height="{H}" fill="url(#sky)"/>'

def rain(n=90, seed=1, y0=0, y1=H, op=.35, amber_from=None):
    r = random.Random(seed); s = ''
    for _ in range(n):
        x, y, l = r.uniform(-40, W), r.uniform(y0, y1), r.uniform(26, 60)
        c = '#ffd08c' if amber_from and y > amber_from and r.random() < .5 else '#cfe0ff'
        s += f'<path d="M{x:.0f},{y:.0f} l-7,{l:.0f}" stroke="{c}" stroke-width="2.2" stroke-linecap="round" opacity="{r.uniform(op*.5, op):.2f}"/>'
    return s

def screen(cx, y, w, h):
    return (f'<ellipse cx="{cx}" cy="{y+h/2}" rx="{w*1.1}" ry="{h*1.3}" fill="url(#screenglow)"/>'
            f'<g filter="url(#brush)"><rect x="{cx-w*.36}" y="{y+h}" width="8" height="{h*.55}" fill="#0c1424"/><rect x="{cx+w*.36-8}" y="{y+h}" width="8" height="{h*.55}" fill="#0c1424"/>'
            f'<rect x="{cx-w/2-8}" y="{y-8}" width="{w+16}" height="{h+16}" rx="3" fill="#101a2c"/>'
            f'<rect x="{cx-w/2}" y="{y}" width="{w}" height="{h}" fill="url(#screen)"/></g>')

def field(y):
    return (f'<rect x="0" y="{y}" width="{W}" height="{H-y}" fill="url(#field)"/>'
            f'<path d="M0,{y} q140,-40 300,-10 q170,-50 330,-5 q160,-45 450,-10 L1080,{y+40} L0,{y+40}z" fill="#0f1a1c"/>')

def car(x, y, s=1, col='#7fa9a6'):
    return (f'<g transform="translate({x},{y}) scale({s})" filter="url(#brush)"><path d="M0,40 q4,-22 40,-26 l20,-22 q20,-6 60,0 l22,22 q34,4 38,26 l0,18 l-180,0z" fill="{col}"/>'
            f'<rect x="58" y="-4" width="66" height="20" rx="4" fill="#1a2a3a" opacity=".85"/><circle cx="36" cy="58" r="13" fill="#0b0f14"/><circle cx="146" cy="58" r="13" fill="#0b0f14"/>'
            f'<rect x="2" y="30" width="10" height="7" fill="#ff6a4a"/><rect x="168" y="30" width="10" height="7" fill="#ff6a4a"/></g>')

def rust(x, y, w, h, seed):
    r = random.Random(seed)
    return ''.join(f'<ellipse cx="{x+r.uniform(0,w):.0f}" cy="{y+r.uniform(0,h):.0f}" rx="{r.uniform(8,26):.0f}" ry="{r.uniform(4,10):.0f}" fill="#8a4a2a" opacity="{r.uniform(.35,.7):.2f}"/>' for _ in range(9))

def truck_back(cx, y, s=1.0, inner=''):
    """Pickup seen from behind; `inner` is drawn inside the bed (between cab and tailgate)."""
    w = 900*s; x = cx-w/2
    cab = (f'<path d="M{x+90*s},{y} q0,-150 120,-160 l{w-420*s},0 q120,10 120,160z" fill="url(#truck)"/>'
           f'<rect x="{x+190*s}" y="{y-128*s}" width="{w-380*s}" height="{105*s}" rx="{22*s}" fill="#14233c"/>'
           f'<path d="M{x+215*s},{y-110*s} l{80*s},0 l-40,{80*s}z" fill="#ffffff" opacity=".06"/>')
    bed = (f'<rect x="{x}" y="{y}" width="{w}" height="{330*s}" rx="{14*s}" fill="url(#truckdark)"/>'
           f'<rect x="{x+38*s}" y="{y+18*s}" width="{w-76*s}" height="{250*s}" fill="url(#bed)"/>'
           + ''.join(f'<rect x="{x+38*s}" y="{y+(40+i*52)*s}" width="{w-76*s}" height="{8*s}" fill="#2a170f" opacity=".5"/>' for i in range(4)))
    gate = (f'<rect x="{x-10*s}" y="{y+250*s}" width="{w+20*s}" height="{230*s}" rx="{16*s}" fill="url(#truck)"/>'
            f'<rect x="{x+20*s}" y="{y+280*s}" width="{w-40*s}" height="{12*s}" rx="6" fill="#20406a" opacity=".6"/>'
            f'<rect x="{x-10*s}" y="{y+300*s}" width="{34*s}" height="{90*s}" rx="6" fill="#d9443a"/><rect x="{x+w-24*s}" y="{y+300*s}" width="{34*s}" height="{90*s}" rx="6" fill="#d9443a"/>'
            f'<rect x="{x-30*s}" y="{y+470*s}" width="{w+60*s}" height="{40*s}" rx="{12*s}" fill="#9aa4b0"/>'
            + rust(x, y+260*s, w, 200*s, 4))
    return f'<g filter="url(#brush)">{cab}{bed}</g>{inner}<g filter="url(#brush)">{gate}</g>'

def lumi(cx, cy, s=1.0, mood='smile', arms='down', legs=True, back=False, glow=True):
    """Lumi: a ribbed cylindrical paper lantern, warm glow, dot eyes, pink cheeks, stick limbs. cy = body centre."""
    w, h = 150*s, 175*s; x, y = cx-w/2, cy-h/2
    g = f'<circle cx="{cx}" cy="{cy}" r="{260*s}" fill="url(#glow)"/>' if glow else ''
    limbs = ''
    st = f'stroke="#1a1410" stroke-width="{7*s:.1f}" stroke-linecap="round" fill="none"'
    if arms == 'down':
        limbs += f'<path d="M{x+6*s},{cy+10*s} q-30,30 -32,{70*s}" {st}/><path d="M{x+w-6*s},{cy+10*s} q30,30 32,{70*s}" {st}/>'
    elif arms == 'up':
        limbs += f'<path d="M{x+6*s},{cy} q-40,-30 -50,{-80*s}" {st}/><path d="M{x+w-6*s},{cy} q40,-30 50,{-80*s}" {st}/>'
    elif arms == 'catch':
        limbs += f'<path d="M{x+6*s},{cy+10*s} q-30,30 -32,{70*s}" {st}/><path d="M{x+w-6*s},{cy+5*s} q50,-10 {85*s},{-45*s}" {st}/><ellipse cx="{x+w+92*s}" cy="{cy-50*s}" rx="{12*s}" ry="{7*s}" fill="#1a1410"/>'
    if legs:
        limbs += f'<path d="M{cx-30*s},{y+h} l-6,{60*s}" {st}/><path d="M{cx+30*s},{y+h} l6,{60*s}" {st}/>'
    body = (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{60*s}" fill="url(#lantern)"/>'
            + ''.join(f'<path d="M{x+8*s},{y+h*k} q{w/2-8*s},{14*s} {w-16*s},0" stroke="#c9601a" stroke-width="{2.4*s:.1f}" fill="none" opacity=".55"/>' for k in (.18, .34, .5, .66, .82))
            + f'<rect x="{cx-48*s}" y="{y-16*s}" width="{96*s}" height="{22*s}" rx="{8*s}" fill="#2a1d16"/><rect x="{cx-44*s}" y="{y+h-6*s}" width="{88*s}" height="{18*s}" rx="{7*s}" fill="#2a1d16"/>')
    face = ''
    if not back:
        face += f'<ellipse cx="{cx}" cy="{cy+38*s}" rx="{42*s}" ry="{34*s}" fill="#fff0cf" opacity=".85"/>'
        ey = cy-22*s
        if mood == 'sleep':
            face += ''.join(f'<path d="M{cx+d*s-12*s},{ey} q{12*s},{10*s} {24*s},0" stroke="#1a1410" stroke-width="{5*s:.1f}" fill="none" stroke-linecap="round"/>' for d in (-30, 30))
        else:
            face += f'<circle cx="{cx-30*s}" cy="{ey}" r="{8.5*s}" fill="#1a1410"/><circle cx="{cx+30*s}" cy="{ey}" r="{8.5*s}" fill="#1a1410"/>'
            face += f'<circle cx="{cx-27*s}" cy="{ey-3*s}" r="{2.4*s}" fill="#fff"/><circle cx="{cx+33*s}" cy="{ey-3*s}" r="{2.4*s}" fill="#fff"/>'
        face += f'<ellipse cx="{cx-50*s}" cy="{ey+20*s}" rx="{13*s}" ry="{8*s}" fill="#ff6f7a" opacity=".6"/><ellipse cx="{cx+50*s}" cy="{ey+20*s}" rx="{13*s}" ry="{8*s}" fill="#ff6f7a" opacity=".6"/>'
        my = ey+20*s
        face += {'smile': f'<path d="M{cx-12*s},{my} q{12*s},{12*s} {24*s},0" stroke="#1a1410" stroke-width="{4.5*s:.1f}" fill="none" stroke-linecap="round"/>',
                 'sleep': f'<path d="M{cx-10*s},{my+2*s} q{10*s},{9*s} {20*s},0" stroke="#1a1410" stroke-width="{4.5*s:.1f}" fill="none" stroke-linecap="round"/>',
                 'o': f'<ellipse cx="{cx}" cy="{my+4*s}" rx="{6*s}" ry="{8*s}" fill="#1a1410"/>',
                 'big': f'<path d="M{cx-18*s},{my-2*s} q{18*s},{28*s} {36*s},0z" fill="#1a1410"/><path d="M{cx-8*s},{my+8*s} q{8*s},{6*s} {16*s},0" fill="#ff7a7a"/>'}[mood]
    return f'{g}<g filter="url(#brush)">{limbs}{body}{face}</g>'

QC = ['#e0b04a', '#c8574a', '#5a8fb8', '#7fae6a', '#e8d6b0', '#9a6ab0', '#e07a3a', '#3f5f9a']
def quilt(x, y, w, h, sq=70, seed=2, wave=10, rot=0):
    r = random.Random(seed); cid = f'q{seed}{int(x)}{int(y)}'
    path = f'M{x},{y+wave} q{w/4},{-wave*2} {w/2},0 q{w/4},{wave*2} {w/2},0 L{x+w},{y+h} q{-w/2},{wave*1.5} {-w},0z'
    cells = ''.join(f'<rect x="{x+i*sq}" y="{y-wave*2+j*sq}" width="{sq}" height="{sq}" fill="{r.choice(QC)}"/>'
                    f'<path d="M{x+i*sq+6},{y-wave*2+j*sq+6} l{sq-12},0" stroke="#fff6e0" stroke-width="2" stroke-dasharray="6 6" opacity=".55"/>'
                    for i in range(int(w//sq)+2) for j in range(int(h//sq)+3))
    return (f'<g filter="url(#brush)" transform="rotate({rot} {x+w/2} {y+h/2})"><clipPath id="{cid}"><path d="{path}"/></clipPath><g clip-path="url(#{cid})">{cells}</g>'
            f'<path d="{path}" fill="none" stroke="#2a1d16" stroke-width="3" opacity=".35"/></g>')

def arm(x0, y0, x1, y1, wdt=70):
    return (f'<g filter="url(#brush)"><path d="M{x0},{y0} L{x1},{y1}" stroke="url(#sleeve)" stroke-width="{wdt}" stroke-linecap="round"/>'
            f'<ellipse cx="{x1+22}" cy="{y1+6}" rx="40" ry="30" fill="#f0b48e"/><path d="M{x1+40},{y1-10} q30,6 34,26" stroke="#f0b48e" stroke-width="20" stroke-linecap="round" fill="none"/></g>')

def basket(x, y, w=300, h=170):
    return (f'<g filter="url(#brush)"><path d="M{x},{y} l{w},0 l-24,{h} l{-w+48},0z" fill="#a8743a"/>'
            + ''.join(f'<path d="M{x+8},{y+k} l{w-16},0" stroke="#7a4f22" stroke-width="5" opacity=".7"/>' for k in range(24, h, 28))
            + f'<path d="M{x+40},{y} q{w/2-40},-120 {w-80},0" stroke="#7a4f22" stroke-width="12" fill="none"/></g>')

def mug(x, y, s=1):
    return (f'<g filter="url(#brush)" transform="translate({x},{y}) scale({s})"><rect x="0" y="0" width="90" height="100" rx="14" fill="#6fa6a0"/><path d="M90,25 q38,0 34,34 q-4,28 -34,26" stroke="#6fa6a0" stroke-width="14" fill="none"/>'
            f'<ellipse cx="45" cy="6" rx="40" ry="10" fill="#4a2a1a"/></g>'
            f'<g opacity=".6" stroke="#fff4e2" stroke-width="5" fill="none" stroke-linecap="round" filter="url(#blur3)"><path d="M{x+30*s},{y-14*s} q-14,-30 4,-52 q16,-20 0,-50"/><path d="M{x+60*s},{y-14*s} q-12,-24 4,-44 q14,-18 0,-40"/></g>')

def thermos(x, y, s=1):
    return (f'<g filter="url(#brush)" transform="translate({x},{y}) scale({s})"><rect x="0" y="30" width="80" height="190" rx="14" fill="#a9b4bf"/><rect x="0" y="30" width="22" height="190" rx="10" fill="#d4dce4" opacity=".6"/>'
            f'<rect x="4" y="0" width="72" height="40" rx="10" fill="#2f4470"/><path d="M80,80 q40,10 30,70" stroke="#2f4470" stroke-width="12" fill="none"/></g>')

def lights(x0, x1, y, sag=60, n=7):
    s = f'<path d="M{x0},{y} Q{(x0+x1)/2},{y+sag*2} {x1},{y}" stroke="#2a1d16" stroke-width="3" fill="none"/>'
    for i in range(1, n+1):
        t = i/(n+1); px = x0+(x1-x0)*t; py = y+sag*2*2*t*(1-t)
        s += f'<circle cx="{px:.0f}" cy="{py+14:.0f}" r="34" fill="url(#glow)"/><ellipse cx="{px:.0f}" cy="{py+14:.0f}" rx="10" ry="14" fill="#ffd08c"/>'
    return s

def grownup_back(cx, y, s=1):
    return (f'<g filter="url(#brush)" transform="translate({cx},{y}) scale({s})"><path d="M-170,330 q-10,-200 70,-240 q100,-40 200,0 q80,40 70,240z" fill="#7a553e"/>'
            f'<ellipse cx="0" cy="-10" rx="88" ry="100" fill="#3b2418"/><path d="M-88,-10 q-6,90 30,120 l116,0 q36,-30 30,-120z" fill="#3b2418"/></g>')

cards = {}
# 1 the place: drive-in at night, Lumi small in the truck bed
cards[1] = svg(sky() + rain(70, 1, 0, 1900, .28) + screen(540, 760, 520, 260) + field(1100)
               + car(80, 1130, .9, '#8fb0a8') + car(800, 1120, .85, '#c98a7a')
               + truck_back(540, 1430, 1.0, lumi(540, 1440, .95, 'smile', 'down', legs=False)))
# 2 the person: rain starts, Lumi catches a drop
cards[2] = svg(sky() + rain(120, 2, 0, 1920, .42) + screen(900, 900, 240, 130) + field(1160)
               + truck_back(470, 1300, 1.35, lumi(520, 1340, 1.55, 'o', 'catch', legs=False)))
# 3 the action: a hand reaches back for the quilt
cards[3] = svg(sky() + rain(110, 3, 0, 1100, .45)
               + f'<g filter="url(#brush)"><rect x="-20" y="1000" width="{W+40}" height="920" fill="#22324e"/><rect x="40" y="680" width="1000" height="360" rx="40" fill="#2c4f7d"/>'
                 f'<rect x="80" y="710" width="920" height="300" rx="30" fill="#0e1a30"/><rect x="0" y="1080" width="{W}" height="300" rx="36" fill="#7a4a2e"/>'
                 + ''.join(f'<path d="M{x},1100 l0,260" stroke="#5e3820" stroke-width="6" opacity=".6"/>' for x in range(120, 1080, 160)) +
                 f'<rect x="-10" y="1360" width="{W+20}" height="560" rx="30" fill="#8e5a36"/><rect x="-10" y="1360" width="{W+20}" height="34" rx="14" fill="#a66c42"/></g>'
               + rain(40, 33, 720, 1000, .35)
               + basket(90, 1420, 340, 190) + quilt(110, 1330, 300, 130, 52, 5, 6, -4) + arm(-80, 1150, 250, 1330, 90)
               + lumi(760, 1250, 1.35, 'big', 'up', legs=True))
# 4 the loving detail: tucked in under the tarp, cocoa
cards[4] = svg(sky() + rain(100, 4, 0, 950, .4, amber_from=700)
               + '<g filter="url(#brush)"><path d="M-40,980 Q540,760 1120,980 L1120,1100 Q540,880 -40,1100z" fill="url(#tarp)"/></g>' + lights(-20, 1100, 1010, 40, 8)
               + '<rect x="0" y="1300" width="1080" height="620" fill="#3b2418"/>'
               + '<g filter="url(#brush)"><rect x="300" y="1180" width="260" height="170" rx="70" fill="#f4efe6" transform="rotate(-6 430 1265)"/><rect x="560" y="1190" width="250" height="160" rx="70" fill="#e9e2d6" transform="rotate(5 685 1270)"/></g>'
               + lumi(560, 1360, 1.6, 'sleep', 'down', legs=False)
               + quilt(170, 1440, 780, 500, 80, 6, 18) + thermos(90, 1260, .9) + mug(870, 1390, 1.0)
               + arm(-80, 1980, 200, 1560, 110))
# 5 the result: snuggled together, from behind, screen ahead
cards[5] = svg(sky() + rain(110, 5, 0, 1900, .32) + screen(540, 820, 440, 220) + field(1150)
               + truck_back(540, 1420, 1.08, grownup_back(640, 1330, .95) + lumi(400, 1430, 1.1, 'smile', 'down', legs=False, back=True)
                            + quilt(120, 1520, 840, 260, 74, 7, 12)))
os.makedirs(OUT, exist_ok=True)
for k, v in cards.items(): open(os.path.join(OUT, f'card{k}.svg'), 'w').write(v)
print('ok')
