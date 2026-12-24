import subprocess,os,numpy as np,urllib.parse,concurrent.futures as cf
R='/home/claude/dl/sfx/raw/'; K='/home/claude/dl/sfx/ex/'; O='/home/claude/game/sfx/'; SR=44100; os.makedirs(O,exist_ok=True)
S={'ding':'4:elevator-ding/elevatording_0.ogg','askapi':'9:elevatordoor/elevator_door.wav','askapi2':'3:old-elevator-door/old_elevator_door.mp3','buzdolabi':'8:fridge-loop-1/amb_fridge_loop_1.ogg','firtina':'8:storm-arwen-2022/storm_arwen_2022.flac','disari':'8:amb-outside-1/amb_outdoor1_loop.ogg','ruzgar':'3:windy-ambient-noise/windy_ambiance_0.ogg','kalabalik':'9:crowd-shoutingspeaking-ambience/crowd_shouting_0.ogg','isikac':'3:light-switch-turn-on-and-off-sfx-0/lightswitch_1/light_switch_turn_on.mp3','isikka':'3:light-switch-turn-on-and-off-sfx-0/lightswitch_1/light_switch_turn_off.mp3','salteroff':'10:sfx-circuit-breaker/Circuit Breaker/switch off.wav','salteron':'10:sfx-circuit-breaker/Circuit Breaker/switch on.wav','kapiac2':'10:door-open-sfx/door_open.wav','kapika':'9:4-door-closes/door_close_-_starninjas/door.2.ogg','kagit1':'9:various-paper-sound-effects/paper_sound_-_1.mp3','kagit2':'9:various-paper-sound-effects/paper_sound_-_3.mp3','yirt':'9:various-paper-sound-effects/paper_ripped_-_1.mp3','sayfa':'9:10-book-page-flips/book_flips_-_starninjas/book_flip.3.ogg','foto':'10:camera/photo.ogg','kapan':'10:machine-shutting-down/MachinePowerOff.ogg','motor':'3:motor-sound-effect/motor_looping_0.mp3','gurultu':'4:low-rumbling/low-rumbling-176033.mp3','oksuruk':'10:old-man-cough/old-man-cough_0.ogg','nefes':'10:breathing-tired/breathing tired.wav','kaynama':'6:teapot-sounds/boiling.wav','cay':'6:teapot-sounds/pour_tea.wav','hava':'9:airvent-loop/airvent-large-loop.wav','kalem':'9:pencil-sounds/pencil/ogg/pencil_write.ogg','klima':'2:general-household-sound-effects/airconditioner02.wav','fan':'2:general-household-sound-effects/computerfans01.wav','cam1':'2:general-household-sound-effects/clangingglass01.wav','met1':'9:27-metal-audio-samples-sfx/27-Metal-Audio-Samples-blacklodgegames.com_/27-Metal-Audio-Samples-blacklodgegames.com/dull_metal_collision_01_44k_32bit_stereo.wav','met2':'9:27-metal-audio-samples-sfx/27-Metal-Audio-Samples-blacklodgegames.com_/27-Metal-Audio-Samples-blacklodgegames.com/dull_metal_collision_05_44k_32bit_stereo.wav','met3':'9:27-metal-audio-samples-sfx/27-Metal-Audio-Samples-blacklodgegames.com_/27-Metal-Audio-Samples-blacklodgegames.com/dull_metal_collision_11_44k_32bit_stereo.wav','dus1':'10:75-cc0-breaking-falling-hit-sfx/sfx_breaking_and_falling/bfh1_falling_03.ogg','demir':'9:iron-door/iron_door_0.ogg','gicir':'9:tree-creaking/tree_creak_0.ogg'}
def dl(t):
    k,v=t; n,p=v.split(':',1); f=R+k+os.path.splitext(p)[1]
    if not os.path.exists(f) or not os.path.getsize(f): subprocess.run(['curl','-sf','-m','200','-o',f,f'https://raw.githubusercontent.com/zuujis-cc0/opengameart-sound-effect-{n}/HEAD/'+urllib.parse.quote(p)])
    return k,f
with cf.ThreadPoolExecutor(6) as ex: F=dict(ex.map(dl,S.items()))
def rd(f,ch=1):
    r=subprocess.run(['ffmpeg','-v','error','-i',f,'-ac',str(ch),'-ar',str(SR),'-f','f32le','-'],capture_output=True); a=np.frombuffer(r.stdout,np.float32); 
    if len(a)==0: print('BOS',f,r.stderr[-200:])
    return a.reshape(-1,ch).copy() if ch>1 else a.copy()
