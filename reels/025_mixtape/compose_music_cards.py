# Original "Lumerious Cards" theme: felt piano + warm pad + tape hiss. 66 BPM, D major. Fully synthesized, owned.
import numpy as np, scipy.signal as ss, scipy.io.wavfile as wf, sys
SR=44100; TOTAL=float(sys.argv[2]) if len(sys.argv)>2 else 17.0
rng=np.random.default_rng(7)
mix=np.zeros((int((TOTAL+4)*SR),2),np.float32)
def hz(m): return 440*2**((m-69)/12)
N={'C':0,'C#':1,'D':2,'D#':3,'E':4,'F':5,'F#':6,'G':7,'G#':8,'A':9,'A#':10,'B':11}
def mi(s): 
    name,o=(s[:-1],int(s[-1])); return 12*(o+1)+N[name]
def piano(m,dur,vel):
    f0=hz(m); n=int((dur+2.5)*SR); t=np.arange(n)/SR; out=np.zeros(n,np.float32)
    B=0.00035; bright=0.5+vel
    for k in range(1,14):
        fk=k*f0*np.sqrt(1+B*k*k)
        if fk>7000: break
        a=(1/k**1.7)*np.exp(-(k-1)*(0.55/bright))
        dec=0.45+0.28*k+f0/900
        for det in (-0.7,0.0,0.6):
            out+=a*np.exp(-t*dec)*np.sin(2*np.pi*fk*(1+det/1731)*t+rng.uniform(0,6.28))/3
    att=np.minimum(1,t/0.012)
    rel=np.where(t<dur,1,np.exp(-(t-dur)*3.2))
    thump=ss.sosfilt(ss.butter(2,[60,500],'band',fs=SR,output='sos'),rng.standard_normal(n))*np.exp(-t*40)*0.08
    return ((out*att+thump)*rel*vel).astype(np.float32)
def pad(ms,dur):
    n=int((dur+2)*SR); t=np.arange(n)/SR; out=np.zeros(n)
    for m in ms:
        for det in (-4,4):
            f=hz(m)*(1+det/1731); ph=2*np.pi*f*t
            out+=np.sin(ph)+0.3*np.sin(2*ph)+0.12*np.sin(3*ph)
    env=np.minimum(1,t/1.4)*np.where(t<dur,1,np.exp(-(t-dur)*2))
    out=ss.sosfilt(ss.butter(2,1100,'low',fs=SR,output='sos'),out)*env
    return (out/len(ms)).astype(np.float32)
def add(sig,t,pan=0.0,g=1.0):
    s=int(t*SR); e=min(len(mix),s+len(sig)); sig=sig[:e-s]*g
    mix[s:e,0]+=sig*(1-pan); mix[s:e,1]+=sig*(1+pan)
beat=60/66; bar=4*beat; e8=beat/2
prog=[('D2',['D3','A3','E4','F#4','A4','F#4','E4','A3'],['D4','F#4','A4','E5']),
      ('C#2',['A2','E3','A3','C#4','E4','C#4','A3','E3'],['C#4','E4','A4','B4']),
      ('B1',['B2','F#3','B3','D4','F#4','D4','B3','F#3'],['B3','D4','F#4','A4']),
      ('G1',['G2','D3','G3','B3','F#4','B3','G3','D3'],['G3','B3','D4','F#4']),
      ('D2',['D3','A3','E4','F#4','A4','F#4','E4','A3'],['D4','F#4','A4','E5'])]
for b,(root,arp,padn) in enumerate(prog):
    t0=0.15+b*bar; last=b==len(prog)-1
    add(piano(mi(root)+12,bar if not last else 3.0,0.33),t0,0.0)
    steps=8 if not last else 5
    for j in range(steps):
        v=0.17*(1.15 if j%4==0 else 1)*rng.uniform(0.9,1.05)
        add(piano(mi(arp[j]),e8*2.2,v),t0+j*e8+rng.uniform(0,0.012),pan=-0.3+0.6*(j/7))
    add(pad([mi(x) for x in padn],bar if not last else 3.5),t0,g=0.05 if b==0 else 0.07)
mel=[(1,0,'F#5',2),(1,2,'A5',1),(1,3,'F#5',1),(2,0,'E5',2),(2,2,'D5',2),(3,0,'B4',1.5),(3,1.5,'D5',1.5),(3,3,'E5',1),(4,0,'F#5',4)]
for b,bt,nm,d in mel: add(piano(mi(nm),d*beat,0.40),0.15+b*bar+bt*beat,pan=0.15)
# reverb
L=int(3.2*SR); tt=np.arange(L)/SR
ir=np.stack([rng.standard_normal(L)*np.exp(-tt*2.0) for _ in range(2)],1).astype(np.float32)
ir=ss.sosfilt(ss.butter(1,4500,'low',fs=SR,output='sos'),ir,axis=0); ir/=np.sqrt((ir**2).sum(0))*3.0
wet=np.stack([ss.fftconvolve(mix[:,c],ir[:,c])[:len(mix)] for c in range(2)],1)
out=mix*0.8+wet*0.55
out=ss.sosfilt(ss.butter(2,3800,'low',fs=SR,output='sos'),out,axis=0)   # felt / lo-fi warmth
out=ss.sosfilt(ss.butter(2,70,'high',fs=SR,output='sos'),out,axis=0)
# tape hiss + soft crackle
n=len(out); hiss=ss.sosfilt(ss.butter(2,[1500,9000],'band',fs=SR,output='sos'),rng.standard_normal((n,2)),axis=0)*0.0018
cr=np.zeros((n,2)); idx=rng.integers(0,n,int(TOTAL*6)); cr[idx,rng.integers(0,2,len(idx))]=rng.uniform(0.02,0.08,len(idx))
cr=ss.sosfilt(ss.butter(2,2500,'high',fs=SR,output='sos'),cr,axis=0)
out=out+hiss+cr*0.3
out=out[:int(TOTAL*SR)]
t=np.arange(len(out))/SR; env=np.minimum(1,t/0.3)*np.clip((TOTAL-t)/1.6,0,1)
out=(out*env[:,None]); out/=np.abs(out).max()*1.12
wf.write(sys.argv[1],SR,(out*32767).astype(np.int16))
