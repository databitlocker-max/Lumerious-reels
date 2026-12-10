# Lumerious soothing theme candidates (original, synthesized, owned). usage: music3.py variant out.wav durs_csv
import numpy as np, scipy.signal as ss, scipy.io.wavfile as wf, sys
V=int(sys.argv[1]); SR=44100; durs=[float(x) for x in sys.argv[3].split(',')]; TOTAL=sum(durs)
starts=list(np.cumsum([0]+durs[:-1])); rng=np.random.default_rng(V*7+1)
mix=np.zeros((int((TOTAL+5)*SR),2),np.float32)
N={'C':0,'Db':1,'D':2,'Eb':3,'E':4,'F':5,'Gb':6,'G':7,'Ab':8,'A':9,'Bb':10,'B':11,'F#':6,'C#':1}
def mi(s): return 12*(int(s[-1])+1)+N[s[:-1]]
def st(k): return starts[k] if k<5 else starts[4]+1.6
def hz(m): return 440*2**((m-69)/12)
def lp(x,c,o=2): return ss.sosfilt(ss.butter(o,c,'low',fs=SR,output='sos'),x)
def add(sig,t,pan=0.0,g=1.0):
    s=int(max(0,t)*SR); e=min(len(mix),s+len(sig)); sig=sig[:e-s]*g
    mix[s:e,0]+=sig*(1-pan*0.7); mix[s:e,1]+=sig*(1+pan*0.7)
def T(d): return np.arange(int(d*SR))/SR
def piano(m,dur,vel):
    f0=hz(m); t=T(dur+2.5); out=np.zeros(len(t))
    for k in range(1,9):
        fk=k*f0*np.sqrt(1+0.0003*k*k)
        if fk>5000: break
        out+=(1/k**2.1)*np.exp(-t*(0.5+0.35*k))*np.sin(2*np.pi*fk*t+rng.uniform(0,6))
    env=np.minimum(1,t/0.015)*np.where(t<dur,1,np.exp(-(t-dur)*3))
    return lp(out*env*vel,3200)
def epiano(m,dur,vel):
    f=hz(m); t=T(dur+2); I=0.2+1.0*np.exp(-t*3)
    x=np.sin(2*np.pi*f*t+I*np.sin(2*np.pi*f*t))*np.exp(-t*0.7)+0.05*np.sin(2*np.pi*f*7*t)*np.exp(-t*12)
    env=np.minimum(1,t/0.006)*np.where(t<dur,1,np.exp(-(t-dur)*3.5))
    return lp(x*env*vel,3500)
def bell(m,dur,vel):
    f=hz(m); t=T(dur+2.5)
    x=np.sin(2*np.pi*f*t)*np.exp(-t*1.3)+0.25*np.sin(2*np.pi*f*2.0*t)*np.exp(-t*3)+0.08*np.sin(2*np.pi*f*3.0*t)*np.exp(-t*6)
    env=np.minimum(1,t/0.004)
    return lp(x*env*vel,5000)
def pluck(m,dur,vel):
    f=hz(m); n=int((dur+2)*SR); p=int(SR/f); buf=lp(rng.uniform(-1,1,p),2500,1); out=np.zeros(n)
    out[:p]=buf
    for i in range(p,n): out[i]=0.4985*(out[i-p]+out[i-p-1 if i-p-1>=0 else 0])
    t=np.arange(n)/SR
    return lp(out*np.where(t<dur+1,1,np.exp(-(t-dur-1)*3))*vel,3000)
def pad(ms,dur,g=1.0,bright=0.15,att=1.6):
    t=T(dur+2.5); out=np.zeros(len(t))
    for m in ms:
        m=mi(m) if isinstance(m,str) else m
        for det in (-5,5):
            ph=2*np.pi*hz(m)*(1+det/1731)*t+0.003*np.sin(2*np.pi*0.3*t)*hz(m)
            out+=np.sin(ph)+bright*np.sin(2*ph)
    env=np.minimum(1,t/att)**2*np.where(t<dur,1,np.exp(-(t-dur)*1.5))
    return out*env*g/len(ms)/2
def kick():
    t=T(0.5); f=48+40*np.exp(-t*30); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*9)
