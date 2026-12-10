# Code-drawn Lumerious storybook cards (1080x1920 SVG -> PNG via Chromium)
import os, sys
W,H=1080,1920
OUT=sys.argv[1]
DEFS='''<defs>
 <linearGradient id="wall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0c1830"/><stop offset=".55" stop-color="#16264a"/><stop offset="1" stop-color="#1f2c4a"/></linearGradient>
 <linearGradient id="wood" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#b8682e"/><stop offset=".25" stop-color="#8a4a22"/><stop offset="1" stop-color="#4a2512"/></linearGradient>
 <linearGradient id="woodside" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5a2e15"/><stop offset="1" stop-color="#2e170b"/></linearGradient>
 <linearGradient id="silver" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e9d6bd"/><stop offset=".45" stop-color="#b9a088"/><stop offset="1" stop-color="#6d5a4a"/></linearGradient>
 <linearGradient id="silverdark" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8f7a66"/><stop offset="1" stop-color="#4c3d32"/></linearGradient>
 <radialGradient id="lampglow" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ffd08a" stop-opacity=".95"/><stop offset=".35" stop-color="#ff9e45" stop-opacity=".45"/><stop offset="1" stop-color="#ff8a30" stop-opacity="0"/></radialGradient>
 <radialGradient id="softglow" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ffb866" stop-opacity=".55"/><stop offset="1" stop-color="#ff8a30" stop-opacity="0"/></radialGradient>
 <radialGradient id="redglow" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ff5a3a" stop-opacity=".9"/><stop offset="1" stop-color="#ff3a20" stop-opacity="0"/></radialGradient>
 <radialGradient id="speaker" cx=".45" cy=".4" r=".6"><stop offset="0" stop-color="#3a2c24"/><stop offset="1" stop-color="#140e0b"/></radialGradient>
 <linearGradient id="night" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#14285a"/><stop offset="1" stop-color="#2c4a8a"/></linearGradient>
 <linearGradient id="morning" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5d5560"/><stop offset=".5" stop-color="#8a7468"/><stop offset="1" stop-color="#a98466"/></linearGradient>
 <linearGradient id="sunbeam" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#ffd59a" stop-opacity=".55"/><stop offset="1" stop-color="#ffd59a" stop-opacity="0"/></linearGradient>
 <pattern id="grille" width="14" height="14" patternUnits="userSpaceOnUse"><circle cx="7" cy="7" r="3.2" fill="#0a0706" opacity=".85"/></pattern>
 <pattern id="plaid" width="60" height="60" patternUnits="userSpaceOnUse"><rect width="60" height="60" fill="#2f3f78"/><rect y="22" width="60" height="14" fill="#7a2f3a" opacity=".8"/><rect x="22" width="14" height="60" fill="#7a2f3a" opacity=".6"/><rect y="27" width="60" height="3" fill="#d9b48a" opacity=".5"/><rect x="27" width="3" height="60" fill="#d9b48a" opacity=".4"/></pattern>
 <filter id="paper" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".012 .02" numOctaves="4" seed="7"/><feColorMatrix values="0 0 0 0 .5  0 0 0 0 .45  0 0 0 0 .4  0 0 0 .55 0"/></filter>
 <filter id="brush" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".035" numOctaves="2" seed="3" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="5"/></filter>
 <filter id="blur8"><feGaussianBlur stdDeviation="8"/></filter>
 <filter id="blur3"><feGaussianBlur stdDeviation="3"/></filter>
 <filter id="blur30"><feGaussianBlur stdDeviation="30"/></filter>
</defs>'''
def svg(body,paper_op=.35):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{DEFS}{body}<rect width="{W}" height="{H}" filter="url(#paper)" opacity="{paper_op}" style="mix-blend-mode:soft-light"/></svg>'
def stars(n=40,seed=1,ymax=900):
    import random; r=random.Random(seed)
    return ''.join(f'<circle cx="{r.uniform(0,W):.0f}" cy="{r.uniform(40,ymax):.0f}" r="{r.uniform(.8,2.2):.1f}" fill="#f4e6c8" opacity="{r.uniform(.15,.5):.2f}"/>' for _ in range(n))
