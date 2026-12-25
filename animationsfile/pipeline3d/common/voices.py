import re,json,sys,types
P='/home/claude/qashu24-media/animationsfile/pipeline3d/plan_10_days/VOICES.md'
V={'N':'Orus (narrator)','B':'Puck','H':'Fenrir','O':'Algenib (gruff)','S':'Puck','K':'Charon','E':'Rasalgethi (old, laughing)','M':'Zephyr, later pitched up (tiny germs)','W':'Fenrir (radio)','X':'Algenib (angry king)','G':'Puck (nervous)','C':'none: synthesised moo','P':'none: synthesised coo'}
o=['# Voice requests for days 4-10 (Zapier google_ai_studio_gemini_generate_audio, gemini-3.8-flash-lite-tts first, then gemini-3.8-flash-tts)','MAX 40 SECONDS per video (user, 2026-12-25). Only the lines that stay in the shortened videos (wN/cuts.json). Quota resets about 13:00 PKT (10 requests a day per model, 3 a minute). The other channel (One Mistake) needs 7 flash-tts requests at 13:06.','The last narrator line of each day is the question to the viewer. The Day 4 question is recorded with the Day 5 narrator.','After recording: wav to wN/a/<src>.wav (24 kHz mono), cut times with an.py, fill src/a/b in asm.py (dropped lines stay None), asm.py, b.sh, stills check, mix.py, render `cuts.py wN frames`, muxc.sh. If a video is over 40 s, raise T a little (1.36) or drop a shot.','','## Day 4','- C = Algenib (colonel and grandpa): Nobody move! Nobody breathe! And nobody... touch ANYTHING! ... I blew up TANKS!','- K = Leda (kid): Grandpa! What did you do in the war?','- N = Orus: Would you believe it?','']
fix={'gary':'Gary','persia':'Persia','greece':'Greece','greeks':'Greeks','yale':'Yale','stubby':'Stubby','france':'France','pershing':'Pershing','gerald bull':'Gerald Bull','barbados':'Barbados','arizona':'Arizona','montana':'Montana','barry marshall':'Barry Marshall','skinner':'Skinner','b. f.':'B. F.','i ':'I ','nobel':'Nobel','australian':'Australian'}
for w in range(5,11):
    m=types.ModuleType('asmlib');L=[];m.build=lambda l,*a:L.extend(l);sys.modules['asmlib']=m
    exec(open(f'/home/claude/work/w{w}/a/asm.py').read(),{'__name__':'x'})
    mk=json.load(open(f'/home/claude/work/w{w}/mk.json'));D=json.load(open(f'/home/claude/work/w{w}/cuts.json'))['shots']
    c=[int(x) for x in re.findall(r'^\[(\d+),\(f',open(f'/home/claude/work/w{w}/shots3.js').read(),re.M)]+[mk['NF']]
    keep=[not any(c[i]<=s+4<c[i+1] for i in D) for s in mk['s']];o.append(f'## Day {w}')
    # a line that keeps its start but loses the shot under its end
    for x,q,s,e in zip(L,keep,mk['s'],mk['e']):
        for i in D:
            if q and c[i]<e-6 and e-6<c[i+1]+0 and s<c[i]:print('  CUT INSIDE day',w,x[6],s,e,'shot',c[i],c[i+1])
    for k in dict.fromkeys(x[0] for x in L):
        t=[]
        for x,q in zip(L,keep):
            if x[0]!=k or not q:continue
            y=x[6].lower();y=re.sub(r"(^\W*|[!?] +)([a-z])",lambda r:r.group(1)+r.group(2).upper(),y)
            for a,b in fix.items():y=re.sub(r'\b'+re.escape(a)+('' if a.endswith((' ','.')) else r'\b'),b,y,flags=re.I)
            t.append(y)
        if t:o.append(f'- {k} = {V[k]}: '+' '.join(t))
    o.append('')
open(P,'w').write('\n'.join(o))
