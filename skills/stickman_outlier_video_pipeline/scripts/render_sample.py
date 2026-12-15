#!/usr/bin/env python3
import math, os, subprocess, wave, struct
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W,H,FPS,DUR=720,1280,30,12
OUT=os.environ.get("OUT", str(Path.cwd() / "sample-12s.mp4"))
WAV=str(Path(OUT).with_name("sample-12s-audio.wav"))
Path(OUT).parent.mkdir(parents=True, exist_ok=True)
FONT="/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
INK=(28,30,38); PAPER=(250,246,235); RED=(235,87,87); TEAL=(0,166,166); YEL=(255,193,7); BLUE=(64,110,230); PINK=(255,120,170)

def font(s): return ImageFont.truetype(FONT,max(10,int(s)),index=2)
def clamp(x,a=0,b=1): return max(a,min(b,x))
def seg(t,a,b): return clamp((t-a)/(b-a))
def ease(x): x=clamp(x); return 1-(1-x)**3
def back(x):
    x=clamp(x); c=1.70158; return 1+(c+1)*(x-1)**3+c*(x-1)**2
def lerp(a,b,x): return a+(b-a)*x
def pt_lerp(p,q,x): return (lerp(p[0],q[0],x),lerp(p[1],q[1],x))

def text_center(d,xy,s,f,fill=INK,stroke=0,stroke_fill=(255,255,255)):
    d.text(xy,s,font=f,fill=fill,anchor="mm",stroke_width=stroke,stroke_fill=stroke_fill)

def rounded(d,box,r,fill=None,outline=None,width=1):
    d.rounded_rectangle(box,radius=r,fill=fill,outline=outline,width=width)

def limb(d,p,q,w=13,color=INK):
    d.line([p,q],fill=color,width=w)
    for x,y in (p,q): d.ellipse([x-w/2,y-w/2,x+w/2,y+w/2],fill=color)

