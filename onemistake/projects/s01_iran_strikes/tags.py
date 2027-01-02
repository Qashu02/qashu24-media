"""adds the place / name tags to out/subs.ass"""
import re
f="out/subs.ass"; s=open(f).read()
st="Style: TAG,Bebas Neue,96,&H00D8EEF8,&H00D8EEF8,&H00241810,&H78241810,0,0,0,0,100,100,3,0,1,5,3,8,40,40,250,1\nStyle: BIG,Bebas Neue,210,&H0040D0FF,&H0040D0FF,&H00181008,&H78181008,0,0,0,0,100,100,4,0,1,8,4,5,40,40,10,1\nStyle: NOTE,Inter,27,&H30E6F0F4,&H30E6F0F4,&H60181410,&H60181410,0,0,0,0,100,100,0.5,0,1,2,0,8,30,30,120,1\n"
i=s.index("[Events]"); s=s[:i].rstrip("\n")+"\n"+st+"\n"+s[i:].rstrip("\n")+"\n"
tc=lambda t:f"{int(t//3600)}:{int(t%3600//60):02d}:{t%60:05.2f}"
T=[(.12,1.6,"IRAN · 1:45 AM"),(1.6,3.66,"TEHRAN · 1:45 AM"),(3.85,6.72,"2 JANUARY 2027"),(6.95,8.82,"F/A-18 SUPER HORNET"),(8.95,10.64,"TOMAHAWK MISSILE"),(10.88,12.9,"FROM ISRAEL"),(13.58,15.0,"OPERATION\\NTRUE ALLIANCE"),(15.2,17.96,"B-1 BOMBER"),(18.1,19.7,"TEHRAN"),(19.76,20.53,"MASHHAD"),(22.55,24.3,"SMALL IRANIAN ISLAND"),(24.35,25.86,"MOTHER OF ALL BOMBS"),(26.0,27.08,"10 TONS"),(27.53,30.1,"IRAN FIRES BACK"),(30.15,32.5,"ISRAEL"),(36.42,38.3,"SUPREME LEADER"),(38.41,39.9,"FATE NOT CONFIRMED"),(40.1,43.58,"STRAIT OF HORMUZ")]
E=[]
for a,b,x in T: E.append(f"Dialogue: 3,{tc(a)},{tc(b)},TAG,,0,0,0,,{{\\fad(60,60)\\fscx118\\fscy118\\t(0,130,\\fscx100\\fscy100)}}{x}")
for k in range(12):
    a=20.58+k*.105; b=a+.105 if k<11 else 22.34; E.append(f"Dialogue: 3,{tc(a)},{tc(b)},TAG,,0,0,0,,{k+1}{'+' if k==11 else ''} {'CITY' if k==0 else 'CITIES'}")
E.append(f"Dialogue: 4,{tc(43.7)},{tc(45.2)},BIG,,0,0,0,,{{\\pos(540,620)\\fscx160\\fscy160\\t(0,140,\\fscx100\\fscy100)}}WHAT IF?")
E.append(f"Dialogue: 2,{tc(0)},{tc(45.2)},NOTE,,0,0,0,,Illustration, not real footage · News reports as of 2 Jan 2027")
open(f,"w").write(s+"\n".join(E)+"\n")
