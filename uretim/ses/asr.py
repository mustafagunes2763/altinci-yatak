import sherpa_onnx,random,subprocess,numpy as np,sys,re
sys.path.insert(0,'/home/claude/work'); from vo import lines,fnv,O
d='/home/claude/dl/tts/sherpa-onnx-whisper-turbo/'; r=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=d+'turbo-encoder.int8.onnx',decoder=d+'turbo-decoder.int8.onnx',tokens=d+'turbo-tokens.txt',language='tr',task='transcribe',num_threads=2)
L=lines(); random.seed(int(sys.argv[1])); S=random.sample(L,int(sys.argv[2])) if sys.argv[2]!='all' else L
nr=lambda t:re.sub(r"[^a-zçğıöşü0-9 ]",'',t.replace('İ','i').replace('I','ı').lower().replace('’','')).split()
def wer(a,b):
    D=np.zeros((len(a)+1,len(b)+1),int); D[:,0]=range(len(a)+1); D[0]=range(len(b)+1)
    for i in range(1,len(a)+1):
        for j in range(1,len(b)+1): D[i,j]=min(D[i-1,j]+1,D[i,j-1]+1,D[i-1,j-1]+(a[i-1]!=b[j-1]))
    return D[-1,-1]/max(1,len(a))
T=0
for w,t in S:
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',O+fnv(w+'|'+t)+'.mp3','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32); s=r.create_stream(); s.accept_waveform(16000,x); r.decode_stream(s); q=s.result.text; e=wer(nr(t),nr(q)); T+=e; print(f'{e:.2f} {w}: {t}\n       > {q}') if e>.2 or len(S)<20 else None; sys.stdout.flush()
print('ort WER',T/len(S))