def stickman(d,t,cx,ground,scale=1.0,pose="idle"):
    # living: breathing bob + slight sway, never fully still
    breathe=math.sin(t*2.2)*4*scale
    sway=math.sin(t*1.4)*3*scale
    hip=(cx+sway,ground-190*scale+breathe)
    shoulder=(cx+sway*1.4,ground-300*scale+breathe)
    head_r=52*scale
    head=(shoulder[0],shoulder[1]-head_r-8*scale)
    # legs by pose
    if pose=="walk":
        ph=t*9
        footL=(cx+math.sin(ph)*62*scale,ground-abs(math.cos(ph))*26*scale)
        footR=(cx+math.sin(ph+math.pi)*62*scale,ground-abs(math.cos(ph+math.pi))*26*scale)
        kneeL=pt_lerp(hip,footL,.52); kneeL=(kneeL[0]+18*scale,kneeL[1])
        kneeR=pt_lerp(hip,footR,.52); kneeR=(kneeR[0]+18*scale,kneeR[1])
        handL=(shoulder[0]+math.sin(ph+math.pi)*58*scale,shoulder[1]+105*scale)
        handR=(shoulder[0]+math.sin(ph)*58*scale,shoulder[1]+105*scale)
        elbowL=pt_lerp(shoulder,handL,.5); elbowR=pt_lerp(shoulder,handR,.5)
    elif pose=="point":
        footL=(cx-58*scale,ground); footR=(cx+66*scale,ground)
        kneeL=pt_lerp(hip,footL,.55); kneeR=pt_lerp(hip,footR,.55)
        # pointing arm with small living tremor / emphasis bounce
        bounce=abs(math.sin(t*5))*8*scale
        handR=(shoulder[0]+150*scale,shoulder[1]-62*scale-bounce)
        elbowR=pt_lerp(shoulder,handR,.5)
        handL=(shoulder[0]-72*scale,shoulder[1]+102*scale+math.sin(t*2.2)*5*scale)
        elbowL=pt_lerp(shoulder,handL,.5)
    elif pose=="think":
        footL=(cx-55*scale,ground); footR=(cx+60*scale,ground)
        kneeL=pt_lerp(hip,footL,.55); kneeR=pt_lerp(hip,footR,.55)
        handR=(head[0]+34*scale,head[1]+42*scale)  # hand to chin
        elbowR=(shoulder[0]+82*scale,shoulder[1]+72*scale)
        handL=(shoulder[0]-38*scale,shoulder[1]+92*scale)
        elbowL=(shoulder[0]-78*scale,shoulder[1]+55*scale)
    elif pose=="wave":
        footL=(cx-58*scale,ground); footR=(cx+62*scale,ground)
        kneeL=pt_lerp(hip,footL,.55); kneeR=pt_lerp(hip,footR,.55)
        wav=math.sin(t*10)*34*scale
        handR=(shoulder[0]+118*scale+wav,shoulder[1]-128*scale)
        elbowR=(shoulder[0]+82*scale,shoulder[1]-58*scale)
        handL=(shoulder[0]-76*scale,shoulder[1]+98*scale+math.sin(t*2.2)*5*scale)
        elbowL=pt_lerp(shoulder,handL,.5)
    else:
        footL=(cx-56*scale,ground); footR=(cx+60*scale,ground)
        kneeL=pt_lerp(hip,footL,.55); kneeR=pt_lerp(hip,footR,.55)
        handL=(shoulder[0]-74*scale,shoulder[1]+104*scale+math.sin(t*2.2)*6*scale)
        handR=(shoulder[0]+76*scale,shoulder[1]+104*scale+math.cos(t*2.2)*6*scale)
        elbowL=pt_lerp(shoulder,handL,.5); elbowR=pt_lerp(shoulder,handR,.5)
    w=max(8,int(14*scale))
    limb(d,hip,kneeL,w); limb(d,kneeL,footL,w)
    limb(d,hip,kneeR,w); limb(d,kneeR,footR,w)
    limb(d,hip,shoulder,w+2)
    limb(d,shoulder,elbowL,w); limb(d,elbowL,handL,w)
    limb(d,shoulder,elbowR,w); limb(d,elbowR,handR,w)
    # head
    d.ellipse([head[0]-head_r,head[1]-head_r,head[0]+head_r,head[1]+head_r],fill=(255,255,255),outline=INK,width=w)
    # blink: closed for 0.12s every ~2.8s
    blink=(t%2.8)>2.68
    for dx in (-18,18):
        ex,ey=head[0]+dx*scale,head[1]-6*scale
        if blink: d.line([(ex-9*scale,ey),(ex+9*scale,ey)],fill=INK,width=max(4,int(6*scale)))
        else: d.ellipse([ex-6*scale,ey-8*scale,ex+6*scale,ey+8*scale],fill=INK)
    # mouth: smile arc, opens a bit when pointing
    mo=10*scale if pose=="point" else 4*scale
    d.arc([head[0]-20*scale,head[1]+2*scale,head[0]+20*scale,head[1]+30*scale+mo],15,165,fill=INK,width=max(4,int(6*scale)))
    # red cap dot = locked identity marker
    d.ellipse([head[0]-13*scale,head[1]-head_r-10*scale,head[0]+13*scale,head[1]-head_r+16*scale],fill=RED)
    return head

def background(d,t):
    d.rectangle([0,0,W,H],fill=PAPER)
    # moving dot grid (parallax, world alive)
    off=int(t*14)%56
    for x in range(-56,W+56,56):
        for y in range(40,H,56):
            d.ellipse([x+off-3,y-3,x+off+3,y+3],fill=(226,218,196))
    # drifting shapes
    for i,(col,r,sp,y0) in enumerate([(YEL,30,22,760),(TEAL,20,34,880),(PINK,18,28,1050),(BLUE,24,18,650)]):
        x=((i*230+t*sp)%(W+160))-80
        y=y0+math.sin(t*1.3+i)*14
        d.ellipse([x-r,y-r,x+r,y+r],fill=col)
    # sun with rotating rays top-right
    sx,sy=628,128
    for k in range(8):
        a=t*.5+k*math.pi/4
        d.line([(sx+math.cos(a)*52,sy+math.sin(a)*52),(sx+math.cos(a)*72,sy+math.sin(a)*72)],fill=YEL,width=9)
    d.ellipse([sx-44,sy-44,sx+44,sy+44],fill=YEL,outline=INK,width=6)
    # floor
    d.line([(36,1046),(684,1046)],fill=INK,width=7)
    for x in range(60,690,64):
        d.line([(x,1062),(x-18,1084)],fill=(190,180,155),width=5)
    # plant swaying bottom-left
    bx,by=92,1046
    sway=math.sin(t*1.8)*10
    d.line([(bx,by),(bx+sway,by-118)],fill=(42,140,80),width=9)
    for i in range(5):
        yy=by-34-i*20; s=1 if i%2==0 else -1
        lx=bx+sway*(i/5)+s*40; ly=yy-16+math.sin(t*2+i)*5
        d.ellipse([min(bx,lx),ly-13,max(bx,lx),ly+13],fill=(72,180,105))
    rounded(d,[58,1002,126,1048],8,fill=RED,outline=INK,width=5)
    # mug with steam (prop alive) bottom-right
    mx,my=612,1000
    rounded(d,[mx,my,mx+58,my+46],9,fill=(255,255,255),outline=INK,width=6)
    d.arc([mx+44,my+6,mx+82,my+42],-80,80,fill=INK,width=6)
    for i in range(2):
        ph=t*2.4+i*1.7
        pts=[(mx+16+i*24+math.sin(ph+j*.9)*7,my-8-j*13) for j in range(4)]
        d.line(pts,fill=(170,180,190),width=5)

