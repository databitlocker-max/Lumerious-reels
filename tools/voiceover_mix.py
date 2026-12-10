# usage: vo_mix.py voice speed music.wav out.wav
import sys, numpy as np, soundfile as sf, scipy.signal as ss
from kokoro_onnx import Kokoro
D='/tmp/claude-0/-home-claude-lumerious-reels/df1628ef-e3d4-5b1e-a385-763babe5fc1d/scratchpad/kok/'
voice,speed,mus,out=sys.argv[1],float(sys.argv[2]),sys.argv[3],sys.argv[4]
k=Kokoro(D+'onnx/model.onnx',D+'voices.npz')
B=0.9; card=[0,4*B,8*B,12*B,16*B]
plan=[(card[0]+0.5,"Remember when someone...",card[1]-0.1),
      (card[1]+0.35,"waited by the radio for hours,",card[2]-0.1),
      (card[2]+0.35,"just to record your favorite song,",card[3]-0.1),
      (card[3]+0.35,"and drew a tiny heart on the label?",card[4]-0.1),
      (card[4]+0.45,"Some people never say... you matter.",None),
      (None,"They just show it.",19.3)]
SR=44100
m,msr=sf.read(mus); assert msr==SR
vo=np.zeros(len(m)); prev_end=0
for t0,txt,limit in plan:
    sp=speed
    while True:
        a,sr=k.create(txt,voice=voice,speed=sp,lang='en-us')
        a=np.trim_zeros(a,'fb') if False else a
        idx=np.where(np.abs(a)>0.01)[0]; a=a[max(0,idx[0]-240):idx[-1]+2400]
        a=ss.resample_poly(a,147,80)   # 24k -> 44.1k
        start=t0 if t0 is not None else prev_end+0.55
        if limit is None or start+len(a)/SR<=limit or sp>1.15: break
        sp+=0.05
    s=int(start*SR); vo[s:s+len(a)]+=a[:len(vo)-s]; prev_end=start+len(a)/SR
    print(f'{txt!r} {start:.2f}-{prev_end:.2f} speed {sp:.2f}')
# voice polish: HPF, gentle warmth, soften highs, light compression, small room
vo=ss.sosfilt(ss.butter(2,90,'high',fs=SR,output='sos'),vo)
lowmid=ss.sosfilt(ss.butter(2,[150,400],'band',fs=SR,output='sos'),vo); vo=vo+0.25*lowmid
vo=ss.sosfilt(ss.butter(2,8500,'low',fs=SR,output='sos'),vo)
env=np.sqrt(ss.sosfilt(ss.butter(1,20,'low',fs=SR,output='sos'),vo**2))+1e-6; th=0.08
vo=vo*np.where(env>th,(th/env)**0.4,1)
rng=np.random.default_rng(3); L=int(0.9*SR); tt=np.arange(L)/SR
ir=rng.standard_normal(L)*np.exp(-tt*7); ir=ss.sosfilt(ss.butter(1,3000,'low',fs=SR,output='sos'),ir); ir/=np.sqrt((ir**2).sum())*5
vo=vo+ss.fftconvolve(vo,ir)[:len(vo)]
vo=vo/np.abs(vo).max()*0.6
# duck music under voice
venv=np.sqrt(ss.sosfilt(ss.butter(1,3,'low',fs=SR,output='sos'),vo**2)); duck=1-0.45*np.clip(venv/0.05,0,1)
mm=m*duck[:,None]*0.55
mix=mm+vo[:,None]
mix/=max(1,np.abs(mix).max()/0.95)
sf.write(out,mix,SR)
