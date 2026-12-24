import re,json,os,sys,subprocess,numpy as np
S=open('/home/claude/game/js/hikaye.js').read(); O='/home/claude/game/vo/'; os.makedirs(O,exist_ok=True)
def fnv(t):
    h=2166136261
    for b in t.encode(): h=((h^b)*16777619)&0xffffffff
    return f'{h:08x}'
def lines():
    out=[]
    for m in re.finditer(r"o\.de\('(\w+)',\s*",S):
        i=m.end(); d=0; seg=''; 
        while True:
            c=S[i]
            if c=="'":
                j=S.index("'",i+1); lit=S[i+1:j]; pre=S[max(0,i-5):i]
                if '===' not in pre: out.append((m.group(1),lit))
                i=j+1; continue
            if c in '([{': d+=1
            if c in ')]}': 
                if d==0: break
                d-=1
            if c==',' and d==0: break
            i+=1
    seen=set(); r=[]
    for x in out:
        if x not in seen: seen.add(x); r.append(x)
    return r
V={'baran':(6,.98,1.0),'kerem':(7,1.10,1.0),'selim':(8,1.04,1.0),'yusuf':(5,.96,1.0),'hasan':(9,.94,.985),'nermin':(4,1.0,1.0),'dayi':(9,1.0,1.07),'cevat':(6,.95,.94),'onur':(8,.94,1.06),'yeni':(7,1.05,1.07),'ayse':(2,.97,.96),'anons':(3,.95,1.0),'operator':(1,1.08,1.0)}
if __name__=='__main__':
    import sherpa_onnx; from scipy.signal import resample_poly,butter,sosfilt
    L=lines(); print(len(L),'satir',sum(len(t) for _,t in L),'harf')
    d='/home/claude/dl/tts/sherpa-onnx-supertonic-3-tts-int8-2026-05-11/'
    c=sherpa_onnx.OfflineTtsConfig(model=sherpa_onnx.OfflineTtsModelConfig(supertonic=sherpa_onnx.OfflineTtsSupertonicModelConfig(duration_predictor=d+'duration_predictor.int8.onnx',text_encoder=d+'text_encoder.int8.onnx',vector_estimator=d+'vector_estimator.int8.onnx',vocoder=d+'vocoder.int8.onnx',tts_json=d+'tts.json',unicode_indexer=d+'unicode_indexer.bin',voice_style=d+'voice.bin'),num_threads=2)); T=sherpa_onnx.OfflineTts(c); meta={}
    for who,t in L:
        k=fnv(who+'|'+t); f=O+k+'.mp3'; sid,sp,pi=V[who]
        if os.path.exists(f) and '-f' not in sys.argv: continue
        x=None; tx=t.replace('Kettle','Ketıl').replace('kettle','ketıl').replace('’',"'").replace('…','... ').strip()
        g=sherpa_onnx.GenerationConfig(); g.sid=sid; g.speed=sp/pi; g.num_steps=16; g.extra={'lang':'tr'}; a=T.generate(tx,g); x=np.array(a.samples,np.float32); sr=a.sample_rate
        if pi!=1.0: # resample to shift pitch
            up,dn=1000,int(round(1000*pi)); x=resample_poly(x,up,dn).astype(np.float32)
        e=np.convolve(np.abs(x),np.ones(400)/400,'same'); w=np.where(e>.008)[0]; x=x[max(0,w[0]-1500):min(len(x),w[-1]+3500)] if len(w) else x
        act=x[np.abs(x)>.01]; x=x/ (np.sqrt((act**2).mean())+1e-6)*.135; x=np.tanh(x*1.05)
        fd=int(.012*sr); x[:fd]*=np.linspace(0,1,fd); x[-fd*3:]*=np.linspace(1,0,fd*3)
        subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(sr),'-ac','1','-i','-','-af','highpass=f=70','-ar','32000','-b:a','56k',f],input=x.tobytes()); print(k,who,round(len(x)/sr,2),t[:60]); sys.stdout.flush()
    print(sum(os.path.getsize(O+f) for f in os.listdir(O))/1e6,'MB')
