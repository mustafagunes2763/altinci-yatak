# -*- coding: utf-8 -*-
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import json,random,math
F='/home/claude/work/fonts/'; I='/usr/share/fonts/opentype/inter/Inter-'
def f(n,s):
    p={'b':I+'Bold.otf','x':I+'ExtraBold.otf','m':I+'Medium.otf','r':I+'Regular.otf','c':F+'BarlowC-B.ttf','cm':F+'BarlowC-M.ttf','cs':F+'BarlowC-SB.ttf','h':F+'Caveat.ttf','k':F+'Kalam.ttf','p':F+'PatrickHand.ttf'}[n]; return ImageFont.truetype(p,s)
S={}; random.seed(4)
def new(n,w,h,bg='white'): im=Image.new('RGB',(w,h),bg); S[n]=im; return im,ImageDraw.Draw(im)
def ct(d,x,y,t,fo,fill='black',an='mm'): d.text((x,y),t,font=fo,fill=fill,anchor=an)
def wrap(d,t,fo,w):
    out=[];l=''
    for k in t.split():
        if d.textlength(l+' '+k,font=fo)>w and l: out.append(l); l=k
        else: l=(l+' '+k).strip()
    return out+[l]
# room plates
for n in range(401,415):
    im,d=new(f'no{n}',128,96,'#1d3f63'); d.rectangle((4,4,123,91),outline='#c9d6e2',width=2); ct(d,64,50,str(n),f('c',62),'white')
def plate(n,t,w=384,h=80,bg='#1d3f63',fg='white',s=46):
    im,d=new(n,w,h,bg); d.rectangle((4,4,w-5,h-5),outline=fg,width=2); ct(d,w/2,h/2+1,t,f('c',s),fg)
plate('mudur','YURT MÜDÜRÜ');plate('yemekhane','YEMEKHANE',384,80);plate('danisma','DANIŞMA',420,90,s=60);plate('etut','ETÜT SALONU');plate('lavabo','LAVABO – DUŞ');plate('camasir','ÇAMAŞIRHANE');plate('merdiven','MERDİVEN',256,72,'#1b6b3a',s=42);plate('asansor','ASANSÖR',256,72,s=42);plate('idare','İDARE',256,72)
plate('kat4','4. KAT',256,110,s=80);plate('yangin','YANGIN DOLABI',300,80,'#b3211b',s=42)
# exit sign
im,d=new('cikis',384,160,'#0b7a3b'); 
def man(d,x,y,s,c='white'):
    d.ellipse((x+16*s,y,x+26*s,y+10*s),fill=c); d.line((x+18*s,y+13*s,x+12*s,y+28*s),fill=c,width=int(7*s)); d.line((x+12*s,y+28*s,x+24*s,y+36*s),fill=c,width=int(5*s)); d.line((x+24*s,y+36*s,x+21*s,y+48*s),fill=c,width=int(5*s)); d.line((x+12*s,y+28*s,x+6*s,y+38*s),fill=c,width=int(5*s)); d.line((x+6*s,y+38*s,x-5*s,y+38*s),fill=c,width=int(5*s)); d.line((x+18*s,y+15*s,x+30*s,y+20*s),fill=c,width=int(4*s)); d.line((x+17*s,y+15*s,x+5*s,y+20*s),fill=c,width=int(4*s))
man(d,40,20,2.3); d.polygon([(330,80),(280,45),(280,68),(190,68),(190,92),(280,92),(280,115)],fill='white')
# locker names
for n,t in(('d_baran','BARAN'),('d_kerem','KEREM 🙂'),('d_selim','SELİM'),('d_yusuf','Yusuf')):
    im,d=new(n,200,64,'#f4f1e6'); ct(d,100,32,t.replace(' 🙂',' :)'),f('p',40),'#22304a')