def caption(d,t,words,start,per=0.34,y=1152):
    # word-by-word sticker caption
    shown=[w for i,w in enumerate(words) if t>=start+i*per]
    if not shown: return
    f=font(44)
    widths=[d.textlength(w,font=f)+26 for w in shown]
    total=sum(widths)+12*(len(shown)-1)
    x=(W-total)/2
    for i,w in enumerate(shown):
        age=t-(start+i*per); s=back(seg(age,0,.22))
        ww=widths[i]; hh=72*s
        col=[INK,RED,TEAL,BLUE][i%4]
        rounded(d,[x,y-hh/2,x+ww,y+hh/2],16,fill=col)
        if s>.55: text_center(d,(x+ww/2,y),w,f,fill=(255,255,255))
        x+=ww+12

def frame(t):
    img=Image.new("RGB",(W,H),PAPER); d=ImageDraw.Draw(img)
    background(d,t)
    if t<3.2:
        # kinetic title
        p1=back(seg(t,.15,.75)); p2=back(seg(t,.65,1.25)); p3=back(seg(t,1.15,1.75))
        if p1>0:
            s=int(96*p1); text_center(d,(W/2,238),"棒人間",font(max(10,s)),fill=INK)
        if p2>0:
            text_center(d,(W/2,348),"×",font(int(64*p2)),fill=RED)
            text_center(d,(W/2,452),"モーション",font(int(88*p2)),fill=TEAL)
        if p3>0:
            rounded(d,[150,528,570,600],36,fill=YEL,outline=INK,width=6)
            text_center(d,(W/2,565),"生きてる世界",font(46),fill=INK)
        # stickman walks in, then idle-breathes
        walk=seg(t,.2,2.0); cx=lerp(-90,360,ease(walk))
        pose="walk" if t<2.0 else "idle"
        stickman(d,t,cx,1046,1.0,pose)
        caption(d,t,["止まらない","棒人間"],1.9)
    elif t<7.0:
        lt=t-3.2
        text_center(d,(W/2,170),"数字も、動く。",font(66),fill=INK)
        # underline draws itself
        uw=ease(seg(lt,.2,.9))*430
        d.line([(145,224),(145+uw,224)],fill=RED,width=12)
        stickman(d,t,196,1046,.92,"point")
        # bar chart grows with counting numbers
        base=900; vals=[.42,.68,1.0]; cols=[BLUE,TEAL,RED]; labels=["前","今","次"]
        for i,v in enumerate(vals):
            gp=ease(seg(lt,.5+i*.45,1.5+i*.45))
            bh=430*v*gp; x=356+i*112
            rounded(d,[x,base-bh,x+78,base],14,fill=cols[i],outline=INK,width=5)
            if gp>0:
                text_center(d,(x+39,base-bh-42),str(int(v*100*gp)),font(44),fill=INK)
            text_center(d,(x+39,base+44),labels[i],font(40),fill=INK)
        d.line([(330,base),(676,base)],fill=INK,width=7)
        # arrow sweeps up
        ap=ease(seg(lt,1.8,2.8))
        if ap>0:
            x1,y1=356,base-430*.42-90; x2,y2=lerp(x1,650,ap),lerp(y1,base-520,ap)
            d.line([(x1,y1),(x2,y2)],fill=INK,width=9)
            d.polygon([(x2,y2),(x2-30,y2+4),(x2-8,y2+28)],fill=INK)
        caption(d,t,["文字も","グラフも","動く"],4.6)
    elif t<10.0:
        lt=t-7.0
        text_center(d,(W/2,176),"考えてる間も",font(64),fill=INK)
        text_center(d,(W/2,262),"止まらない。",font(64),fill=RED)
        stickman(d,t,300,1046,1.0,"think")
        # thought bubbles grow one by one, last one pulses (alive)
        for i,(bx,by,r) in enumerate([(438,560,20),(486,486,30),(552,392,64)]):
            gp=back(seg(lt,.5+i*.55,1.1+i*.55))
            if gp<=0: continue
            rr=r*gp*(1+ (math.sin(t*3)*.04 if i==2 else 0))
            d.ellipse([bx-rr,by-rr,bx+rr,by+rr],fill=(255,255,255),outline=INK,width=6)
            if i==2 and gp>.7:
                text_center(d,(bx,by-8),"…",font(64),fill=TEAL)
                # tiny clock hands moving inside bubble edge
                a=t*2.2
                d.line([(bx,by+34),(bx+math.cos(a)*20,by+34+math.sin(a)*20)],fill=INK,width=5)
        caption(d,t,["呼吸","まばたき","背景"],8.2)
    else:
        lt=t-10.0
        # three badges converge
        items=[("棒人間",INK,(255,255,255),128),("モーション",TEAL,(255,255,255),360),("生きてる",YEL,INK,592)]
        for i,(s,col,fg,x) in enumerate(items):
            gp=back(seg(lt,i*.28,.75+i*.28))
            if gp<=0: continue
            y=300+math.sin(t*2.4+i*1.3)*9  # badges float, alive
            ww=204*gp; hh=92*gp
            rounded(d,[x-ww/2,y-hh/2,x+ww/2,y+hh/2],24,fill=col,outline=INK,width=6)
            if gp>.6: text_center(d,(x,y),s,font(38),fill=fg)
            if i<2 and gp>.8: text_center(d,((x+items[i+1][3])/2,y-78),"＋",font(44),fill=RED)
        gp=back(seg(lt,.9,1.5))
        if gp>0:
            text_center(d,(W/2,478),"この組み合わせ",font(int(72*gp)),fill=INK)
        stickman(d,t,360,1046,1.05,"wave")
        caption(d,t,["これで","いこう"],10.9)
    return img