def shaker():
    t=T(0.12); return ss.sosfilt(ss.butter(2,5000,'high',fs=SR,output='sos'),rng.standard_normal(len(t)))*np.exp(-t*45)
def arp(fn,notes,pattern,t0,dur,step,vel,pan=0.0):
    j=0;t=t0
    while t<t0+dur-0.05:
        nm=notes[pattern[j%len(pattern)]]
        add(fn(mi(nm),step*2.5,vel*rng.uniform(0.85,1.0)*(1.12 if j%len(pattern)==0 else 1)),t+rng.uniform(0,0.01),pan=pan*np.sin(j))
        j+=1;t+=step
# ---- variants: per card (chord notes low->high), final card splits into two chords
if V==1:   # Warm Felt Piano, F major, 70 bpm
    ch=[['F2','C3','A3','C4','F4','G4'],['E2','C3','G3','C4','E4','G4'],['D2','A2','F3','A3','C4','E4'],['Bb1','F2','D3','A3','C4','F4'],
        ['C2','G2','E3','G3','Bb3','D4'],['F2','C3','A3','C4','F4','A4']]
    mel=[(1,0.5,'A5',1.2),(1,1.8,'G5',1.4),(2,0.5,'F5',1.2),(2,1.8,'E5',1.5),(3,0.5,'D5',1.2),(3,1.8,'F5',1.5),(4,0.4,'E5',1.6),(5,0.2,'F5',3.0),(5,0.9,'A5',2.5)]
    for i,c in enumerate(ch):
        k=min(i,4); t0=starts[k]+(0 if i<5 else 1.6); d=(durs[k] if i<4 else (1.6 if i==4 else durs[4]-1.6))
        add(piano(mi(c[0])+12,d,0.32),t0); arp(piano,c,[1,2,3,4,5,4,3,2],t0,d,60/70/2,0.2,0.4)
        add(pad(c[1:4],d,0.05),t0)
    for k,o,nm,d in mel: add(piano(mi(nm),d,0.36),st(k)+o,0.2)
elif V==2: # Music Box Lullaby, C major
    ch=[['C3','G3','C4','E4'],['B2','G3','B3','D4'],['A2','E3','A3','C4'],['F2','C3','F3','A3'],['G2','D3','G3','B3'],['C3','G3','C4','E4']]
    mel=[(0,0.6,'E6',.6),(0,1.4,'G6',.6),(0,2.2,'C6',1),(1,0.4,'D6',.6),(1,1.2,'G6',.6),(1,2.0,'B5',1),(2,0.4,'C6',.6),(2,1.2,'E6',.6),(2,2.0,'A5',1.2),
         (3,0.4,'A5',.6),(3,1.2,'C6',.6),(3,2.0,'F6',1),(4,0.3,'D6',.6),(4,1.0,'B5',.6),(4,1.8,'C6',2.5),(4,2.4,'E6',2.5)]
    for i,c in enumerate(ch):
        k=min(i,4); t0=starts[k]+(0 if i<5 else 1.6); d=(durs[k] if i<4 else (1.6 if i==4 else durs[4]-1.6))
        add(pad(c,d,0.10,0.1),t0); add(piano(mi(c[0]),d,0.22),t0)
    for k,o,nm,d in mel: add(bell(mi(nm)-12,d,0.22),st(k)+o,0.3*np.sin(o*3))
elif V==3: # Morning Light acoustic guitar, G major, 74 bpm
    ch=[['G2','D3','G3','B3','D4'],['F#2','D3','A3','D4','F#4'],['E2','B2','G3','B3','D4'],['C3','G3','B3','E4','G4'],['D3','A3','D4','F#4','A4'],['G2','D3','B3','D4','G4']]
    for i,c in enumerate(ch):
        k=min(i,4); t0=starts[k]+(0 if i<5 else 1.6); d=(durs[k] if i<4 else (1.6 if i==4 else durs[4]-1.6))
        arp(pluck,c,[0,2,3,4,1,3,2,4],t0,d,60/74/2,0.32,0.5); add(pad(c[1:4],d,0.05),t0)
    mel=[(2,0.3,'B5',1.4),(2,1.8,'A5',1.4),(3,0.3,'G5',1.4),(3,1.8,'E5',1.4),(4,0.3,'F#5',1.4),(4,1.8,'G5',3.0)]
    for k,o,nm,d in mel: add(bell(mi(nm),d,0.12),st(k)+o,0.2)