def window(x,y,w,h):
    return f'''<g filter="url(#brush)"><rect x="{x-14}" y="{y-14}" width="{w+28}" height="{h+28}" rx="6" fill="#3a2418"/>
<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#night)"/>
<path d="M{x+w*.72},{y+h*.18} a34,34 0 1,0 30,46 a28,28 0 1,1 -30,-46z" fill="#f6e2b0"/>
<circle cx="{x+w*.3}" cy="{y+h*.3}" r="2" fill="#fff" opacity=".7"/><circle cx="{x+w*.5}" cy="{y+h*.12}" r="1.6" fill="#fff" opacity=".6"/>
<path d="M{x},{y+h} L{x},{y+h*.62} q{w*.12},-{h*.2} {w*.25},-{h*.05} q{w*.1},-{h*.22} {w*.28},-{h*.08} q{w*.18},-{h*.15} {w*.3},{h*.04} q{w*.1},-{h*.1} {w*.17},{h*.05} L{x+w},{y+h}z" fill="#0b1630"/>
<rect x="{x+w/2-5}" y="{y}" width="10" height="{h}" fill="#3a2418"/><rect x="{x}" y="{y+h*.5-5}" width="{w}" height="10" fill="#3a2418"/>
<rect x="{x-24}" y="{y+h+10}" width="{w+48}" height="22" rx="4" fill="#4a2c1a"/></g>'''
def lamp(x,y,s=1.0,flip=False):
    t=f'translate({x},{y}) scale({-s if flip else s},{s})'
    return f'''<g transform="{t}"><circle cx="70" cy="150" r="330" fill="url(#lampglow)"/>
<g filter="url(#brush)"><ellipse cx="0" cy="420" rx="75" ry="20" fill="#3a2a1c"/><rect x="-55" y="398" width="110" height="24" rx="10" fill="#7a5a36"/>
<path d="M-6,400 L-30,190 L40,60" stroke="#5a4028" stroke-width="16" fill="none" stroke-linecap="round"/>
<circle cx="-30" cy="190" r="13" fill="#6a4c30"/>
<path d="M10,40 q60,-70 150,-10 l-40,130 q-60,10 -150,-40z" fill="#6b4a2c"/><path d="M-30,120 q60,40 150,40" stroke="#ffcf87" stroke-width="10" fill="none"/>
<ellipse cx="45" cy="150" rx="34" ry="20" fill="#fff2cf"/></g></g>'''
def desk(y,x0=-40,x1=W+40,depth=60):
    return f'''<g filter="url(#brush)"><rect x="{x0}" y="{y}" width="{x1-x0}" height="{depth}" fill="url(#wood)"/>
<rect x="{x0}" y="{y+depth}" width="{x1-x0}" height="{H-y-depth}" fill="url(#woodside)"/>
<path d="M{x0},{y+4} L{x1},{y+4}" stroke="#e7a065" stroke-width="3" opacity=".6"/></g>'''
def boombox(x,y,s=1.0,rec=False):
    return f'''<g transform="translate({x},{y}) scale({s})" filter="url(#brush)">
<rect x="-20" y="250" width="680" height="30" rx="14" fill="#000" opacity=".35" filter="url(#blur8)"/>
<path d="M150,-70 L150,-10 M490,-70 L490,-10" stroke="#8f7a66" stroke-width="14" stroke-linecap="round"/>
<rect x="140" y="-84" width="360" height="22" rx="11" fill="url(#silverdark)"/>
<rect x="0" y="0" width="640" height="270" rx="22" fill="url(#silver)"/>
<rect x="0" y="0" width="640" height="270" rx="22" fill="none" stroke="#f6e7d0" stroke-width="3" opacity=".5"/>
<g>{''.join(f'<rect x="{200+i*36}" y="-26" width="28" height="30" rx="4" fill="#5c4a3c"/>' for i in range(6))}</g>
<rect x="416" y="-26" width="28" height="30" rx="4" fill="{'#d8452e' if rec else '#7a3a2e'}"/>
{f'<circle cx="430" cy="-40" r="60" fill="url(#redglow)"/><circle cx="430" cy="-40" r="7" fill="#ffd0b8"/>' if rec else '<circle cx="430" cy="-40" r="5" fill="#5a2a22"/>'}
<rect x="190" y="26" width="260" height="34" rx="6" fill="#2a1f19"/>
<g stroke="#e8c69a" stroke-width="2" opacity=".7">{''.join(f'<line x1="{205+i*12}" y1="{36 if i%4 else 30}" x2="{205+i*12}" y2="50"/>' for i in range(20))}</g>
<line x1="300" y1="30" x2="300" y2="56" stroke="#ff7a4a" stroke-width="3"/>
<circle cx="125" cy="155" r="100" fill="#4a3a30"/><circle cx="125" cy="155" r="90" fill="url(#speaker)"/><circle cx="125" cy="155" r="88" fill="url(#grille)" opacity=".6"/>
<circle cx="515" cy="155" r="100" fill="#4a3a30"/><circle cx="515" cy="155" r="90" fill="url(#speaker)"/><circle cx="515" cy="155" r="88" fill="url(#grille)" opacity=".6"/>
<rect x="240" y="80" width="160" height="150" rx="8" fill="#5e4c3f"/><rect x="254" y="96" width="132" height="78" rx="6" fill="#1e1612"/>
<rect x="268" y="108" width="104" height="54" rx="5" fill="#3a2c22"/><circle cx="295" cy="135" r="14" fill="#d9c2a0"/><circle cx="345" cy="135" r="14" fill="#d9c2a0"/>
<circle cx="295" cy="135" r="5" fill="#3a2c22"/><circle cx="345" cy="135" r="5" fill="#3a2c22"/>
<rect x="254" y="186" width="132" height="30" rx="5" fill="#4a3c32"/>
<circle cx="600" cy="40" r="16" fill="#5c4a3c"/><rect x="30" y="28" width="40" height="24" rx="4" fill="#5c4a3c"/></g>'''
def cassette(x,y,s=1.0,heart=False,rot=0,ribbon=False):
    return f'''<g transform="translate({x},{y}) rotate({rot}) scale({s})" filter="url(#brush)">
<rect x="6" y="10" width="300" height="190" rx="14" fill="#000" opacity=".35" filter="url(#blur8)"/>
<rect x="0" y="0" width="300" height="190" rx="14" fill="#3b3330"/><rect x="0" y="0" width="300" height="190" rx="14" fill="none" stroke="#9a8a7e" stroke-width="3" opacity=".6"/>
<rect x="22" y="18" width="256" height="78" rx="6" fill="#f3e6cf"/>
<g stroke="#c9b79c" stroke-width="2">{''.join(f'<line x1="36" y1="{40+i*16}" x2="264" y2="{40+i*16}"/>' for i in range(3))}</g>
{'<path d="M150,82 C110,58 104,30 126,26 C140,24 148,36 150,42 C152,36 160,24 174,26 C196,30 190,58 150,82z" fill="#c8322a"/>' if heart else ''}
<rect x="70" y="106" width="160" height="54" rx="27" fill="#241d1a"/><circle cx="110" cy="133" r="20" fill="#d9c8ae"/><circle cx="190" cy="133" r="20" fill="#d9c8ae"/>
<circle cx="110" cy="133" r="8" fill="#241d1a"/><circle cx="190" cy="133" r="8" fill="#241d1a"/>
<path d="M60,190 L80,165 L220,165 L240,190z" fill="#2c2522"/>
{'<rect x="-6" y="80" width="312" height="26" fill="#c8322a"/><rect x="140" y="-6" width="24" height="202" fill="#b52a24"/><path d="M152,92 C110,40 80,60 100,96 C112,112 140,100 152,92 C164,100 192,112 204,96 C224,60 194,40 152,92z" fill="#d83a30"/><path d="M152,92 l-30,80 M152,92 l34,78" stroke="#c8322a" stroke-width="16" stroke-linecap="round"/>' if ribbon else ''}
</g>'''
def pen(x,y,rot):
    return f'<g transform="translate({x},{y}) rotate({rot})" filter="url(#brush)"><rect x="4" y="8" width="300" height="22" rx="11" fill="#000" opacity=".3" filter="url(#blur3)"/><rect x="0" y="0" width="300" height="22" rx="11" fill="#b8b0a8"/><rect x="230" y="0" width="70" height="22" rx="11" fill="#8a2a22"/><path d="M0,0 L-34,11 L0,22z" fill="#d8c8b0"/><path d="M-26,8 L-34,11 L-26,14z" fill="#8a2a22"/></g>'
