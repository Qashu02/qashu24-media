import sys, os, numpy as np
sys.path.insert(0,'/home/claude/work/voice')
import narrate, sherpa_onnx
M='/home/claude/work/models'
W='/home/claude/beast3/vo'
d=M+'/sherpa-onnx-whisper-tiny.en/'
rec=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=d+'tiny.en-encoder.onnx',decoder=d+'tiny.en-decoder.onnx',tokens=d+'tiny.en-tokens.txt',language='en',task='transcribe',tail_paddings=1000)
def asr(y,sr):
    y16=np.interp(np.arange(0,len(y),sr/16000),np.arange(len(y)),y).astype(np.float32)
    st=rec.create_stream();st.accept_waveform(16000,np.concatenate([y16*0.6,np.zeros(16000,np.float32)]));rec.decode_stream(st);return st.result.text
K=M+'/kokoro-multi-lang-v1_0/'
kok=sherpa_onnx.OfflineTts(sherpa_onnx.OfflineTtsConfig(model=sherpa_onnx.OfflineTtsModelConfig(kokoro=sherpa_onnx.OfflineTtsKokoroModelConfig(model=K+'model.onnx',voices=K+'voices.bin',tokens=K+'tokens.txt',data_dir=K+'espeak-ng-data',dict_dir=K+'dict',lexicon=K+'lexicon-us-en.txt',lang='en-us'),num_threads=2),max_num_sentences=1))
mode=sys.argv[1]
lines=[l.rstrip('\n').split('\t') for l in open('script.tsv') if l.strip()]
if mode=='clone':
    tts=narrate.make_tts(M); p,psr=narrate.read_wav('/home/claude/work/voice/prompt5.wav'); pt=open('/home/claude/work/voice/prompt5.txt').read().strip()
ONLY=[int(x) for x in sys.argv[2].split(",")] if len(sys.argv)>2 else None
for i,(who,sp,t) in enumerate(lines):
    if ONLY is not None and i not in ONLY: continue
    sp=float(sp)
    if mode=='clone':
        if who!='N': continue
        g=tts.generate(t,pt,p.tolist(),psr,speed=sp,num_steps=16); tag='c'
    else:
        sid={"N":16,"L":26,"D":17,"S":18,"A":27,"G":25,"C":14}[who]; g=kok.generate(t,sid=sid,speed=sp+0.02); tag='k'
    y=np.asarray(g.samples,np.float32); y=y/(np.sqrt((y**2).mean())+1e-9)*0.08
    narrate.write_wav(f'{W}/{i:02d}{tag}.wav',y,g.sample_rate)
    print(i,tag,who,round(len(y)/g.sample_rate,2),'|',t,'|',asr(y,g.sample_rate),flush=True)
