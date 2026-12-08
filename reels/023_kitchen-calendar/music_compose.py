import numpy as np, scipy.signal as ss, scipy.io.wavfile as wf, re
from sf2 import load
SR=44100
smpl,recs=load('/usr/share/sounds/sf2/TimGM6mb.sf2')
NOTE={'C':0,'Db':1,'D':2,'Eb':3,'E':4,'F':5,'Gb':6,'G':7,'Ab':8,'A':9,'Bb':10,'B':11}
def midi_of(name):
    m=re.search(r'([A-G]b?)(\d)$',name); return 12*(int(m.group(2))+1)+NOTE[m.group(1)]
pianos=[(60,r) for r in recs if r['name']=='musicbox']
strings=[(r['pitch'],r) for r in recs if r['name'] in ('ensstringsg2','ensstringsc3','ensstringsc4','ensstringsc5')]
def render(bank, midi, dur, vel, rel=1.2, att=0.005):
    root,r=min(bank,key=lambda x:abs(x[0]-midi))
    raw=smpl[r['start']:r['end']].astype(np.float32)/32768
    ls,le=r['ls']-r['start'], r['le']-r['start']
    ratio=2**((midi-root)/12)*r['sr']/SR   # source samples per output sample
    n=int((dur+rel)*SR); pos=np.arange(n)*ratio
    loop=le-ls
    if loop>8:
        over=pos>=le; pos[over]=ls+np.mod(pos[over]-ls,loop)
    else:
        pos=np.minimum(pos,len(raw)-2)
    i=pos.astype(int); f=pos-i
    i=np.minimum(i,len(raw)-2)
    out=raw[i]*(1-f)+raw[i+1]*f
    t=np.arange(n)/SR
    env=np.minimum(1,t/att)*np.where(t<dur,np.exp(-t*0.9),np.exp(-dur*0.9)*np.exp(-(t-dur)*4/rel))
    return out*env*vel
total=21.2
mix=np.zeros((int((total+3)*SR),2),np.float32)
def add(sig,t,pan=0.0):
    s=int(t*SR); e=min(len(mix),s+len(sig)); sig=sig[:e-s]
    mix[s:e,0]+=sig*(1-pan)*0.8; mix[s:e,1]+=sig*(1+pan)*0.8
def n(name): 
    m=re.match(r'([A-G]b?)(\d)',name); return 12*(int(m.group(2))+1)+NOTE[m.group(1)]
beat=60/70; eighth=beat/2
chords=[(0.0,['A2','E3','A3','C4','E4','C4']),(3.43,['F2','C3','F3','A3','C4','A3']),(6.0,['D3','A3','D4','F4','A3','F3']),(7.6,['G2','D3','G3','B3','D4','B3']),
        (8.6,['C3','G3','C4','E4','G4','E4']),(11.0,['B2','G3','B3','D4','G4','D4']),(13.4,['A2','E3','A3','C4','E4','C4']),(15.8,['F2','C3','F3','A3','C4','A3']),(18.2,['C3','G3','C4','E4','G4','C5'])]
for k,(t0,notes) in enumerate(chords):
    t1=chords[k+1][0] if k+1<len(chords) else total-0.6
    vel=0.30 if t0<8.6 else 0.40
    j=0; t=t0
    while t<t1-0.05:
        nt=notes[j%len(notes)]
        add(render(pianos,n(nt)+12,min(1.6,eighth*3),vel*(1.15 if j%6==0 else 1)),t,pan=-0.25+0.1*(j%3))
        j+=1; t+=eighth
    add(render(strings,n(notes[0]),t1-t0,0.045 if t0<8.6 else 0.065,rel=1.2,att=0.6),t0)
    if t0>=18.2: break
# melody from the turn
mel=[(8.6,'E5',1.1),(9.8,'D5',1.1),(11.0,'C5',1.1),(12.2,'D5',1.1),(13.4,'E5',1.1),(14.6,'G5',1.1),(15.8,'E5',1.1),(17.0,'D5',1.1),(18.2,'C5',2.6)]
for t,nm,d in mel: add(render(pianos,n(nm),d,0.55,rel=1.6),t,pan=0.2)
# string pad swell from the turn
pads=[(8.6,['C4','E4','G4'],2.4),(11.0,['B3','D4','G4'],2.4),(13.4,['A3','C4','E4'],2.4),(15.8,['A3','C4','F4'],2.4),(18.2,['G3','C4','E4'],2.8)]
for t,ns,d in pads:
    for nm in ns:
        sig=render(strings,n(nm),d,0.10,rel=1.4,att=0.6); add(sig,t,pan=0)
# reverb: exponentially decaying noise IR
rng=np.random.default_rng(3); L=int(2.4*SR); tt=np.arange(L)/SR
ir=np.stack([rng.standard_normal(L)*np.exp(-tt*2.6) for _ in range(2)],1).astype(np.float32); ir/=np.abs(ir).sum(0)*0.35
wet=np.stack([ss.fftconvolve(mix[:,c],ir[:,c])[:len(mix)] for c in range(2)],1)
out=mix*0.75+wet*0.45
out=ss.sosfilt(ss.butter(2,9000,'low',fs=SR,output='sos'),out,axis=0); out=ss.sosfilt(ss.butter(2,90,'high',fs=SR,output='sos'),out,axis=0)
out=out[:int(total*SR)]
fade=int(1.4*SR); out[-fade:]*=np.linspace(1,0,fade)[:,None]**1.5
out/=np.abs(out).max()/0.9
wf.write('kitchen_calendar_theme.wav',SR,(out*32767).astype(np.int16))
print('ok',out.shape[0]/SR)
