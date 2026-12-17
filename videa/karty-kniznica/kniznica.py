# Knižnica videí bez dátumu: karta dňa (12 znamení × 3 karty) + 3 formáty.
import sys, os, random, math, subprocess
src=open('gen.py',encoding='utf8').read().split("if __name__")[0]
exec(src)
CTA='Odkaz nájdeš v popise aj v bio'
OUT='/home/claude/kniznica'; os.makedirs(OUT,exist_ok=True)
_base=base
def base(sym,sign,date):
    im=_base(sym,sign,date); d=ImageDraw.Draw(im)
    d.rectangle((0,320,1080,400),fill=CREAM)
    d.text((540,340),'Karta dňa',font=F(MS,44,'SemiBold'),fill=(120,95,55),anchor='ma')
    return im
def enc(tmp,out,dur):
    subprocess.run(['ffmpeg','-v','error','-y','-framerate','30','-i',f'{tmp}/%04d.jpg','-i','/home/claude/out/bed.wav','-filter_complex',f'[1:a]volume=0.5,afade=t=out:st={dur-1.5}:d=1.5[a]','-map','0:v','-map','[a]','-t',str(dur),'-c:v','libx264','-preset','veryfast','-crf','21','-pix_fmt','yuv420p','-c:a','aac','-movflags','+faststart',out],check=True)
    subprocess.run(['rm','-rf',tmp])
def frame0():
    im=Image.new('RGB',(1080,1920),CREAM); d=ImageDraw.Draw(im)
    d.rectangle((0,0,1080,300),fill=G)
    d.text((540,50),'CODE SHIFT METHOD',font=F(MS,80,'Bold'),fill=(255,255,255),anchor='ma')
    d.text((540,160),'Vezmi si svoj život do vlastných rúk',font=F(MS,42,'Bold'),fill=(255,216,64),anchor='ma')
    d.text((540,222),'Miška Duit',font=F(MS,46,'Bold'),fill=(255,255,255),anchor='ma')
    d.rectangle((0,1700,1080,1920),fill=G)
    d.text((540,1730),CTA,font=F(MS,54,'Bold'),fill=(255,255,255),anchor='ma')
    d.text((540,1805),'codeshiftmethod.com/vyklad.html',font=F(MS,48,'Bold'),fill=(255,216,64),anchor='ma')
    return im
def title(im,lines,y=340,size=64,col=NAVY):
    d=ImageDraw.Draw(im)
    for ln in lines: y=ctext(d,y,ln,F(LO,size,'Bold'),col,w=980)+6
    return im
def slug(s):
    import unicodedata; return ''.join(c for c in unicodedata.normalize('NFKD',s.lower()) if c.isalnum() and ord(c)<128)
def karta_dna():
    rnd=random.Random(2026)
    for i,(sym,sign) in enumerate(SIGNS):
        for k,c in enumerate(rnd.sample(CARDS,3)):
            out=f'{OUT}/karta_{i:02d}_{slug(sign)}_{k+1}_{slug(c["name"])}.mp4'
            if not os.path.exists(out): build(i,'',c,out); print(out)