im,d=new('d_onur',200,64,'#e9dfb8'); ct(d,100,32,'ONUR',f('p',46),'#1a1a1a'); d.line((0,3,200,1),fill='#d6c98f',width=3)
# notices
def notice(n,title,body,w=300,h=420,bg='#fbfbf8',tc='#b01818',bs=21,ts=34,foot='Yurt Müdürlüğü'):
    im,d=new(n,w,h,bg); y=26
    for l in wrap(d,title,f('x',ts),w-36): ct(d,w/2,y+ts/2,l,f('x',ts),tc); y+=ts+5
    y+=12
    for para in body.split('\n'):
        for l in wrap(d,para,f('m',bs),w-44): d.text((22,y),l,font=f('m',bs),fill='#222'); y+=bs+7
        y+=8
    if foot: ct(d,w-22,h-22,foot,f('b',17),'#333','rs')
notice('n_kettle','KETTLE VE ELEKTRİKLİ ISITICI YASAKTIR','Odalarda ısıtıcı, kettle, tost makinesi bulundurmak yasaktır. Tespit edilen cihazlara tutanakla el konulur.')
notice('n_saat','YURDA SON GİRİŞ 23.00','Saat 23.00’ten sonra girişler geç giriş olarak kaydedilir. İzin almadan yurt dışında kalan öğrenci hakkında işlem yapılır.\nSabah çıkış: 06.00')
notice('n_su','SICAK SU SAATLERİ','Sabah 06.30 – 08.30\nAkşam 18.00 – 23.00\nTesisat arızası nedeniyle C Blok’ta sıcak su verilememektedir.',tc='#1d3f63')
notice('n_mac','4. KAT HALI SAHA','Cumartesi 21.00\n412 – 407\nKaleci aranıyor!!!\nKerem’e yazın',bg='#fff3a8',tc='#111',foot='',h=300)
notice('n_kayip','KAYIP','Siyah kablosuz kulaklık. Etüt salonunda unuttum. Bulan insanlık namına 409’a bıraksın.',bg='#eaf3ff',tc='#111',foot='Teşekkürler',h=300)
notice('n_ders','ÖZEL DERS','Matematik – Fizik\nİlk ders ücretsiz\n4. sınıf Elektrik-Elektronik\nBaran, oda 412',bg='#ffffff',tc='#0e6b52',foot='',h=300)
notice('n_etut','ETÜT SALONU','Final haftasında 24 saat açıktır. Lütfen sessiz olalım.',tc='#1d3f63',h=260)
# evacuation plan
im,d=new('tahliye',420,300,'#fcfcfa'); d.rectangle((0,0,420,44),fill='#0b7a3b'); ct(d,210,23,'ACİL DURUM TAHLİYE PLANI – 4. KAT',f('b',19),'white')
for i in range(7):
    d.rectangle((40+i*48,70,86+i*48,130),outline='#333',width=2); d.rectangle((40+i*48,175,86+i*48,235),outline='#333',width=2)
d.line((50,152,370,152),fill='#0b7a3b',width=6); d.polygon([(390,152),(368,140),(368,164)],fill='#0b7a3b'); d.ellipse((238,196,250,208),fill='#c01818'); ct(d,210,262,'● Bulunduğunuz yer     → Kaçış yolu',f('m',15),'#222')
# elevator labels
def etiket(n,c,t1,t2):
    im,d=new(n,300,220,c); d.rectangle((8,8,291,211),outline='white',width=3); ct(d,150,40,'ASANSÖR PERİYODİK KONTROL',f('b',17),'white'); ct(d,150,98,t1,f('x',37),'white'); ct(d,150,142,t2,f('m',17),'white'); ct(d,150,180,'Kontrol: 09.2026   Sonraki: 09.2027',f('m',15),'white')