def books(x,y):
    return f'<g filter="url(#brush)"><rect x="{x}" y="{y}" width="190" height="44" rx="4" fill="#7a2f2a"/><rect x="{x+10}" y="{y-40}" width="170" height="40" rx="4" fill="#2f4470"/><rect x="{x-6}" y="{y-76}" width="180" height="36" rx="4" fill="#9a6a3a"/></g>'
def teen(x,y,s=1.0):
    return f'''<g transform="translate({x},{y}) scale({s})" filter="url(#brush)">
<ellipse cx="0" cy="430" rx="230" ry="30" fill="#000" opacity=".35" filter="url(#blur8)"/>
<path d="M-150,420 q-30,-120 20,-220 q60,-60 130,-60 q80,0 120,70 q40,90 20,210z" fill="#e8dcc6"/>
<path d="M-168,290 q170,-40 340,0 l-4,46 q-166,-40 -330,0z" fill="#2c3f74"/><path d="M-166,330 q168,-36 334,0 l-2,26 q-166,-34 -330,0z" fill="#a5333a"/>
<path d="M-150,420 q-30,-120 20,-220 q60,-60 130,-60 q80,0 120,70 q40,90 20,210z" fill="none" stroke="#ffb870" stroke-width="5" opacity=".55"/>
<circle cx="-10" cy="60" r="92" fill="#4a2a1a"/>
{''.join(f'<circle cx="{-10+80*__import__("math").cos(a/10*6.28):.0f}" cy="{55+70*__import__("math").sin(a/10*6.28)-(15 if __import__("math").sin(a/10*6.28)<0 else 0):.0f}" r="34" fill="#4a2a1a"/>' for a in range(10))}
<path d="M-105,40 q95,-120 190,0" stroke="#22201e" stroke-width="16" fill="none"/>
<rect x="-128" y="40" width="40" height="66" rx="18" fill="#2a2624"/><rect x="66" y="40" width="40" height="66" rx="18" fill="#2a2624"/>

<path d="M-200,430 q-20,-60 40,-80 l300,0 q60,20 40,80z" fill="#3a5288"/>
<ellipse cx="-190" cy="440" rx="58" ry="26" fill="#2a2a2a"/><ellipse cx="200" cy="440" rx="58" ry="26" fill="#2a2a2a"/></g>'''
def rug(y):
    return f'<g filter="url(#brush)"><ellipse cx="640" cy="{y}" rx="420" ry="70" fill="#7a5a48"/><ellipse cx="640" cy="{y}" rx="380" ry="56" fill="none" stroke="#a88a6a" stroke-width="6" stroke-dasharray="14 10"/></g>'