def src(k,ch=1): return rd(F[k],ch)
def ken(n): 
    r=subprocess.run(['find',K,'-name',n+'.ogg'],capture_output=True,text=True).stdout.split('\n')[0]; return rd(r)
def wr(n,a,q=72,peak=.89):
    m=np.abs(a).max()+1e-9; a=a/m*peak if peak else a; ch=1 if a.ndim==1 else a.shape[1]
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac',str(ch),'-i','-','-b:a',f'{q}k',O+n+'.mp3'],input=a.astype(np.float32).tobytes())
def lp(a,fc,o=2):
    from scipy.signal import butter,sosfilt; return sosfilt(butter(o,fc/(SR/2),'low',output='sos'),a,axis=0)
def hp(a,fc,o=2):
    from scipy.signal import butter,sosfilt; return sosfilt(butter(o,fc/(SR/2),'high',output='sos'),a,axis=0)
def bp(a,f0,f1): return lp(hp(a,f0),f1)
def loop(a,sec,x=1.5): # seamless loop
    n=int(sec*SR); k=int(x*SR); 
    while len(a)<n+k: a=np.concatenate([a,a])
    b=a[:n+k].copy(); w=np.linspace(0,1,k); w=w if a.ndim==1 else w[:,None]; h=b[:n].copy(); h[:k]=b[:k]*np.sqrt(w)+b[n:n+k]*np.sqrt(1-w); return h
def rms(a,t): return a*(t/(np.sqrt((a**2).mean())+1e-9))
def pad(*xs): 
    n=max(len(x) for x in xs); o=np.zeros(n); 
    for x in xs: o[:len(x)]+=x
    return o
def at(a,t,b,g=1): 
    i=max(0,int(t*SR)); n=i+len(b)
    if n>len(a): a=np.concatenate([a,np.zeros(n-len(a))])
    a[i:n]+=b*g; return a
rng=np.random.default_rng(4); T=lambda s:np.arange(int(s*SR))/SR
def env(n,a,d): t=np.arange(n)/SR; return np.minimum(1,t/a)*np.exp(-np.maximum(0,t-a)/d)
def rev(a,dec=1.6,wet=.35,seed=3):
    from scipy.signal import fftconvolve; n=int(dec*1.6*SR); r=np.random.default_rng(seed); ir=r.normal(size=n)*np.exp(-np.arange(n)/SR*6.9/dec); ir=lp(ir,5200); ir[:int(.012*SR)]=0; ir/=np.sqrt((ir**2).sum()); w=fftconvolve(a,ir); d=np.concatenate([a,np.zeros(len(w)-len(a))]); return d+w*wet
