import re, html, glob, os, sys, random, math, subprocess, datetime
from PIL import Image, ImageDraw, ImageFont, ImageFilter
T='/home/claude/web/web-seo/tarot/'
def parse(f):
    s=open(f,encoding='utf8').read()
    t=re.sub(r'<script.*?</script>|<style.*?</style>','',s,flags=re.S)
    t=html.unescape(re.sub(r'<[^>]+>','\n',t)); L=[x.strip() for x in t.split('\n') if x.strip()]
    i=[k for k,x in enumerate(L) if x.endswith('význam tarotovej karty') and ':' in x][0]
    name=L[i].split(':')[0]; kw=L[i+1].split('·')[-1].strip(); msg=L[i+2]
    rada=L[L.index('Rada karty')+1]; kod=L[L.index('Nový kód Code Shift:')+1].strip('„“" ')
    return dict(name=name,kw=kw,msg=msg,rada=rada,kod=kod)
CARDS=[]
for f in sorted(glob.glob(T+'*.html')):
    if '· Veľké arkány' in open(f,encoding='utf8').read() or 'Veľké arkány ·' in open(f,encoding='utf8').read():
        try: CARDS.append(parse(f))
        except Exception: pass
SIGNS=[('♈','BARANA'),('♉','BÝKA'),('♊','BLÍŽENCOV'),('♋','RAKA'),('♌','LEVA'),('♍','PANNU'),('♎','VÁHY'),('♏','ŠKORPIÓNA'),('♐','STRELCA'),('♑','KOZOROŽCA'),('♒','VODNÁRA'),('♓','RYBY')]
G=(31,58,44); CREAM=(246,240,228); NAVY=(27,36,66); GOLD=(201,162,94)
def F(path,size,var=None):
    f=ImageFont.truetype(path,size)
    if var:
        try: f.set_variation_by_name(var)
        except Exception: pass
    return f
MS='/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf'
LO='/usr/share/fonts/truetype/google-fonts/Lora-Variable.ttf'
SYM='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
def wrap(d,text,font,w):
    out=[];line=''
    for wd in text.split():
        t=(line+' '+wd).strip()
        if d.textlength(t,font=font)<=w: line=t
        else: out.append(line); line=wd
    out.append(line); return out
def ctext(d,y,text,font,fill,w=940,gap=1.25):
    for ln in wrap(d,text,font,w):
        d.text((540,y),ln,font=font,fill=fill,anchor='ma'); y+=int(font.size*gap)
    return y
def sun(d,cx,cy,r,col):
    d.ellipse((cx-r*.35,cy-r*.35,cx+r*.35,cy+r*.35),outline=col,width=5)
    d.ellipse((cx-r*.1,cy-r*.1,cx+r*.1,cy+r*.1),fill=col)
    for k in range(12):
        a=k*math.pi/6; d.line((cx+math.cos(a)*r*.5,cy+math.sin(a)*r*.5,cx+math.cos(a)*r,cy+math.sin(a)*r),fill=col,width=5)