elif V==4: # Ambient Glow, Eb major, very calm
    ch=[['Eb3','Bb3','D4','G4'],['Bb2','F3','C4','Eb4'],['C3','G3','Bb3','D4'],['Ab2','Eb3','C4','G4'],['Bb2','F3','Ab3','D4'],['Eb3','Bb3','G4','D5']]
    for i,c in enumerate(ch):
        k=min(i,4); t0=starts[k]+(0 if i<5 else 1.6); d=(durs[k] if i<4 else (1.6 if i==4 else durs[4]-1.6))
        add(pad(c,d+0.8,0.22,0.2,2.0),t0-0.4); add(pad([c[0]],d,0.10,0.0),t0)
    for k in range(5):
        for o in np.arange(0.5,durs[k]-0.3,1.3):
            add(bell(mi(rng.choice(['G5','Bb5','Eb6','D6','F5','C6'])),1.5,0.10),starts[k]+o+rng.uniform(0,0.3),rng.uniform(-0.6,0.6))
elif V in (41,42,43): # Ambient Glow soft variants, Eb major, no high notes, no sudden attacks
    def hum(m,dur,vel,att=0.6):
        t=T(dur+2.5); f=hz(m); vib=1+0.002*np.sin(2*np.pi*4.5*t)*np.minimum(1,t/1.5)
        ph=2*np.pi*f*np.cumsum(vib)/SR; x=np.sin(ph)+0.12*np.sin(2*ph)
        env=(np.minimum(1,t/att)**2)*np.where(t<dur,1,np.exp(-(t-dur)*1.6))
        return lp(x*env*vel,1800)
    def softp(m,dur,vel):
        x=piano(m,dur,vel); t=np.arange(len(x))/SR; return lp(x*np.minimum(1,t/0.09)**2,1600)
    ch=[['Eb3','Bb3','D4','G4'],['Bb2','F3','C4','Eb4'],['C3','G3','Bb3','D4'],['Ab2','Eb3','C4','G4'],['Bb2','F3','Ab3','D4'],['Eb3','Bb3','D4','G4']]
    for i,c in enumerate(ch):
        k=min(i,4); t0=starts[k]+(0 if i<5 else 1.6); d=(durs[k] if i<4 else (1.6 if i==4 else durs[4]-1.6))
        add(pad(c,d+1.0,0.26,0.18,2.2),t0-0.5); add(pad([c[0]],d+0.5,0.08,0.0,1.5),t0-0.2)
        if V==43:
            for j,n_ in enumerate(c[:3]): add(softp(mi(n_),d,0.09),t0+0.15+j*0.35,pan=0.3*(j-1))
    if V==42:
        mel=[(0,1.0,'G4',2.2),(1,0.4,'F4',1.4),(1,1.9,'Eb4',1.6),(2,0.4,'D4',1.4),(2,1.9,'G4',1.6),(3,0.4,'Ab4',1.4),(3,1.9,'G4',1.6),(4,0.4,'F4',1.3),(5,0.1,'G4',3.0)]
        for k,o,nm,d in mel: add(hum(mi(nm),d,0.10),st(k)+o,0.15)
    if V==43:
        mel=[(1,1.6,'Bb4',2.0),(2,1.6,'G4',2.0),(3,1.6,'C5',2.0),(5,0.3,'Bb4',3.0)]
        for k,o,nm,d in mel: add(softp(mi(nm),d,0.08),st(k)+o,0.2)