etiket('et_mavi','#1c62b8','MAVİ','HAFİF KUSURLU'); etiket('et_kirmizi','#c4161c','KIRMIZI','GÜVENSİZ – KULLANILAMAZ')
im,d=new('kapasite',300,150,'#d5d8da'); ct(d,150,36,'BEYAN YÜKÜ',f('b',22),'#222'); ct(d,150,82,'630 kg – 8 kişi',f('x',36),'#111'); ct(d,150,126,'Yangın anında asansörü kullanmayınız',f('m',14),'#8a1414')
im,d=new('bakimform',300,420,'#fafaf4'); ct(d,150,26,'ASANSÖR AYLIK BAKIM FORMU',f('b',18),'#111')
for i,m in enumerate(['Eylül','Ekim','Kasım','Aralık','Ocak','Şubat']):
    y=58+i*52; d.rectangle((14,y,286,y+52),outline='#555'); d.text((22,y+16),m,font=f('m',18),fill='#222'); d.line((96,y,96,y+52),fill='#555'); d.line((190,y,190,y+52),fill='#555')
    if i<5: d.text((104,y+14),'Kontrol OK',font=f('k',17),fill='#1a3a9a'); 
    if i<5: d.line([(200+k*4,y+28+12*math.sin(k*1.1)*math.exp(-k*.05)) for k in range(20)],fill='#1a3a9a',width=2)
