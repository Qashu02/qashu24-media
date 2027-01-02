"""adds the place / name tags to out/subs.ass"""
import re
f="out/subs.ass"; s=open(f).read()
st="Style: TAG,Bebas Neue,96,&H00D8EEF8,&H00D8EEF8,&H00241810,&H78241810,0,0,0,0,100,100,3,0,1,5,3,8,40,40,250,1\nStyle: BIG,Bebas Neue,210,&H0040D0FF,&H0040D0FF,&H00181008,&H78181008,0,0,0,0,100,100,4,0,1,8,4,5,40,40,10,1\nStyle: NOTE,Inter,27,&H30E6F0F4,&H30E6F0F4,&H60181410,&H60181410,0,0,0,0,100,100,0.5,0,1,2,0,8,30,30,120,1\n"
i=s.index("[Events]"); s=s[:i].rstrip("\n")+"\n"+st+"\n"+s[i:].rstrip("\n")+"\n"
tc=lambda t:f"{int(t//3600)}:{int(t%3600//60):02d}:{t%60:05.2f}"
T=[(5.2,8.9,"2 JANUARY 2027"),(8.98,10.17,"AIRCRAFT CARRIERS"),(10.22,11.08,"B-1 BOMBERS"),(11.14,13.55,"10-TON BOMB"),(13.65,15.02,"IRAN FIRED BACK"),(15.15,18.05,"GULF OIL PORTS"),(18.15,19.6,"THE OIL"),(19.7,21.4,"IRAN'S ENERGY"),(36.95,38.1,"KARACHI"),(38.15,39.25,"LONDON"),(39.35,41.28,"CAIRO")]
E=[]
for a,b,x in T: E.append(f"Dialogue: 3,{tc(a)},{tc(b)},TAG,,0,0,0,,{{\\fad(60,60)\\fscx118\\fscy118\\t(0,130,\\fscx100\\fscy100)}}{x}")
C=[(25.5,27.56,"MINUTE 1"),(27.7,31.43,"HOUR 1"),(31.55,33.3,"DAY 1"),(36.25,36.93,"WEEK 1")]
for a,b,x in C: E.append(f"Dialogue: 4,{tc(a)},{tc(b)},BIG,,0,0,0,,{{\\pos(540,330)\\fs170\\fscx150\\fscy150\\t(0,140,\\fscx100\\fscy100)}}{x}")
E.append(f"Dialogue: 4,{tc(33.5)},{tc(36.15)},BIG,,0,0,0,,{{\\pos(540,330)\\fs150\\fscx140\\fscy140\\t(0,140,\\fscx100\\fscy100)}}1/5 OF WORLD OIL")
E.append(f"Dialogue: 4,{tc(21.73)},{tc(23.95)},BIG,,0,0,0,,{{\\pos(540,330)\\fs170\\fscx150\\fscy150\\t(0,140,\\fscx100\\fscy100)}}WHAT IF?")
E.append(f"Dialogue: 4,{tc(23.95)},{tc(25.46)},BIG,,0,0,0,,{{\\pos(540,420)\\fs230\\fscx170\\fscy170\\t(0,160,\\fscx100\\fscy100)}}WHAT IF?")
E.append(f"Dialogue: 4,{tc(42.05)},{tc(45.6)},BIG,,0,0,0,,{{\\pos(540,480)\\fs200\\fscx160\\fscy160\\t(0,160,\\fscx100\\fscy100)}}ONE MISTAKE")
for a,b,x in ((0,5.1,"WHAT IF story · imagined · illustration, not real footage"),(5.1,21.5,"Illustration, not real footage · News reports as of 2 Jan 2027"),(21.5,45.6,"WHAT IF · imagined, this has not happened · illustration")): E.append(f"Dialogue: 2,{tc(a)},{tc(b)},NOTE,,0,0,0,,{x}")
open(f,"w").write(s+"\n".join(E)+"\n")
