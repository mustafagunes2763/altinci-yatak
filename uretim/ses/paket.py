# konuşma ve efekt mp3'lerini bölüm paketlerine birleştirir: ses/*.mp3 + ses/dizin.json
import json,os,re,glob; from vo import S,lines,fnv
G='/home/claude/game/'; os.makedirs(G+'ses',exist_ok=True)
sc=[(m.start(),m.group(1)) for m in re.finditer(r"\{ id: '(\w+)'",S)]
def bol(pos): 
    i=max(k for k,(p,_) in enumerate(sc) if p<=pos); n=sc[i][1]; return 'k'+n[1] if n[0]=='b' else 'k5'
P={}; D={}
for w,t in lines():
    f=G+f'vo/{fnv(w+"|"+t)}.mp3'; assert os.path.exists(f),(w,t)
    P.setdefault(bol(S.index("'"+t+"'")),[]).append((fnv(w+'|'+t),f))
for f in sorted(glob.glob(G+'sfx/*.mp3')):
    n=os.path.basename(f)[:-4]; P.setdefault('ortam' if n[:2]=='o_' else n if n[:2]=='m_' else 'efekt',[]).append((n,f))
for p,l in P.items():
    b=b''
    for k,f in l: x=open(f,'rb').read(); D[k]=[p,len(b),len(x)]; b+=x
    open(G+f'ses/{p}.mp3','wb').write(b); print(p,len(l),len(b)>>10,'KB')
json.dump(D,open(G+'ses/dizin.json','w'),separators=(',',':')); print(len(D))
