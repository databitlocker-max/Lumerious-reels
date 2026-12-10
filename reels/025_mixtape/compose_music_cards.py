# Lumerious "Story Cards" theme v2: dark-warm ambient. Sub-bass swells, warm pad, sparse felt piano,
# soft swell + low hit on every card change. ~76 BPM feel, B-flat minor resolving to D-flat major. Original, owned.
# usage: music2.py out.wav card_durations_csv
import numpy as np, scipy.signal as ss, scipy.io.wavfile as wf, sys
SR=44100; durs=[float(x) for x in sys.argv[2].split(',')]; TOTAL=sum(durs)
starts=np.cumsum([0]+durs[:-1])
rng=np.random.default_rng(11)
mix=np.zeros((int((TOTAL+5)*SR),2),np.float32)
def hz(m): return 440*2**((m-69)/12)
N={'C':0,'Db':1,'D':2,'Eb':3,'E':4,'F':5,'Gb':6,'G':7,'Ab':8,'A':9,'Bb':10,'B':11}
def mi(s): return 12*(int(s[-1])+1)+N[s[:-1]]
def add(sig,t,pan=0.0,g=1.0):
    s=int(max(0,t)*SR); e=min(len(mix),s+len(sig)); sig=sig[:e-s]*g
    mix[s:e,0]+=sig*(1-pan); mix[s:e,1]+=sig*(1+pan)
def piano(m,dur,vel):
    f0=hz(m); n=int((dur+3)*SR); t=np.arange(n)/SR; out=np.zeros(n,np.float32)
    for k in range(1,12):
        fk=k*f0*np.sqrt(1+0.00035*k*k)
        if fk>9000: break
        a=(1/k**1.4)*np.exp(-(k-1)*0.25)
        for det in (-0.8,0.7): out+=a*np.exp(-t*(0.35+0.18*k))*np.sin(2*np.pi*fk*(1+det/1731)*t+rng.uniform(0,6.28))/2
    env=np.minimum(1,t/0.02)*np.where(t<dur,1,np.exp(-(t-dur)*2.5))
    return (out*env*vel).astype(np.float32)
def pad(ms,dur,cut=2000):
    n=int((dur+2.5)*SR); t=np.arange(n)/SR; out=np.zeros(n)
    for m in ms:
        for det in (-7,0,7):
            ph=2*np.pi*hz(m)*(1+det/1731)*t+rng.uniform(0,6.28)
            out+=sum(np.sin(k*ph)/k for k in range(1,7))   # soft saw
    env=np.minimum(1,t/1.0)**1.5*np.where(t<dur,1,np.exp(-(t-dur)*1.8))
    out=ss.sosfilt(ss.butter(2,cut,'low',fs=SR,output='sos'),out)*env
    return (out/len(ms)/3).astype(np.float32)
def sub(m,dur):
    n=int((dur+1)*SR); t=np.arange(n)/SR; f=hz(m)
    x=np.sin(2*np.pi*f*t)+0.25*np.sin(4*np.pi*f*t); x=np.tanh(1.4*x)
    env=np.minimum(1,t/0.35)*np.where(t<dur-0.25,1,np.exp(-(t-(dur-0.25))*6))
    return (x*env).astype(np.float32)
def swell(d=1.0):
    n=int(d*SR); t=np.arange(n)/SR
    x=ss.sosfilt(ss.butter(2,[300,3000],'band',fs=SR,output='sos'),rng.standard_normal(n))
    return (x*(t/d)**3).astype(np.float32)
def hit():
    n=int(2.2*SR); t=np.arange(n)/SR; f=55*np.exp(-t*3)+38
    return (np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*2.2)).astype(np.float32)
# chords per card: (sub root, pad voicing, piano notes [(offset_s,note,dur)])
plan=[('Bb1',['Bb2','F3','Db4','C4'],[(0.6,'F5',1.2),(1.9,'Db5',1.5)]),
      ('Gb1',['Gb2','Db3','Bb3','F4'],[(0.4,'Bb4',1.0),(1.4,'Db5',1.0),(2.4,'F5',1.4)]),
      ('Db2',['Db3','Ab3','Eb4','F4'],[(0.4,'Ab5',1.2),(1.6,'F5',1.0),(2.6,'Eb5',1.2)]),
      ('Ab1',['Ab2','Eb3','C4','Bb3'],[(0.4,'C5',1.0),(1.5,'Eb5',1.0),(2.5,'Bb4',1.4)]),
      ('Gb1',['Gb2','Db3','Bb3','F4'],[(0.5,'Bb4',1.2),(1.7,'Db5',1.2)])]
for i,(root,voic,mel) in enumerate(plan):
    t0=starts[i]; d=durs[i]
    if i==len(plan)-1:   # final card: Gb -> Db (warm resolution)
        h=min(1.9,d*0.42)
        add(sub(mi(root),h),t0,g=0.2); add(pad([mi(x) for x in voic],h),t0,g=0.55)
        add(sub(mi('Db2'),d-h+1.5),t0+h,g=0.2); add(pad([mi(x) for x in ['Db3','Ab3','F4','Eb4']],d-h+1.5,cut=2400),t0+h,g=0.6)
        for off,nm,du in mel: add(piano(mi(nm),du,0.5),t0+off,pan=0.2)
        add(piano(mi('F5'),2.5,0.38),t0+h+0.2,pan=0.1); add(piano(mi('Ab5'),2.5,0.22),t0+h+0.9,pan=-0.1)
    else:
        add(sub(mi(root),d+0.15),t0,g=0.2); add(pad([mi(x) for x in voic],d),t0,g=0.55 if i else 0.45)
        for off,nm,du in mel: add(piano(mi(nm),du,0.5 if i else 0.42),t0+off,pan=0.2*(-1)**(len(nm)))
    if i>0: add(swell(0.9),t0-0.9,g=0.05); add(hit(),t0,g=0.16)
# long dark reverb
L=int(4.0*SR); tt=np.arange(L)/SR
ir=np.stack([rng.standard_normal(L)*np.exp(-tt*1.5) for _ in range(2)],1).astype(np.float32)
ir=ss.sosfilt(ss.butter(1,3000,'low',fs=SR,output='sos'),ir,axis=0); ir/=np.sqrt((ir**2).sum(0))*2.6
wet=np.stack([ss.fftconvolve(mix[:,c],ir[:,c])[:len(mix)] for c in range(2)],1)
out=mix*0.75+wet*0.6
out=ss.sosfilt(ss.butter(2,10000,"low",fs=SR,output='sos'),out,axis=0)
out=ss.sosfilt(ss.butter(2,28,'high',fs=SR,output='sos'),out,axis=0)
out=out[:int(TOTAL*SR)]; t=np.arange(len(out))/SR
out*=(np.minimum(1,t/0.4)*np.clip((TOTAL-t)/1.5,0,1))[:,None]
out/=np.abs(out).max()*1.1
wf.write(sys.argv[1],SR,(out*32767).astype(np.int16))