if __name__=='__main__':
    # one-shots
    for i in range(5): wr(f'adim_tas{i}',lp(ken(f'footstep_concrete_00{i}'),6500),64,.7); wr(f'adim_kar{i}',ken(f'footstep_snow_00{i}'),64,.75)
    for i in range(3): wr(f'adim_met{i}',lp(pad(ken(f'footstep_carpet_00{i}')*.9,ken(f'impactMetal_light_00{i}')*.16),4500),64,.6)
    wr('ding',src('ding'),64,.55); wr('askapi',src('askapi')[:int(4.2*SR)],72,.7); wr('kapi_ac',src('kapiac2')[:int(2*SR)],64,.6); wr('kapi_kapa',src('kapika')[:int(2*SR)],64,.7)
    k=ken('impactWood_medium_001'); a=np.zeros(10); [a:=at(a,t,k,g) for t,g in((0,.8),(.19,.9),(.40,1))]; wr('kapi_cal',lp(a,3200),64,.8)
    wr('kagit',src('kagit1')[:int(1.8*SR)],64,.5); wr('sayfa',src('sayfa')[:int(1.6*SR)],64,.6); wr('foto',src('foto')[:int(1.2*SR)],64,.6); wr('kalem',src('kalem')[:int(2.2*SR)],64,.55); wr('bant',src('yirt')[:int(1.5*SR)],64,.55)
    e=src('yirt'); wr('etiket',hp(e[:int(1.4*SR)],700),64,.5); wr('isik_ka',src('isikka')[:int(1*SR)],64,.6); wr('salter',pad(src('salteroff')[:int(2*SR)],np.zeros(10)),64,.85); wr('salter_ac',src('salteron')[:int(2*SR)],64,.85)
    wr('oksuruk',src('oksuruk')[:int(2.4*SR)],64,.5); wr('cay',src('cay')[:int(4*SR)],64,.5); wr('kaynama',loop(src('kaynama'),5,.6),64,.5); wr('bardak',src('cam1')[:int(1.2*SR)],64,.4)
    t=T(.09); bip=lambda f,d:np.sin(2*np.pi*f*T(d))*np.minimum(1,np.minimum(T(d)/.004,(d-T(d))/.01)); wr('bip_ret',at(at(np.zeros(9),0,bip(620,.13)),.18,bip(430,.26)),48,.4); wr('bip_ok',at(at(np.zeros(9),0,bip(1250,.08)),.10,bip(1680,.12)),48,.35)
    wr('mesaj',at(at(np.zeros(9),0,bip(1318,.09)*np.exp(-T(.09)*14)),.10,bip(1760,.35)*np.exp(-T(.35)*11)),48,.35); wr('dokun',ken('click_003'),48,.35); wr('kanit',rev(at(at(np.zeros(9),0,bip(523,.4)*np.exp(-T(.4)*7)),.14,bip(784,.9)*np.exp(-T(.9)*4)),1.2,.3),56,.35)
    z=np.concatenate([bip(425,1.0)*.6,np.zeros(int(2.2*SR))]); wr('caliyor',lp(np.concatenate([z,z]),2600),48,.3); wr('mesgul',np.concatenate([bip(425,.4),np.zeros(int(.4*SR))]*3),48,.3)
    v=np.zeros(int(1.6*SR)); [v.__setitem__(slice(int(s*SR),int(s*SR)+int(.45*SR)),lp(np.sign(np.sin(2*np.pi*165*T(.45))),500)*.5) for s in(0,.65)]; wr('titresim',v,48,.35)
    wr('turnike',pad(ken('impactMetal_medium_002')*.6,np.zeros(int(.25*SR))),56,.6); wr('valiz',lp(ken('impactSoft_heavy_001'),2000),56,.7); wr('yatak',lp(pad(ken('impactSoft_medium_002'),src('gicir')[:int(1.2*SR)]*.35),3500),56,.6)
    # elevator
    m=src('motor'); g=src('gurultu'); hum=sum(np.sin(2*np.pi*f*T(9)+p)*a for f,p,a in((49.5,0,.6),(99,1,.35),(148.5,2,.2),(297,1,.05))); n=lp(rng.normal(size=len(hum)),420)*.9; as_=rms(hum,.10)+rms(n,.07)+rms(loop(lp(m,900),9,1),.05)
    for q in np.arange(.4,8.8,.93): as_=at(as_,q,lp(ken('impactMetal_light_002'),1400),.10)[:len(as_)]
    wr('as_motor',loop(as_,6.5,1.2),72,.6)
    tq=T(1.9); f=np.interp(tq,[0,.25,1.5,1.9],[1900,2350,1720,1200])+38*np.sin(2*np.pi*31*tq); ph=2*np.pi*np.cumsum(f)/SR; sq=(np.sin(ph)+.5*np.sin(2.01*ph)+.3*np.sin(2.98*ph))*(.55+.45*np.sin(2*np.pi*47*tq+np.sin(tq*9)*3)); sq=bp(sq+rng.normal(size=len(tq))*.35,700,6500)*np.interp(tq,[0,.12,1.3,1.9],[0,1,.75,0]); jolt=lp(ken('impactMetal_heavy_002'),1800)
    wr('as_fren',rev(pad(sq*.55,at(np.zeros(9),1.62,jolt,1.0)),.7,.5),72,.8)
    d=np.zeros(int(4*SR)); d=at(d,0,rms(lp(src('met2'),2600)[:int(1.5*SR)],.25)); d=at(d,.12,sq*.8); d=at(d,1.75,rms(src('met1')[:int(2*SR)],.32),1.3); d=at(d,1.74,np.sin(2*np.pi*np.interp(T(1.2),[0,.3,1.2],[70,38,30]).cumsum()/SR)*np.exp(-T(1.2)*3.6),1.5); d=at(d,2.3,lp(src('met3'),1500)[:int(2*SR)],.22); wr('as_kayma',rev(np.tanh(d*1.5),1.0,.45),80,.97)
    c=np.zeros(int(6*SR)); c=at(c,0,lp(sq,1500)*.25); c=at(c,1.1,rms(lp(g,300)[:int(3*SR)],.3)*np.exp(-T(3)[:min(len(g),int(3*SR))]*1.1)); c=at(c,1.05,rms(lp(src('met1'),900)[:int(2.4*SR)],.35),1.6); c=at(c,1.05,np.sin(2*np.pi*np.interp(T(2.4),[0,.4,2.4],[55,30,24]).cumsum()/SR)*np.exp(-T(2.4)*2),1.8); c=at(c,1.5,rms(lp(src('dus1'),2200),.12)); wr('as_carpma',rev(np.tanh(c*1.3),2.6,.7),80,.97)
    b=np.zeros(int(3*SR)); [b:=at(b,t,lp(ken('impactMetal_medium_00%d'%i),900),g) for i,(t,g) in enumerate(((0,1),(.34,.8),(.66,1),(1.5,.9),(1.86,.7)))]; wr('as_vurma',rev(b,1.1,.8),64,.7)
    wr('isik_git',lp(src('kapan')[:int(3*SR)],2500),64,.6); 
    s=lambda d,f0,f1:np.sin(2*np.pi*np.interp(T(d),[0,d/2,d],[f0,f1,f0]).cumsum()/SR); si=np.concatenate([s(1.4,620,1180)]*5); wr('siren',rev(lp(si,1500)*.5,1.2,.6),56,.35)
    # ambiences (stereo-ish mono)
    neon=sum(np.sin(2*np.pi*f*T(12)+p)*a for f,p,a in((100,0,1),(200,1,.5),(300,2,.3),(400,.4,.14),(1200,1,.02)))
    fr=loop(src('buzdolabi'),11,1); vent=loop(lp(src('hava'),900),12,1); kal=src('kalabalik'); mur=lp(loop(kal,14,2),420)
    mix=lambda *l:(lambda n:sum(np.resize(x,n)*g for x,g in l))(12*SR)
    wr('o_oda',loop(mix((rms(neon,.02),.5),(rms(vent,.03),1),(rms(lp(loop(src('ruzgar'),12,1),500),.03),.8)),10.5,1.2),56,None)
    wr('o_odagece',loop(mix((rms(lp(loop(src('ruzgar'),12,1),900),.05),1),(rms(vent,.015),1)),10.5,1.2),56,None)
    wr('o_kat',loop(mix((rms(neon,.035),1),(rms(vent,.03),1),(rms(mur,.02),1)),10.5,1.2),56,None); wr('o_karanlik',loop(mix((rms(lp(loop(src('ruzgar'),12,1),380),.06),1),(rms(lp(g,120),.05),1)),10.5,1.2),56,None)
    wr('o_giris',loop(mix((rms(fr,.05),1),(rms(neon,.02),1),(rms(vent,.03),1)),10.5,1.2),56,None); wr('o_yemek',loop(rms(lp(loop(kal,15,2),1500),.10)+rms(np.resize(vent,15*SR),.03),13,1.6),64,None)
    st=src('firtina'); print('firtina',len(st)/SR); w2=loop(st[int(5*SR):],16,2); wr('o_dis',rms(loop(src('ruzgar'),14,1.5),.09),64,None); wr('o_tipi',rms(w2,.13),72,None)
    # music: felt piano
    def note(f,d,v=1,bright=1.0):
        n=int(min(d+2.8,7)*SR); t=np.arange(n)/SR; o=np.zeros(n); B=.00035
        for k in range(1,11):
            fk=f*k*np.sqrt(1+B*k*k); 
            if fk>9000: break
            a=v*np.exp(-(k-1)*(.62/bright))/(k**.35); o+=a*np.sin(2*np.pi*fk*t+k*.7)*(.7*np.exp(-t*(.55+k*.35+f/900))+.3*np.exp(-t*(.18+k*.12+f/2600)))
            o+=a*.35*np.sin(2*np.pi*fk*1.0009*t)*np.exp(-t*(.4+k*.3))
        h=lp(rng.normal(size=n),700)*np.exp(-t*70)*.10*v; att=np.minimum(1,t/.006); rel=np.where(t>d,np.exp(-(t-d)*3.2),1); return (o*att+h)*rel
    N=lambda s:440*2**(({'C':-9,'D':-7,'E':-5,'F':-4,'G':-2,'A':0,'B':2}[s[0]]+(1 if '#' in s else -1 if 'b' in s else 0)+12*(int(s[-1])-4))/12)
    def score(bpm,L,mel,bass,v=.8):
        b=60/bpm; o=np.zeros(int((L*b+6)*SR))
        for (t,nn,d,vv) in mel+bass: o=at(o,t*b+rng.normal(0,.006),note(N(nn),d*b,vv*v*rng.uniform(.92,1.05)))
        return o
    # tema: re minor, 66 bpm, 32 beats
    mel=[(0,'A4',1.5,.6),(1.5,'D5',.5,.55),(2,'F5',2,.7),(4,'E5',1,.6),(5,'D5',1,.5),(6,'C5',2,.55),(8,'Bb4',1.5,.55),(9.5,'D5',.5,.5),(10,'G5',2,.72),(12,'F5',1,.55),(13,'E5',1,.5),(14,'C#5',2,.6),(16,'D5',1.5,.6),(17.5,'E5',.5,.5),(18,'F5',1,.62),(19,'A5',1,.7),(20,'G5',1.5,.6),(21.5,'F5',.5,.5),(22,'E5',2,.55),(24,'F5',1,.5),(25,'D5',1,.5),(26,'Bb4',2,.55),(28,'A4',1,.5),(29,'C#5',1,.45),(30,'D5',2.6,.55)]
    ch=[('D3','A3','F4'),('C3','G3','E4'),('G2','D3','Bb3'),('A2','E3','C#4'),('D3','A3','F4'),('C3','G3','E4'),('Bb2','F3','D4'),('A2','E3','G3')]
    bass=[]
    for i,(a,b_,c_) in enumerate(ch):
        t=i*4; bass+=[(t,a,3.6,.5),(t+1,b_,2.5,.26),(t+2,c_,1.8,.24),(t+3,b_,1,.2)]
    bass+=[(32,'D2',4,.5)]
    pad_=lambda L,fs,a:sum(np.sin(2*np.pi*f*T(L)+i)*np.sin(np.pi*T(L)/L)**.6*a for i,f in enumerate(fs))
    th=score(63,32,mel,bass); cello=np.zeros(len(th))
    for i,(a,_,_c) in enumerate(ch):
        f=N(a); t=T(4.2*60/63); vib=1+.0025*np.sin(2*np.pi*5.1*t); ph=2*np.pi*np.cumsum(f*vib)/SR; s=lp(sum(np.sin(ph*k)/k**1.3 for k in range(1,9)),1100)*np.minimum(1,t/.7)*np.minimum(1,(t[-1]-t)/.6); cello=at(cello,i*4*60/63,s,.055)[:len(th)]
    M=rev(lp(th,3600)+cello*1.0,2.6,.42); wr('m_tema',M,96,.8)
    mel2=[(0,'D5',3,.5),(4,'C5',2,.45),(7,'A4',2,.45),(10,'Bb4',3,.5),(14,'A4',3,.42),(18,'F4',2,.42),(21,'G4',2,.42),(24,'A4',5,.45)]; ba2=[(0,'D3',6,.36),(1,'A3',4,.2),(8,'Bb2',6,.36),(9,'F3',4,.2),(16,'G2',6,.34),(17,'D3',4,.2),(24,'A2',7,.36),(25,'E3',5,.2)]
    wr('m_huzun',rev(lp(score(56,30,mel2,ba2),3000),3.0,.5),88,.62)
    # tension drone loop
    L=16; t=T(L); dr=sum(a*np.sin(2*np.pi*f*t+3*np.sin(2*np.pi*t/L*k)) for f,a,k in((36.7,.8,1),(55,.4,2),(73.6,.3,3),(77.9,.16,1),(110.3,.08,2))); dr+=rms(bp(rng.normal(size=len(t)),180,620)*(.6+.4*np.sin(2*np.pi*t/L*3)),.05)
    for q in np.arange(0,L,1.0): 
        pl=np.sin(2*np.pi*46*T(.3))*np.exp(-T(.3)*16); dr=at(dr,q,pl,.5)[:len(t)]; dr=at(dr,q+.22,pl,.3)[:len(t)]
    wr('m_gerilim',loop(dr,14.8,1.1),72,.6)
    print(sum(os.path.getsize(O+f) for f in os.listdir(O))/1e6,'MB',len(os.listdir(O)))