CW,CH=520,820
def card_back():
    im=Image.new('RGBA',(CW,CH),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.rounded_rectangle((0,0,CW-1,CH-1),36,fill=NAVY); d.rounded_rectangle((22,22,CW-23,CH-23),24,outline=GOLD,width=4)
    sun(d,CW/2,CH/2,150,GOLD); return im
def card_face(c):
    im=Image.new('RGBA',(CW,CH),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.rounded_rectangle((0,0,CW-1,CH-1),36,fill=CREAM); d.rounded_rectangle((22,22,CW-23,CH-23),24,outline=GOLD,width=4)
    sun(d,CW/2,210,110,GOLD)
    y=380
    for ln in wrap(d,c['name'].upper(),F(LO,62,'Bold'),CW-80):
        d.text((CW/2,y),ln,font=F(LO,62,'Bold'),fill=NAVY,anchor='ma'); y+=74
    y+=20
    for ln in wrap(d,c['kw'],F(MS,34,'Medium'),CW-90):
        d.text((CW/2,y),ln,font=F(MS,34,'Medium'),fill=(120,95,55),anchor='ma'); y+=44
    d.text((CW/2,CH-90),'CODE SHIFT METHOD',font=F(MS,28,'Bold'),fill=G,anchor='ma')
    return im
def base(sym,sign,date):
    im=Image.new('RGB',(1080,1920),CREAM); d=ImageDraw.Draw(im)
    d.rectangle((0,0,1080,300),fill=G)
    d.text((540,50),'CODE SHIFT METHOD',font=F(MS,80,'Bold'),fill=(255,255,255),anchor='ma')
    d.text((540,160),'Vezmi si svoj život do vlastných rúk',font=F(MS,42,'Bold'),fill=(255,216,64),anchor='ma')
    d.text((540,222),'Miška Duit',font=F(MS,46,'Bold'),fill=(255,255,255),anchor='ma')
    d.text((540,340),f'Karta dňa · {date}',font=F(MS,44,'SemiBold'),fill=(120,95,55),anchor='ma')
    d.text((540,405),sym,font=F(SYM,110),fill=GOLD,anchor='ma')
    d.text((540,535),'pre '+sign,font=F(LO,96,'Bold'),fill=NAVY,anchor='ma')
    d.rectangle((0,1700,1080,1920),fill=G)
    d.text((540,1730),CTA,font=F(MS,54,'Bold'),fill=(255,255,255),anchor='ma')
    d.text((540,1805),'codeshiftmethod.com/vyklad.html',font=F(MS,48,'Bold'),fill=(255,216,64),anchor='ma')
    return im
CTA='Klikni na odkaz v popise ↓'
def build(idx,date,c,out,fps=30):
    sym,sign=SIGNS[idx]; bg=base(sym,sign,date); back=card_back(); face=card_face(c)
    tmp=f'/tmp/fr{idx}'; os.makedirs(tmp,exist_ok=True)
    msgpanel=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(msgpanel)
    d.rounded_rectangle((60,700,1020,1660),40,fill=(255,255,255,240))
    y=ctext(d,750,c['name'],F(LO,76,'Bold'),NAVY)
    y=ctext(d,y+20,c['msg'],F(MS,46,'Medium'),(40,40,40),w=860,gap=1.32)
    y=ctext(d,y+30,'Rada: '+c['rada'],F(MS,46,'Bold'),G,w=860)
    y=ctext(d,y+30,'Nový kód: „'+c['kod']+'“',F(LO,46,'Bold'),(150,110,50),w=860)
    cta=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(cta)
    d.rounded_rectangle((60,1450,1020,1660),40,fill=NAVY)
    d.text((540,1478),'Chceš vedieť viac?',font=F(MS,50,'Bold'),fill=(255,255,255),anchor='ma')
    d.text((540,1545),'Polož kartám svoju otázku.',font=F(MS,46,'Medium'),fill=(255,255,255),anchor='ma')
    d.text((540,1605),'Prvý výklad máš zadarmo',font=F(MS,46,'Bold'),fill=(255,216,64),anchor='ma')
    N=int(12*fps)
    for n in range(N):
        t=n/fps; fr=bg.copy()
        if t<3.4:
            if t<2.4: card=back; sx=1; bob=math.sin(t*4)*10
            else:
                p=(t-2.4)/1.0; card=back if p<.5 else face; sx=abs(math.cos(p*math.pi)); bob=0
            w=max(2,int(CW*sx)); cimg=card.resize((w,CH))
            fr.paste(cimg,(540-w//2,720+int(bob)),cimg)
        elif t<4.0:
            fr.paste(face,(540-CW//2,720),face)
            a=(t-3.4)/0.6; m=msgpanel.copy(); m.putalpha(m.getchannel('A').point(lambda v:int(v*a))); fr.paste(m,(0,0),m)
        else:
            fr.paste(msgpanel,(0,0),msgpanel)
            if t>=8.5:
                a=min(1,(t-8.5)/0.4); m=cta.copy(); m.putalpha(m.getchannel('A').point(lambda v:int(v*a))); fr.paste(m,(0,0),m)
        fr.save(f'{tmp}/{n:04d}.jpg',quality=90)
    subprocess.run(['ffmpeg','-v','error','-y','-framerate',str(fps),'-i',f'{tmp}/%04d.jpg','-i','/home/claude/out/bed.wav','-filter_complex','[1:a]volume=0.5,afade=t=out:st=10.5:d=1.5[a]','-map','0:v','-map','[a]','-t','12','-c:v','libx264','-preset','veryfast','-crf','21','-pix_fmt','yuv420p','-c:a','aac','-movflags','+faststart',out],check=True)
    subprocess.run(['rm','-rf',tmp])
if __name__=='__main__':
    day=datetime.date.fromisoformat(sys.argv[1]); which=[int(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 else range(12)
    plat=sys.argv[3] if len(sys.argv)>3 else 'fb'
    CTA={'fb':'Klikni na odkaz v popise ↓','tt':'Odkaz nájdeš v bio ↑','ig':'Ťukni na odkaz ↑'}[plat]
    rnd=random.Random(day.toordinal()); deck=rnd.sample(CARDS,12)
    ds=f'{day.day}. {day.month}.'
    os.makedirs(f'/home/claude/karty/{day}',exist_ok=True)
    for i in which:
        build(i,ds,deck[i],f'/home/claude/karty/{day}/{plat}_karta_dna_{SIGNS[i][1].lower()}.mp4'); print(SIGNS[i][1],deck[i]['name'])
