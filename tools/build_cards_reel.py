# Lumerious Story Cards renderer: 5 stills -> 19.8 s video with the locked music (no voice).
# Normally run through tools/build_story_reel.py. Usage: build_cards_reel.py spec_cards.json [out.mp4]
import json, sys, os, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
spec=json.load(open(sys.argv[1])); base=os.path.dirname(os.path.abspath(sys.argv[1]))
W,H,FPS=1080,1920,30; XF=0.6
REPO=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONT=os.path.join(REPO,'brand','fonts')
MUSIC=os.path.join(REPO,'brand','music','lumerious_cards_theme.wav')
OUT=sys.argv[2] if len(sys.argv)>2 else os.path.join(base,spec['out'])
def font(italic,wt,size):
    f=ImageFont.truetype(os.path.join(FONT,'Lora-Italic-Variable.ttf' if italic else 'Lora-Variable.ttf'),size)
    try: f.set_variation_by_axes([wt])
    except Exception: pass
    return f
F_SET=font(False,500,spec.get('size',68)); F_PAY=font(True,600,spec.get('pay_size',76)); F_SIG=font(False,500,26)
CREAM=(255,244,226); AMBER=(255,208,140)
cards=spec['cards']; starts=[];t=0
for c in cards: starts.append(t); t+=c['dur']
TOTAL=t
# sources: crop to 9:16 and upscale a bit for push-in headroom
srcs=[]
for c in cards:
    im=Image.open(os.path.join(base,c['image'])).convert('RGB'); w,h=im.size
    cw=int(h*9/16); x0=int((w-cw)*c.get('x',0.5)); im=im.crop((x0,0,x0+cw,h))
    srcs.append(im.resize((int(W*1.08),int(H*1.08)),Image.LANCZOS))
def text_layer(c):
    lay=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(lay)
    lines=c['lines']; step=spec.get('step',90); n=len(lines)
    y0=spec['y_center']-(n-1)*step/2
    for i,(txt,pay) in enumerate(lines):
        f=F_PAY if pay else F_SET; col=AMBER if pay else CREAM
        bb=d.textbbox((0,0),txt,font=f); tw=bb[2]-bb[0]
        d.text(((W-tw)/2-bb[0],y0+i*step),txt,font=f,fill=col+(240,),anchor='lm')
    if c.get('sig'):
        s='L U M E R I O U S'; bb=d.textbbox((0,0),s,font=F_SIG)
        d.text(((W-(bb[2]-bb[0]))/2,y0+(n-1)*step+70),s,font=F_SIG,fill=CREAM+(170,),anchor='lm')
    a=np.array(lay)
    glow=Image.fromarray(a).filter(ImageFilter.GaussianBlur(16)); g=np.array(glow).astype(np.float32)
    shadow=np.zeros_like(g); shadow[...,3]=np.clip(g[...,3]*1.6,0,255); shadow[...,:3]=(20,12,6)
    soft=np.array(Image.fromarray(a).filter(ImageFilter.GaussianBlur(0.7))).astype(np.float32)
    return shadow, soft
layers=[text_layer(c) for c in cards]
rng=np.random.default_rng(1)
P=46; px=rng.uniform(0,W,P); py=rng.uniform(0,H,P); pv=rng.uniform(6,22,P); pr=rng.uniform(1.5,4.5,P); pa=rng.uniform(0.25,0.7,P); ph=rng.uniform(0,6.28,P)
yy,xx=np.mgrid[0:H,0:W]; vig=1-0.32*np.clip(((xx-W/2)/(W*0.75))**2+((yy-H*0.55)/(H*0.7))**2,0,1)
vig=vig[...,None].astype(np.float32)
def frame_card(i,lt):
    c=cards[i]; d=c['dur']+XF; p=min(1,max(0,lt/d))
    z=1.0+0.055*p; im=srcs[i]; sw=int(W*z); sh=int(H*z)
    big=im.resize((sw,sh),Image.BILINEAR) if abs(sw-im.size[0])>1 else im
    cx=(sw-W)/2; cy=(sh-H)*c.get('fy',0.6)
    arr=np.asarray(big.crop((int(cx),int(cy),int(cx)+W,int(cy)+H))).astype(np.float32)
    # text alpha: fade in 0.25..0.95s, fade out with card
    ta=np.clip((lt-0.25)/0.7,0,1); ta=ta*ta*(3-2*ta); rise=(1-ta)*14
    sh_,so=layers[i]
    if ta>0:
        off=int(round(rise))
        s=np.roll(sh_,-off,0) if off else sh_; o=np.roll(so,-off,0) if off else so
        a=(s[...,3:]/255)*ta*0.55; arr=arr*(1-a)+s[...,:3]*a
        a=(o[...,3:]/255)*ta; arr=arr*(1-a)+o[...,:3]*a
    return arr
cmd=['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',MUSIC,
     '-map','0:v','-map','1:a','-c:v','libx264','-profile:v','high','-preset','veryfast','-crf','19','-maxrate','9M','-bufsize','18M','-pix_fmt','yuv420p',
     '-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',OUT]
pp=subprocess.Popen(cmd,stdin=subprocess.PIPE)
NF=int(TOTAL*FPS)
for f in range(NF):
    t=f/FPS
    i=max(k for k in range(len(cards)) if starts[k]<=t)
    arr=frame_card(i,t-starts[i])
    if i+1<len(cards) and t>starts[i+1]-XF:
        a=(t-(starts[i+1]-XF))/XF; a=a*a*(3-2*a)
        nxt=frame_card(i+1,t-starts[i+1])
        arr=arr*(1-a)+nxt*a
    if t<0.5: arr*=0.35+0.65*(t/0.5)
    # dust motes
    lay=np.zeros((H,W),np.float32)
    x=(px+12*np.sin(t*0.6+ph))%W; y=(py-pv*t)%H
    for k in range(P):
        r=pr[k]; x0,y0=int(x[k]),int(y[k]); R=int(r*3)
        ys=slice(max(0,y0-R),min(H,y0+R)); xs=slice(max(0,x0-R),min(W,x0+R))
        gy,gx=np.mgrid[ys,xs]; lay[ys,xs]+=pa[k]*np.exp(-((gx-x[k])**2+(gy-y[k])**2)/(2*r*r))*(0.6+0.4*np.sin(t*1.3+ph[k]))
    arr=arr+lay[...,None]*np.array([255,214,160],np.float32)*0.55
    arr=arr*vig
    arr+=rng.normal(0,5.5,(H//2,W//2,1)).repeat(2,0).repeat(2,1)
    if t>TOTAL-0.8: arr*=max(0.0,(TOTAL-t)/0.8)*0.6+0.4
    pp.stdin.write(np.clip(arr,0,255).astype(np.uint8).tobytes())
pp.stdin.close(); pp.wait()
cov=spec.get('cover_card',len(cards)-1); ct=starts[cov]+min(cards[cov]['dur']*0.6,2.0)
Image.fromarray(np.clip(frame_card(cov,ct-starts[cov])*vig,0,255).astype(np.uint8)).save(os.path.join(base,'cover_cards.png'))
print('total',TOTAL,'thumbnail_offset_ms',int(ct*1000))