elif V==44: # Ambient Glow C + soft rhythmic piano pulse. Beat 0.9 s (66.7 BPM); cards = 4,4,4,4,6 beats
    B=0.9
    def softp(m,dur,vel):
        x=piano(m,dur,vel); t=np.arange(len(x))/SR; return lp(x*np.minimum(1,t/0.07)**2,1400)
    # (start_beat, beats, pad voicing, pulse pattern notes)
    bars=[(0,4,['Eb3','Bb3','D4','G4'],['Eb3','Bb3','G3','Bb3']),
          (4,4,['Bb2','F3','C4','Eb4'],['Bb2','F3','D3','F3']),
          (8,4,['C3','G3','Bb3','D4'],['C3','G3','Eb3','G3']),
          (12,4,['Ab2','Eb3','C4','G4'],['Ab2','Eb3','C3','Eb3']),
          (16,2,['Bb2','F3','Ab3','D4'],['Bb2','F3','D3','F3']),
          (18,4,['Eb3','Bb3','D4','G4'],['Eb3','Bb3','G3','Bb3'])]
    for sb,nb,voic,pat in bars:
        t0=sb*B; d=nb*B
        add(pad(voic,d+1.0,0.24,0.18,2.2),t0-0.5); add(pad([voic[0]],d+0.5,0.07,0.0,1.5),t0-0.2)
        for j in range(nb):
            nm=pat[j%4]; v=0.052 if j%4==0 else 0.036
            if sb==18 and j>=2: v*=0.6
            add(softp(mi(nm)+12,B*1.6,v),t0+j*B,pan=0.25*(-1)**j)
    mel=[(5,'D4'),(7,'C4'),(9,'Bb3'),(11,'D4'),(13,'C4'),(15,'Bb3'),(17,'D4'),(18,'Eb4')]
    for b,nm in mel: add(softp(mi(nm)+12,B*1.8,0.045),b*B+0.02,0.15)
elif V==5: # Lo-fi Sunday, Bb major, soft Rhodes + light beat, 72 bpm
    ch=[['Eb3','G3','Bb3','D4'],['D3','F3','A3','C4'],['C3','Eb3','G3','Bb3'],['F2','Eb3','A3','C4'],['Eb3','G3','Bb3','D4'],['Bb2','D3','F3','A3','C4']]
    b=60/72
    for i,c in enumerate(ch):
        k=min(i,4); t0=starts[k]+(0 if i<5 else 1.6); d=(durs[k] if i<4 else (1.6 if i==4 else durs[4]-1.6))
        for n_ in c: add(epiano(mi(n_),min(d,2.0),0.16),t0+rng.uniform(0,0.03))
        if d>2.3:
            for n_ in c[1:]: add(epiano(mi(n_),d-2.2,0.10),t0+b*2.5)
        add(epiano(mi(c[0])-12,d,0.25),t0)
    t=starts[1]
    while t<TOTAL-1.2:
        if int(round((t-starts[1])/b))%2==0: add(kick(),t,0,0.20)
        add(shaker(),t+b/2,0.3,0.035); t+=b
    mel=[(1,0.6,'F5',.8),(1,1.5,'D5',1.2),(2,0.6,'Eb5',.8),(2,1.5,'G5',1.4),(3,0.6,'F5',1.0),(3,1.8,'C5',1.2),(4,0.5,'D5',2.5)]
    for k,o,nm,d in mel: add(epiano(mi(nm),d,0.18),st(k)+o,0.2)
# gentle room reverb
L=int(2.8*SR); tt=np.arange(L)/SR
ir=np.stack([rng.standard_normal(L)*np.exp(-tt*2.2) for _ in range(2)],1)
ir=ss.sosfilt(ss.butter(1,3500,'low',fs=SR,output='sos'),ir,axis=0); ir/=np.sqrt((ir**2).sum(0))*3.2
wet=np.stack([ss.fftconvolve(mix[:,c],ir[:,c])[:len(mix)] for c in range(2)],1)
out=mix*0.8+wet*0.5
out=ss.sosfilt(ss.butter(2,(3200 if V>40 else 7000),'low',fs=SR,output='sos'),out,axis=0); out=ss.sosfilt(ss.butter(2,45,'high',fs=SR,output='sos'),out,axis=0)
out=out[:int(TOTAL*SR)]; t=np.arange(len(out))/SR
out*=(np.minimum(1,t/0.6)*np.clip((TOTAL-t)/1.8,0,1))[:,None]; out/=np.abs(out).max()*1.12
wf.write(sys.argv[2],SR,(out*32767).astype(np.int16))
