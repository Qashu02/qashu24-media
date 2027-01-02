import json
L=["1 missile could make your petrol, your flight, and even your bread cost more.|One missile could make your petrol, your flight, and even your bread cost more.",
"You see, on 2 January, America and Israel attacked Iran again.|You see, on the second of January, America and Israel attacked Iran again.",
"Jets from aircraft carriers. B-1 bombers. A 10-ton bomb on 1 small island.|Jets from aircraft carriers. B one bombers. A ten ton bomb on one small island.",
"Then Iran fired back.",
"Now Iran warns: Gulf ports that load oil tankers are targets.",
"America warns: touch the oil, and Iran's energy will be destroyed.",
"So, what if 1 missile hits 1 oil terminal?|So, what if one missile hits one oil terminal?",
"Minute 1. The terminal burns.|Minute one. The terminal burns.",
"Hour 1. America hits Iran's power plants. Whole cities go dark.|Hour one. America hits Iran's power plants. Whole cities go dark.",
"Day 1. The tankers stop. In normal times, a fifth of the world's oil passes this narrow sea.|Day one. The tankers stop. In normal times, a fifth of the world's oil passes this narrow sea.",
"Week 1. Petrol lines in Karachi. Cancelled flights in London. Expensive bread in Cairo.|Week one. Petrol lines in Karachi. Cancelled flights in London. Expensive bread in Cairo.",
"1 missile. 1 mistake.|One missile. One mistake."]
G={1:.45,2:.2,3:.25,4:.55,5:.2,6:.45,7:1.5,8:.9,9:.75,10:.45,11:.5,12:.3}
seg=[dict(id=i,scene="T01",caption=l.split("|")[0],vo=l.split("|")[-1],gap_after=G[i]) for i,l in enumerate(L,1)]
json.dump(dict(title="One Missile Away",segments=seg),open("audio/segments.json","w"),indent=1)
json.dump({"1":"one","1.":"one","2":"the second of","B-1":"B one","10-ton":"ten ton"},open("audio/spoken.json","w"))
json.dump({"iran":"IH R AA N","karachi":"K ER AA CH IY","cairo":"K AY R OW","terminal":"T ER M AH N AH L","tankers":"T AE NG K ER Z","iran's":"IH R AA N Z"},open("audio/pron.json","w"))
json.dump({"tail":1.5},open("conf.json","w")); json.dump(["missile","missile.","mistake.","terminal?","dark.","petrol,","bread","burns.","Iran","Karachi.","London.","Cairo.","stop.","targets."],open("audio/yellow.json","w"))
