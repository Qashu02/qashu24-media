import json
L=["1:45 in the morning. The sky over Iran lights up.|One forty-five in the morning. The sky over Iran lights up.",
"America and Israel have just launched a new attack, together.",
"Super Hornets roar off aircraft carriers. Tomahawk missiles follow.",
"From Israel, dozens of warplanes fly east. Their operation is called True Alliance.",
"President Trump says B-1 bombers are in it too.|President Trump says B one bombers are in it too.",
"Explosions are reported in Tehran, in Mashhad, and in at least 10 other cities.|Explosions are reported in Tehran, in Mashhad, and in at least ten other cities.",
"And on one small island, America drops the Mother of All Bombs. 10 tons.|And on one small island, America drops the Mother of All Bombs. Ten tons.",
"Then, Iran fires back. Ballistic missiles climb toward Israel. Interceptors race up to stop them.",
"On the ground, Iranian media report people killed, children among them.",
"And Iran's Supreme Leader? Reported as a target. His fate is not confirmed.",
"What if the next missile hits an oil tanker in Hormuz? The whole world would feel it."]
seg=[]
for i,l in enumerate(L,1):
    a=l.split("|"); seg.append(dict(id=i,scene="T01",caption=a[0],vo=a[-1],gap_after=0.2))
json.dump(dict(title="Night Over Iran",segments=seg),open("audio/segments.json","w"),indent=1)
json.dump({"1:45":"one forty-five","B-1":"B one","10":"ten"},open("audio/spoken.json","w"))
json.dump({"iran":"IH R AA N","tehran":"T EH R AA N","mashhad":"M AH SH HH AA D","hormuz":"HH AO R M UW Z","tomahawk":"T AA M AH HH AO K","interceptors":"IH N T ER S EH P T ER Z","warplanes":"W AO R P L EY N Z","iran's":"IH R AA N Z","iranian":"IH R EY N IY AH N","ballistic":"B AH L IH S T IH K"},open("audio/pron.json","w"))
json.dump([],open("audio/yellow.json","w"))
