# Natural single-take read: generate the whole passage once, split at its own pauses, place each phrase on its card.
# usage: vo_human.py voice speed music.wav out.wav
import sys, numpy as np, soundfile as sf, scipy.signal as ss
from kokoro_onnx import Kokoro
D='/tmp/claude-0/-home-claude-lumerious-reels/df1628ef-e3d4-5b1e-a385-763babe5fc1d/scratchpad/kok/'
voice,speed,mus,out=sys.argv[1],float(sys.argv[2]),sys.argv[3],sys.argv[4]
k=Kokoro(D+'onnx/model.onnx',D+'voices.npz')
text="Remember when someone... waited by the radio for hours... just to record your favorite song... and drew a tiny heart on the label? Some people never say “you matter.” They just show it."
a,sr=k.create(text,voice=voice,speed=speed,lang='en-us')
a=ss.resample_poly(a,147,80); SR=44100
env=np.sqrt(ss.sosfilt(ss.butter(1,30,'low',fs=SR,output='sos'),a**2))
quiet=env<0.006
# find silent runs
runs=[];i=0;n=len(a)
while i<n:
    if quiet[i]:
        j=i
        while j<n and quiet[j]: j+=1
        runs.append((i,j)); i=j
    else: i+=1
inner=[r for r in runs if r[0]>0 and r[1]<n]
gaps=sorted(sorted(inner,key=lambda r:r[1]-r[0])[-5:])
print('gaps',[(round(s/SR,2),round((e-s)/SR,2)) for s,e in gaps])
cuts=[0]+[(s+e)//2 for s,e in gaps]+[n]
segs=[]
for s,e in zip(cuts[:-1],cuts[1:]):
    seg=a[s:e]; idx=np.where(np.abs(seg)>0.008)[0]; seg=seg[max(0,idx[0]-1500):idx[-1]+3000]; segs.append(seg)
B=0.9; card=[0,4*B,8*B,12*B,16*B]
starts=[0.55,card[1]+0.3,card[2]+0.3,card[3]+0.3,card[4]+0.4,None]
m,msr=sf.read(mus); vo=np.zeros(len(m)); rng=np.random.default_rng(5)
def breath(d=0.32,g=0.010):
    t=np.arange(int(d*SR))/SR; x=rng.standard_normal(len(t))
    x=ss.sosfilt(ss.butter(2,[600,2600],'band',fs=SR,output='sos'),x)
    return x*np.sin(np.pi*t/d)**2*g
prev=0
for i,(seg,st) in enumerate(zip(segs,starts)):
    st=st if st is not None else prev+0.42
    st+=rng.uniform(-0.04,0.04)
    if i in (0,1,4):   # natural inhale before a new thought
        b=breath(); bs=int((st-0.42)*SR); vo[bs:bs+len(b)]+=b
    s=int(st*SR); vo[s:s+len(seg)]+=seg[:len(vo)-s]; prev=st+len(seg)/SR
    print(i,round(st,2),round(prev,2))
# light, natural polish (no heavy compression): HPF, proximity warmth, gentle de-harsh, small room
vo=ss.sosfilt(ss.butter(2,80,'high',fs=SR,output='sos'),vo)
vo=vo+0.18*ss.sosfilt(ss.butter(2,[140,350],'band',fs=SR,output='sos'),vo)
vo=vo-0.25*ss.sosfilt(ss.butter(2,[5500,8500],'band',fs=SR,output='sos'),vo)
vo=ss.sosfilt(ss.butter(2,11000,'low',fs=SR,output='sos'),vo)
L=int(0.5*SR); tt=np.arange(L)/SR; ir=rng.standard_normal(L)*np.exp(-tt*14)
ir=ss.sosfilt(ss.butter(1,4000,'low',fs=SR,output='sos'),ir); ir/=np.sqrt((ir**2).sum())*7
vo=vo+ss.fftconvolve(vo,ir)[:len(vo)]
vo=vo/np.abs(vo).max()*0.6
# room tone (quiet mic noise) under the whole voice track
room=ss.sosfilt(ss.butter(1,[100,5000],'band',fs=SR,output='sos'),rng.standard_normal(len(vo)))*0.0012
vo=vo+room
venv=np.sqrt(ss.sosfilt(ss.butter(1,2.5,'low',fs=SR,output='sos'),vo**2)); duck=1-0.4*np.clip(venv/0.05,0,1)
mix=m*duck[:,None]*0.55+vo[:,None]
mix/=max(1,np.abs(mix).max()/0.95); sf.write(out,mix,SR)