def make_audio():
    sr=44100; n=int(sr*DUR); t=np.arange(n)/sr
    audio=np.zeros(n)
    # soft pad chords changing every 3s
    chords=[[261.6,329.6,392.0],[220.0,261.6,329.6],[174.6,220.0,261.6],[196.0,246.9,293.7]]
    for i,ch in enumerate(chords):
        m=(t>=i*3)&(t<(i+1)*3)
        env=np.sin(np.pi*(t[m]-i*3)/3)**1.5
        for f in ch: audio[m]+=0.045*np.sin(2*np.pi*f*t[m])*env
    # gentle room tone / living ambience: filtered noise swell
    rng=np.random.default_rng(7); noise=rng.normal(0,1,n)
    kernel=np.ones(400)/400; amb=np.convolve(noise,kernel,mode="same")
    audio+=amb*0.25*(0.6+0.4*np.sin(2*np.pi*0.13*t))
    # pops on caption / badge beats
    for bt in [0.4,1.0,1.6,2.2,3.7,4.4,5.1,5.8,7.6,8.3,9.0,10.2,10.6,11.0,11.4]:
        idx=int(bt*sr); L=int(.14*sr)
        tt=np.arange(L)/sr
        tone=np.sin(2*np.pi*(520+bt*30)*tt)*np.exp(-tt*22)*0.16
        audio[idx:idx+L]+=tone
    audio=np.clip(audio,-0.92,0.92)
    with wave.open(WAV,"wb") as wf:
        wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(sr)
        wf.writeframes(struct.pack("<%dh"%n,*(audio*32767).astype(np.int16)))

make_audio()
cmd=["ffmpeg","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),
     "-i","-","-i",WAV,"-c:v","libx264","-pix_fmt","yuv420p","-crf","19","-preset","medium",
     "-c:a","aac","-b:a","128k","-shortest",OUT]
proc=subprocess.Popen(cmd,stdin=subprocess.PIPE,stderr=subprocess.DEVNULL)
for i in range(FPS*DUR):
    proc.stdin.write(frame(i/FPS).tobytes())
proc.stdin.close(); proc.wait()
print("done",OUT,proc.returncode)