ct(d,150,395,'Serhat Asansör Bakım Ltd.',f('m',15),'#444')
im,d=new('kullanimdisi',420,300,'#ffffff'); d.rectangle((0,0,419,299),outline='#c01818',width=14); ct(d,210,92,'BİNMEYİN',f('x',68),'#c01818'); 
for i,l in enumerate(['Fren tutmuyor. Bu bir şaka değil.','Merdiveni kullanın.  – 412']): ct(d,210,170+i*50,l,f('k',26),'#111')
# elevator button panel
im,d=new('buton',256,640,'#9a9ea2')
for y in range(0,640,2): d.line((0,y,256,y),fill=('#9da1a5' if y%4 else '#969a9e'))
d.rectangle((40,24,216,124),fill='#080a0a')
for i,t in enumerate(['5','4','3','2','1','Z']):
    x=78 if i%2==0 else 178; y=196+(i//2)*92; d.ellipse((x-34,y-34,x+34,y+34),fill='#d9dcde',outline='#6d7276',width=3); ct(d,x,y,t,f('b',34),'#222')
for x,c,t in((78,'#e3c21c','🔔'),(178,'#d9dcde','')): d.ellipse((x-34,470-34,x+34,470+34),fill=c,outline='#6d7276',width=3)
d.polygon([(78,450),(62,482),(94,482)],fill='#222'); ct(d,178,470,'◄►',ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',24),'#222')
for r in range(5):
    for c in range(9): d.ellipse((72+c*14,540+r*14,78+c*14,546+r*14),fill='#444')
ct(d,128,624,'ACİL TELEFON',f('b',15),'#222')
# hall button
im,d=new('cagri',128,220,'#a3a7ab'); d.rectangle((24,18,104,68),fill='#080a0a')
for y,p in((110,1),(172,-1)): d.ellipse((38,y-26,90,y+26),fill='#d9dcde',outline='#6d7276',width=3); d.polygon([(64,y-12*p),(50,y+9*p),(78,y+9*p)],fill='#333')
# building name
im,d=new('yurtadi',1024,150,'#14202c'); ct(d,512,78,'AKÇATEPE ÖĞRENCİ YURDU',f('c',98),'#f3f5f7')
im,d=new('yurtadi2',1024,96,'#e9ebea'); ct(d,512,50,'AKÇATEPE ÖĞRENCİ YURDU  –  B BLOK',f('c',62),'#1d3f63')
# menu
im,d=new('menu',360,480,'#17323a'); ct(d,180,40,'GÜNÜN MENÜSÜ',f('c',42),'#f4d58a'); 
for i,l in enumerate(['Mercimek çorbası','Etli kuru fasulye','Pirinç pilavı','Cacık','Mevsim salata','Ekmek (4 dilim)']): d.text((40,92+i*54),l,font=f('p',34),fill='#f5f5ee')
ct(d,180,440,'Afiyet olsun',f('h',40),'#f4d58a')
# posters
im,d=new('ders',300,220,'#fdfdfb'); ct(d,150,20,'DERS PROGRAMI',f('b',18),'#1d3f63'); cs=['#cfe3f5','#f7dcc4','#d8ecd2','#f4e3a5','#e4d5ef','#fdfdfb']
for i in range(5):
    for j in range(6): d.rectangle((14+i*55,40+j*28,66+i*55,65+j*28),fill=random.choice(cs),outline='#999')
im,d=new('kpss',300,420,'#fdfdfb'); ct(d,150,30,'KPSS PLANI',f('x',28),'#8a1414')
for i in range(12): d.text((24,64+i*28),random.choice(['Tarih 40 soru','Vatandaşlık 27','Coğrafya harita','Paragraf 50','Deneme 11','Matematik tekrar']),font=f('p',22),fill='#223'); (i<8) and d.line((20,78+i*28,200,76+i*28),fill='#1c62b8',width=2)
im,d=new('takvim',300,360,'#ffffff'); d.rectangle((0,0,300,54),fill='#b3211b'); ct(d,150,28,'2026 – 2027',f('c',38),'white')
for q,mn in enumerate(['EYLÜL','EKİM','KASIM','ARALIK','OCAK','ŞUBAT','MART','NİSAN','MAYIS']):
    X,Y=14+(q%3)*94,66+(q//3)*96; ct(d,X+42,Y+8,mn,f('b',13),'#8a1414')
    for i in range(30): c=(i+q*2)%7; rr=(i+q*2)//7; ct(d,X+5+c*12.4,Y+24+rr*12.5,str(i+1),f('m',8),'#c01818' if c==6 else '#333')
# landscape poster: Palandöken silhouettes
im,d=new('dag',400,290,'#88b4d8')
for y in range(300): d.line((0,y,420,y),fill=(int(120+y*.35),int(165+y*.22),min(255,int(205+y*.1))))
def ridge(b,a,c,sd):
    r=random.Random(sd); ph=[r.random()*6 for _ in range(5)]; pts=[(x,b-a*sum(math.sin(x/(70/(k+1))+ph[k])/(k+1.4) for k in range(5))*.5) for x in range(0,421,3)]; d.polygon([(0,300)]+pts+[(420,300)],fill=c)
ridge(140,70,'#dfe8f0',2); ridge(190,50,'#b9c9d8',5); ridge(245,36,'#3d5a4c',9)
# flag 3:2
im,d=new('bayrak',360,240,'#e30a17'); G=240; d.ellipse((G*.5-G*.25,G*.25,G*.5+G*.25,G*.75),fill='white'); d.ellipse((G*.5625-G*.2,G*.3,G*.5625+G*.2,G*.7),fill='#e30a17')
cx=G*(.5625-.2+1/3+.125);R=G*.125; pts=[]
for k in range(10): a=math.pi+k*math.pi/5; rr=R if k%2==0 else R*.382; pts.append((cx+rr*math.cos(a),120+rr*math.sin(a)))
d.polygon(pts,fill='white')
# screens
im,d=new('ekran',360,220,'#0d1117')
for i in range(4): 
    x,y=(i%2)*180,(i//2)*110; g=Image.effect_noise((176,106),30).convert('RGB').point(lambda v:v*.35); im.paste(g,(x+2,y+2)); d.polygon([(x+20,y+100),(x+70,y+40),(x+110,y+40),(x+160,y+100)],outline='#8aa'); d.text((x+8,y+6),f'KAM {i+1}',font=f('m',13),fill='#cfe')
im,d=new('laptop',360,220,'#f6f7f9'); d.rectangle((0,0,360,22),fill='#2b579a')
for i in range(12): d.rectangle((40,38+i*14,40+random.randint(160,280),43+i*14),fill='#9aa3ad')
im,d=new('terminal',160,240,'#0b1622'); d.ellipse((40,40,120,140),outline='#37d67a',width=4); ct(d,80,175,'YÜZÜNÜZÜ',f('b',18),'white'); ct(d,80,198,'GÖSTERİN',f('b',18),'white')
im,d=new('otomat',300,480,'#101418')
for r in range(5):
    for c in range(5): col=random.choice(['#c8332b','#e6b422','#2d7dd2','#3a9d5d','#8d5a97','#e8e8e8','#d9772b']); d.rounded_rectangle((20+c*46,30+r*82,56+c*46,92+r*82),6,fill=col); d.rectangle((24+c*46,48+r*82,52+c*46,66+r*82),fill='#ffffff')
    d.rectangle((12,96+r*82,250,102+r*82),fill='#777')
d.rectangle((258,60,290,200),fill='#223'); 
im,d=new('klavye',256,96,'#1b1d20')
for r in range(5):
    for c in range(15): d.rounded_rectangle((6+c*16.4,6+r*17,20+c*16.4,20+r*17),2,fill='#33373c')
# pano / lab book / clipboard paper
im,d=new('defterkapak',220,300,'#2c4a3a'); d.rectangle((30,50,190,130),fill='#efe9d6'); ct(d,110,90,'Isı Transferi',f('h',36),'#223')
im,d=new('kagit',220,300,'#faf9f4')
for i in range(15): d.line((18,40+i*17,18+random.randint(120,184),40+i*17),fill='#9a9a96',width=2)
im,d=new('zimmet',220,300,'#faf9f4'); ct(d,110,30,'ZİMMET FORMU',f('b',19),'#222')
for i in range(8): d.line((18,64+i*24,200,64+i*24),fill='#aaa',width=2)

im,d=new('prizs',96,96,'#f3f3f0'); d.rounded_rectangle((4,4,91,91),8,outline='#cfcfca',width=2); d.ellipse((20,20,76,76),fill='#e6e6e2',outline='#c4c4bf',width=2); d.ellipse((34,42,42,50),fill='#222'); d.ellipse((54,42,62,50),fill='#222')
im,d=new('dugme',96,96,'#f3f3f0'); d.rounded_rectangle((4,4,91,91),8,outline='#cfcfca',width=2); d.rectangle((20,16,76,80),fill='#fbfbf9',outline='#c8c8c3',width=2)
# pack
import rectpack
for n,k in (('otomat',.75),('buton',.85),('yurtadi2',.8),('menu',.85)): S[n]=S[n].resize((int(S[n].width*k),int(S[n].height*k)),Image.LANCZOS)
W=HH=2048; P=5; rect={}
pk=rectpack.newPacker(rotation=False,pack_algo=rectpack.MaxRectsBssf,sort_algo=rectpack.SORT_LSIDE)
for n,im in S.items(): pk.add_rect(im.size[0]+2*P,im.size[1]+2*P,n)
pk.add_bin(W,HH); pk.pack(); got={r[5]:r for r in pk.rect_list()}
miss=[n for n in S if n not in got]; print('area',sum(i.size[0]*i.size[1] for i in S.values())/W/HH,'missing',miss); assert not miss
atlas=Image.new('RGB',(W,HH),'#808080')
for n,im in S.items():
    _,x,y,w,h,_n=got[n]; e=im.resize((w,h)); e.paste(im,(P,P)); atlas.paste(e,(x,y)); rect[n]=(x+P,y+P,im.size[0],im.size[1])
atlas.save('/home/claude/work/build/isaret.png'); atlas.save('/home/claude/game/tex/isaret.webp',quality=86)
json.dump({n:[r[0]/W,1-(r[1]+r[3])/HH,(r[0]+r[2])/W,1-r[1]/HH,r[2]/r[3]] for n,r in rect.items()},open('/home/claude/work/build/isaret.json','w'))
atlas.resize((1400,1400)).save('/home/claude/work/sg.jpg',quality=80)