cards={}
# 1: room, boombox on desk, lamp, window
cards[1]=svg(f'''<rect width="{W}" height="{H}" fill="url(#wall)"/>{stars(30,1,700)}
<circle cx="260" cy="1180" r="520" fill="url(#softglow)"/>
{window(760,900,260,300)}
<g filter="url(#brush)"><path d="M1010,860 q40,240 10,560 l80,0 l0,-560z" fill="url(#plaid)" opacity=".9"/></g>
{desk(1400)}{lamp(110,1000,1.0)}{boombox(250,1150,0.9)}{cassette(760,1320,0.55,rot=-6)}
<g filter="url(#brush)"><path d="M-40,1700 q300,-80 520,40 l0,260 l-520,0z" fill="url(#plaid)"/></g>''')
# 2: teen waiting on floor, boombox on desk
cards[2]=svg(f'''<rect width="{W}" height="{H}" fill="url(#wall)"/>{stars(30,2,700)}
<circle cx="230" cy="1220" r="460" fill="url(#softglow)"/>
{window(740,1000,260,300)}
<rect x="-40" y="1560" width="{W+80}" height="400" fill="#3a2316"/><path d="M-40,1560 L1120,1560" stroke="#6a4024" stroke-width="4"/>
{desk(1290,-40,520,50)}{lamp(90,920,0.8)}{boombox(140,1110,0.55)}{cassette(300,1250,0.3,rot=-4)}
{rug(1790)}{teen(660,1250,1.2)}''')
# 3: close-up boombox with REC glowing
cards[3]=svg(f'''<rect width="{W}" height="{H}" fill="url(#wall)"/>{stars(24,3,700)}
<circle cx="140" cy="1000" r="560" fill="url(#softglow)"/>
{lamp(-40,780,0.95)}{desk(1640,-40,W+40,60)}{boombox(-130,1150,2.0,rec=True)}''')
# 4: cassette with heart on desk, pen
cards[4]=svg(f'''<rect width="{W}" height="{H}" fill="url(#wall)"/>{stars(24,4,700)}
<circle cx="420" cy="1300" r="620" fill="url(#softglow)"/>
{desk(1040,-40,W+40,40)}
<g opacity=".55" filter="url(#blur3)">{boombox(240,830,0.75)}</g>{lamp(20,700,0.8)}
{books(760,1150)}
{cassette(200,1230,1.75,heart=True,rot=-5)}{pen(640,1620,-28)}''')
# 5: locker in morning light, cassette with ribbon
cards[5]=svg(f'''<rect width="{W}" height="{H}" fill="url(#morning)"/>
<path d="M0,820 L700,1500 L700,1920 L0,1920z" fill="url(#sunbeam)" opacity=".6"/>
<g filter="url(#brush)"><rect x="200" y="1000" width="760" height="920" fill="#6f7d92"/><rect x="230" y="1030" width="700" height="890" fill="#2c2a2e"/>
<rect x="230" y="1030" width="700" height="890" fill="url(#softglow)" opacity=".5"/>
<rect x="230" y="1420" width="700" height="26" fill="#9aa6b8"/>
<path d="M960,1000 L1080,960 L1080,1920 L960,1920z" fill="#8a97ab"/>
{''.join(f'<rect x="990" y="{1080+i*34}" width="60" height="12" rx="6" fill="#5d6a80"/>' for i in range(4))}
<rect x="720" y="1150" width="50" height="270" rx="5" fill="#8a2f2a"/><rect x="775" y="1170" width="44" height="250" rx="5" fill="#d8c19a"/><rect x="824" y="1190" width="40" height="230" rx="5" fill="#2f4470"/>
<path d="M420,1640 q60,-160 160,0 l0,280 l-160,0z" fill="#5a4a3a"/><path d="M640,1600 q80,-120 180,0 l20,320 l-210,0z" fill="#2f4470"/><path d="M700,1620 l30,300" stroke="#e8dcc6" stroke-width="14"/></g>
{cassette(300,1200,1.25,ribbon=True,rot=-3)}
<circle cx="460" cy="1300" r="300" fill="url(#softglow)" opacity=".6"/>''',paper_op=.3)
os.makedirs(OUT,exist_ok=True)
for k,v in cards.items(): open(os.path.join(OUT,f'card{k}.svg'),'w').write(v)
print('ok')