def zastav(v):
    rnd=random.Random(100+v); deck=rnd.sample(CARDS,12); bg=frame0()
    title(bg,['Povedz STOP','a zastav video.'],y=340,size=70); d=ImageDraw.Draw(bg)
    ctext(d,560,'Karta, na ktorej zastavíš, je tvoja.',F(MS,46,'Medium'),(60,60,60))
    faces=[card_face(c) for c in deck]; tmp=f'/tmp/z{v}'; os.makedirs(tmp,exist_ok=True)
    end=bg.copy(); d=ImageDraw.Draw(end); d.rounded_rectangle((60,760,1020,1500),40,fill=NAVY)
    ctext(d,860,'Ktorá ti padla?',F(LO,80,'Bold'),(255,255,255)); ctext(d,1010,'Napíš ju do komentára 👇'.replace(' 👇',''),F(MS,54,'Bold'),(255,216,64))
    ctext(d,1150,'Prvý výklad na tvoju otázku je zadarmo.',F(MS,44,'Medium'),(255,255,255),w=860)
    N=int(14*30)
    for n in range(N):
        t=n/30
        if t<11.6:
            fr=bg.copy(); f=faces[int(t/0.4)%12]; fr.paste(f,(540-CW//2,680),f)
        else: fr=end
        fr.save(f'{tmp}/{n:04d}.jpg',quality=90)
    enc(tmp,f'{OUT}/format_zastav_{v}.mp4',14)
def jeden_z_dvoch(v):
    rnd=random.Random(200+v); a,b=rnd.sample(CARDS,2); bg=frame0(); title(bg,['Ľavá alebo pravá?'],y=350,size=76)
    d=ImageDraw.Draw(bg); ctext(d,470,'Vyber si skôr, ako sa otočia.',F(MS,46,'Medium'),(60,60,60))
    back=card_back(); fa,fb=card_face(a),card_face(b); s=0.82; W,H=int(CW*s),int(CH*s)
    back,fa,fb=[x.resize((W,H)) for x in (back,fa,fb)]
    def panel(c):
        im=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(im); d.rounded_rectangle((60,620,1020,1660),40,fill=(255,255,255,245))
        y=ctext(d,670,c['name'],F(LO,74,'Bold'),NAVY); y=ctext(d,y+16,c['msg'],F(MS,44,'Medium'),(40,40,40),w=860,gap=1.3)
        y=ctext(d,y+24,'Rada: '+c['rada'],F(MS,44,'Bold'),G,w=860); ctext(d,y+24,'Nový kód: „'+c['kod']+'“',F(LO,44,'Bold'),(150,110,50),w=860); return im
    pa,pb=panel(a),panel(b); tmp=f'/tmp/j{v}'; os.makedirs(tmp,exist_ok=True)
    # 0-3.5 rub, 3.5-4.5 otočenie, 4.5-6 obe, 6-11 ľavá, 11-16 pravá, 16-18 výzva
    end=bg.copy(); d=ImageDraw.Draw(end); d.rounded_rectangle((60,700,1020,1400),40,fill=NAVY)
    ctext(d,800,'Ktorá karta je tvoja?',F(LO,72,'Bold'),(255,255,255)); ctext(d,950,'Napíš do komentára ĽAVÁ alebo PRAVÁ',F(MS,48,'Bold'),(255,216,64),w=860)
    for n in range(18*30):
        t=n/30; fr=bg.copy()
        if t<4.5:
            p=0 if t<3.5 else (t-3.5); sx=abs(math.cos(p*math.pi)) if t>=3.5 else 1
            for x,f in ((300,fa),(780,fb)):
                c=back if (t<3.5 or p<.5) else f; w=max(2,int(W*sx)); ci=c.resize((w,H)); fr.paste(ci,(x-w//2,640),ci)
        elif t<6:
            for x,f in ((300,fa),(780,fb)): fr.paste(f,(x-W//2,640),f)
        elif t<11: fr.paste(pa,(0,0),pa); ImageDraw.Draw(fr).text((540,560),'ĽAVÁ',font=F(MS,52,'Bold'),fill=(150,110,50),anchor='ma')
        elif t<16: fr.paste(pb,(0,0),pb); ImageDraw.Draw(fr).text((540,560),'PRAVÁ',font=F(MS,52,'Bold'),fill=(150,110,50),anchor='ma')
        else: fr=end
        fr.save(f'{tmp}/{n:04d}.jpg',quality=90)
    enc(tmp,f'{OUT}/format_1z2_{v}.mp4',18)
def stary_novy(v):
    rnd=random.Random(300+v); cs=rnd.sample(CARDS,3); bg=frame0(); title(bg,['Vyber si 1, 2 alebo 3'],y=350,size=74)
    d=ImageDraw.Draw(bg); ctext(d,470,'Čaká ťa nový kód na dnešný deň.',F(MS,46,'Medium'),(60,60,60))
    back=card_back(); s=0.56; W,H=int(CW*s),int(CH*s); bk=back.resize((W,H))
    sel=bg.copy(); d=ImageDraw.Draw(sel)
    for i,x in enumerate((200,540,880)):
        sel.paste(bk,(x-W//2,700),bk); d.text((x,700+H+30),str(i+1),font=F(LO,90,'Bold'),fill=NAVY,anchor='ma')
    def panel(i,c):
        im=bg.copy(); d=ImageDraw.Draw(im); d.rounded_rectangle((60,620,1020,1660),40,fill=(255,255,255))
        d.text((540,660),f'Číslo {i+1}: {c["name"]}',font=F(LO,62,'Bold'),fill=NAVY,anchor='ma')
        ctext(d,780,'Rada karty:',F(MS,40,'SemiBold'),(120,95,55)); ctext(d,840,c['rada'],F(MS,46,'Medium'),(40,40,40),w=860)
        ctext(d,1080,'Nový kód Code Shift:',F(MS,44,'Bold'),G); ctext(d,1150,'„'+c['kod']+'“',F(LO,56,'Bold'),(150,110,50),w=860,gap=1.3); return im
    P=[panel(i,c) for i,c in enumerate(cs)]
    end=bg.copy(); d=ImageDraw.Draw(end); d.rounded_rectangle((60,700,1020,1400),40,fill=NAVY)
    ctext(d,800,'Ktoré číslo je tvoje?',F(LO,66,'Bold'),(255,255,255),w=900); ctext(d,960,'Napíš ho do komentára',F(MS,50,'Bold'),(255,216,64))
    tmp=f'/tmp/s{v}'; os.makedirs(tmp,exist_ok=True)
    for n in range(20*30):
        t=n/30
        fr=sel if t<4 else P[0] if t<9 else P[1] if t<14 else P[2] if t<19 else end
        fr.save(f'{tmp}/{n:04d}.jpg',quality=90)
    enc(tmp,f'{OUT}/format_novykod_{v}.mp4',20)
if __name__=='__main__':
    what=sys.argv[1]
    if what=='karty': karta_dna()
    else:
        f={'zastav':zastav,'1z2':jeden_z_dvoch,'novy':stary_novy}[what]
        for v in map(int,sys.argv[2].split(',')):
            f(v); print(what,v)
