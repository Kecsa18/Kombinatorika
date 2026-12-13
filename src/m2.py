# -*- coding: utf-8 -*-
"""2. modul: sorba rendezés."""
from itertools import permutations, product
import lib
from lib import F, C, cnt, arr, adj, words, only, ndistinct, ask, choose, reveal, note, adv, card, ex, blocks, slots, frac

# ---------------- tananyag ----------------
c1 = ("<h3>Hányféle sorrendben állhatnak?</h3><p>Három barát – Anna, Bence, Csilla – egymás mellé ül a moziban. Gyűjtsd össze az összes ülésrendet! Figyeld meg, hogyan fogy a választék helyről helyre.</p>"
      + lib.collector("m2a", ["Anna", "Bence", "Csilla"], 3, intro="Koppints a nevekre az ülés sorrendjében.", title="Ülésrend-gyűjtő")
      + reveal("Miért éppen 6?", [
          "Az <b>első székre</b> bárki leülhet: 3 lehetőség.",
          "A <b>második székre</b> már csak a két maradék ember egyike: 2 lehetőség, bárki ült is az elsőre.",
          "A <b>harmadik székre</b> egyetlen ember maradt: 1 lehetőség.",
          "A szorzási elv szerint: <b>3 · 2 · 1 = 6</b> ülésrend.",
          "Négy embernél ugyanígy: 4 · 3 · 2 · 1 = 24. Az n embernél: n · (n − 1) · … · 2 · 1."])
      + note("Elnevezés", "n <b>különböző</b> elem egy sorba rendezését az elemek <b>permutációjának</b> nevezzük. A sorrendek száma: n · (n − 1) · … · 2 · 1.")
      + ask("Öt ember hányféle sorrendben állhat be egy sorba?", 120, "5 · 4 · 3 · 2 · 1 = 120.")
      + lib.collector("m2b", ["A", "B", "C", "D"], 4, intro="Négy betű: gyűjtsd össze mind a 24 sorrendet, vagy kérd el, és figyeld meg a csoportokat! Minden kezdőbetűhöz ugyanannyi tartozik.", title="Négy betű, 24 sorrend", tag="Kihívás")
      )

c2 = (note("Definíció", "Az első n pozitív egész szám szorzata <b>n faktoriális</b>: <b>n! = 1 · 2 · 3 · … · n</b>. Megállapodás szerint <b>0! = 1</b> és 1! = 1.")
      + card("Faktoriális-nagyító", '<div class="row"><label for="m2fn">n =</label><input type="range" id="m2fn" min="1" max="15" value="5"><output id="m2fo" class="timer">5</output></div><p class="eq" id="m2fx"></p><div class="kv"><div><small>Értéke</small><b id="m2fv"></b></div><div><small>Ha másodpercenként egy sorrendet írsz le</small><b id="m2ft"></b></div></div>', "Csúszka")
      + "<h3>A legfontosabb fogás: egyszerűsítés</h3><p>Nagy faktoriálisokat nem szorzunk ki. Mivel n! = n · (n − 1)!, a tört nagy része kiesik:</p>"
      + "<p class='eq'>" + frac("8!", "6!") + " = " + frac('8 · 7 · <span class="cancel">6!</span>', '<span class="cancel">6!</span>') + " = 56</p>"
      + ask("Mennyi 10! / 8!?", 90, "10! / 8! = 10 · 9 = 90.")
      + ask("Mennyi 6! / (4! · 2!)?", 15, "6 · 5 / 2 = 15.")
      + choose("Melyik igaz minden pozitív egész n-re?", [
          ("(n + 1)! = (n + 1) · n!", True, "Igen: az (n + 1) tényezős szorzat az n! és az (n + 1) szorzata."),
          ("(2n)! = 2 · n!", False, "Próbáld n = 3-mal: 6! = 720, de 2 · 3! = 12."),
          ("(n + 2)! = n! + 2", False, "n = 1: 3! = 6, de 1! + 2 = 3."),
          ("n! / (n − 1)! = 1", False, "Az eredmény n, nem 1.")])
      + adv("Miért legyen 0! = 1?", "<p>Az n! = n · (n − 1)! összefüggést n = 1-re is szeretnénk megtartani: 1! = 1 · 0!, ebből 0! = 1. Szemléletesen: az üres halmaz elemeit pontosan egyféleképpen lehet „sorba rakni” – sehogy sem teszünk semmit.</p>")
      )

c3 = ("<p>Az ANNA szóban két A és két N van. Ha a betűkártyákat felcserélnéd, a két A cseréjét senki nem venné észre.</p>"
      + card("Összeolvasztó labor", '<div class="row" id="m2an"></div><div class="row"><button type="button" class="btn warm" id="m2am" aria-pressed="false">Az azonos betűk legyenek egyformák</button></div><p class="eq" id="m2ae"></p><p class="msg" id="m2am2"></p><div class="gridlist" id="m2ag"></div>', "Kísérlet")
      + reveal("A gondolatmenet: AAB három betűje", [
          "Képzeld el, hogy a két A-t megszámozzuk: A<sub>1</sub>, A<sub>2</sub>, B. Ez három különböző elem, tehát 3! = 6 sorrend.",
          "Töröljük a számokat. Az A<sub>1</sub>A<sub>2</sub>B és az A<sub>2</sub>A<sub>1</sub>B most ugyanaz: AAB.",
          "Minden valódi szót <b>2! = 2</b>-szer számoltunk (ennyiféleképpen cserélhető a két A).",
          "Ezért a különböző szavak száma 3! / 2! = <b>3</b>: AAB, ABA, BAA."])
      + note("Szabály azonos elemekre", "Ha n elem között van k egyforma, egy másik fajtából l egyforma stb., a különböző sorrendek száma <b>n! / (k! · l! · …)</b>. Ez az <b>ismétléses permutáció</b>. Középszinten elég, ha érted a gondolatot: <i>kiszámoljuk különbözőnek, majd osztunk a fölösleges cserék számával</i>.")
      + ask("Hány különböző „szó” rakható ki a BARBAR szó betűiből? (6 betű: B, B, A, A, R, R)", 90, "6! / (2! · 2! · 2!) = 720 / 8 = 90.")
      + adv("A képlet bizonyítása", "<p>Jelölje x a különböző sorrendek számát. Ha a k egyforma elemet megkülönböztetjük, minden sorrendből k! darab lesz; ha az l egyformát is, ezekből újabb l! darab. A végén n különböző elem van, tehát x · k! · l! · … = n!, ebből x = n! / (k! · l! · …).</p>")
      )

c4 = ("<p>A vizsgán ritkán kérdezik „csak úgy” a sorrendek számát. Szinte mindig van kikötés. Itt a négy betű mind a 24 sorrendje: válaszd ki a feltételt, és nézd meg, mi marad.</p>"
      + card("24 sorrend egy képernyőn", '<div class="row" id="m2cb"></div><p class="msg" id="m2cm"></p><div class="gridlist" id="m2cg"></div>', "Feltétel-szűrő")
      + "<h3>Három bevált módszer</h3>"
      + note("1. A kötött helyet töltsd be először", "Ha valakinek adott helyen kell állnia, ültesd le, és a többieket rendezd sorba: A az első helyen → 1 · 3! = 6.")
      + note("2. Ragaszd össze, akik egymás mellett vannak", "A és B egy <b>blokk</b>: a blokk, C és D sorrendje 3!, a blokkon belül 2! csere. Összesen 3! · 2! = 12.", "warm")
      + blocks([["A", "B"], "C", "D"])
      + note("3. „Nem egymás mellett”: vond ki a rosszat", "Összes mínusz egymás melletti: 4! − 12 = 12. Ez a <b>komplementer</b> módszer.", "lav")
      + ask("Hat ember ül egy padon. Hány olyan ülésrend van, amelyben Kati és Laci egymás mellett ül?", 240, "A páros egy blokk: 5! · 2 = 240.")
      + adv("Rés-módszer: több elem ne legyen egymás mellett", "<p>Ha például 3 fiú közül semelyik kettő sem állhat egymás mellett 4 lány között: először állítsuk sorba a lányokat (4! = 24), ez 5 rést hoz létre (a szélek is). A három fiút három <i>különböző</i> résbe tesszük: 5 · 4 · 3 = 60. Összesen 24 · 60 = 1440.</p>")
      + adv("Kerek asztal", "<p>Ha csak a szomszédság számít, a körbeforgatott ülésrendek azonosak. n ember n-féle forgatása ugyanazt az elrendezést adja, ezért a számuk n! / n = (n − 1)!.</p>")
      )

JS = r"""
const {$,$$,el,msg,fmt}=K;
const fact=n=>{let r=1;for(let i=2;i<=n;i++)r*=i;return r};
function dur(s){if(s<60)return s+' másodperc';if(s<3600)return (s/60).toFixed(0)+' perc';if(s<86400)return (s/3600).toFixed(1).replace('.',',')+' óra';if(s<31557600)return (s/86400).toFixed(1).replace('.',',')+' nap';return fmt(Math.round(s/31557600))+' év'}
function fx(){const n=+$('m2fn').value;$('m2fo').textContent=n;$('m2fx').textContent=n+'! = '+Array.from({length:n},(_,i)=>n-i).join(' · ')+(n>1?'':'');$('m2fv').textContent=fmt(fact(n));$('m2ft').textContent=dur(fact(n))}
$('m2fn').addEventListener('input',fx);fx();
/* anagramma */
const COL=['#f4b184','#a9d0bd','#c9bbe4','#f2d58a'];
let word='AAB',merged=false;
function perms(a){if(a.length<2)return [a];const out=[];a.forEach((x,i)=>perms(a.slice(0,i).concat(a.slice(i+1))).forEach(p=>out.push([x,...p])));return out}
function ana(){
  const letters=[...word],uniq=[...new Set(letters)],seen={};
  const tagged=letters.map(c=>{seen[c]=(seen[c]||0)+1;return{c,k:seen[c],m:letters.filter(x=>x===c).length}});
  let list=perms(tagged);const all=list.length;
  if(merged){const s=new Set();list=list.filter(p=>{const k=p.map(t=>t.c).join('');if(s.has(k))return false;s.add(k);return true})}
  $('m2ag').innerHTML=list.map(p=>'<span>'+p.map(t=>'<span class="tok" style="background:'+COL[uniq.indexOf(t.c)%4]+'">'+t.c+(!merged&&t.m>1?'<sub>'+t.k+'</sub>':'')+'</span>').join('')+'</span>').join('');
  const rep=uniq.map(c=>letters.filter(x=>x===c).length).filter(k=>k>1);
  $('m2ae').textContent=merged?(rep.length?letters.length+'! / ('+rep.map(k=>k+'!').join(' · ')+') = '+all+' / '+(all/list.length)+' = '+list.length:letters.length+'! = '+list.length):letters.length+'! = '+all;
  msg($('m2am2'),merged?(rep.length?'Minden szó '+(all/list.length)+' színes változatból olvadt össze.':'Nincs egyforma betű, semmi nem olvad össze.'):'Most a számozott betűket különbözőnek tekintjük.');
}
['AAB','ABC','ANNA','ALMA','AAAB'].forEach(w=>{const b=el('button',{type:'button',class:'btn','aria-pressed':w===word},w);$('m2an').appendChild(b);b.onclick=()=>{word=w;$$('#m2an button').forEach(x=>x.setAttribute('aria-pressed',x===b));ana()}});
$('m2am').onclick=()=>{merged=!merged;$('m2am').setAttribute('aria-pressed',merged);ana()};ana();
/* feltételek */
const P4=perms(['A','B','C','D']).map(p=>p.join(''));
const col={A:'#f4b184',B:'#a9d0bd',C:'#c9bbe4',D:'#f2d58a'};
$('m2cg').innerHTML=P4.map(p=>'<span>'+[...p].map(c=>'<span class="tok" style="background:'+col[c]+'">'+c+'</span>').join('')+'</span>').join('');
const next=(p,a,b)=>Math.abs(p.indexOf(a)-p.indexOf(b))===1;
[['mind',p=>true,'4! = 24 sorrend.'],['A az első',p=>p[0]==='A','1 · 3! = 6'],['A az első vagy az utolsó',p=>p[0]==='A'||p[3]==='A','2 · 3! = 12'],['A és B egymás mellett',p=>next(p,'A','B'),'Blokk: 3! · 2 = 12'],['A és B nem egymás mellett',p=>!next(p,'A','B'),'Komplementer: 24 − 12 = 12'],['A valahol B előtt',p=>p.indexOf('A')<p.indexOf('B'),'Szimmetria: a sorrendek felében A van előbb, 24 / 2 = 12'],['A és B a két szélen',p=>'AB'.includes(p[0])&&'AB'.includes(p[3]),'2 · 1 (szélek) · 2 · 1 (belül) = 4']].forEach(([name,f,why],i)=>{
  const b=el('button',{type:'button',class:'btn','aria-pressed':i===0},name);$('m2cb').appendChild(b);
  b.onclick=()=>{let n=0;$$('#m2cg > span').forEach((s,k)=>{const on=f(P4[k]);if(on)n++;s.classList.toggle('lit',on&&i>0);s.classList.toggle('dim',!on)});$$('#m2cb button').forEach(x=>x.setAttribute('aria-pressed',x===b));msg($('m2cm'),'<b>'+n+'</b> sorrend. '+why)};
  if(i===0)b.click();
});
"""

# ---------------- mintapéldák ----------------
def five(t):
    return cnt(permutations("ABCDE"), t)

assert arr(5, lambda t: t[2] == 0) == 24
assert arr(7, lambda t: all(max(t.index(i) for i in g) - min(t.index(i) for i in g) == len(g) - 1 for g in ((0, 1, 2), (3, 4, 5, 6)))) == 288
assert arr(6, lambda t: adj(t, 0, 1)) == 240 and arr(6) - 240 == 480
assert cnt(permutations("01234"), lambda t: t[0] != "0") == 96 and cnt(permutations("01234"), lambda t: t[0] != "0" and t[4] in "024") == 60
assert ndistinct("PPPKKZ") == 60 and arr(5, lambda t: adj(t, 0, 1)) == 48

E = [
 ex("Családi fotó", "kötött hely", "Öttagú család áll egy sorba a fényképezéshez. A nagymama mindenképpen középre kerül. Hányféle sorrend lehetséges?",
    ["A kötött helyet töltjük be először: a nagymama a 3. helyre, 1-féleképpen.", "A maradék 4 ember a maradék 4 helyre: 4!."], "1 · 4! = 24",
    "Ha 5!-t számolsz, a nagymamát is bárhová engeded.", slots([("4", "1. hely"), ("3", "2. hely"), ("1", "nagymama"), ("2", "4. hely"), ("1", "5. hely")], "24")),
 ex("Könyvek tárgyak szerint", "blokkok", "Egy polcra 3 különböző matematikakönyvet és 4 különböző regényt teszünk úgy, hogy az azonos fajtájúak egymás mellé kerüljenek. Hány sorrend van?",
    ["Két blokk: matek és regény. A blokkok sorrendje: 2!.", "A matekkönyvek egymás közt: 3!.", "A regények egymás közt: 4!."], "2! · 3! · 4! = 2 · 6 · 24 = 288",
    "A blokkok sorrendjének (2!) elfelejtése felezi az eredményt.", blocks([["M", "M", "M"], ["R", "R", "R", "R"]])),
 ex("Hegymászók libasorban", "egymás mellett és nem", "Hat hegymászó halad libasorban. Péter és Pali közvetlenül egymás mögött szeretne menni. a) Hány sorrend felel meg? b) Hány sorrendben NEM közvetlenül egymás mögött mennek?",
    ["Péter és Pali egy blokk, így 5 „elemet” rendezünk: 5! = 120.", "A blokkon belül Péter vagy Pali megy elöl: 2.", "b) Az összes sorrend 6! = 720, ebből kivonjuk a jókat."], "a) 5! · 2 = 240 &nbsp;&nbsp; b) 720 − 240 = 480",
    "A blokkon belüli két sorrend kimarad, és 120 jön ki.", blocks([["Pé", "Pa"], "C", "D", "E", "F"]), exam="Típus: 2025. májusi érettségi"),
 ex("Nullával nem kezdünk", "esetek", "A 0, 1, 2, 3, 4 számjegyek mindegyikét egyszer felhasználva a) hány ötjegyű szám készíthető? b) ezek közül hány páros?",
    ["a) Az első helyre 4 jegy (a 0 nem), utána 4!: 4 · 24 = 96.", "b) 1. eset: a szám 0-ra végződik: a maradék 4 jegy bármilyen sorrendben: 4! = 24.", "2. eset: 2-re vagy 4-re végződik (2 lehetőség), az első helyre nem 0 és nem az utolsó: 3, a közepe 3!: 2 · 3 · 6 = 36.", "A két eset kizárja egymást: összeadunk."], "96, illetve 24 + 36 = 60",
    "A páros esetet egy szorzattal (3 · 96/5) nem lehet elintézni, mert a 0 külön viselkedik."),
 ex("Gyöngysor egy zsinóron", "azonos elemek", "Egy egyenes zsinórra 3 piros, 2 kék és 1 zöld gyöngyöt fűzünk. Az azonos színűek egyformák, a zsinór két vége meg van különböztetve. Hányféle sor készülhet?",
    ["Ha mind különböző lenne: 6! = 720.", "A 3 piros egymás közti cseréi (3! = 6) és a 2 kék cseréi (2! = 2) nem látszanak.", "Osztunk: 720 / (6 · 2)."], frac("6!", "3! · 2! · 1!") + " = 60",
    "Az osztás helyett kivonni (720 − 6 − 2) – a cserék szorzódnak a sorrendekkel.", blocks(["P", "P", "P", "K", "K", "Z"])),
 ex("Mekkora az esély?", "valószínűség sorrendekkel", "Az A, B, C, D, E betűkártyákat véletlenszerűen sorba rakjuk. Mekkora a valószínűsége, hogy az A és a B egymás mellé kerül?",
    ["Összes sorrend: 5! = 120, mind egyformán valószínű.", "Kedvező: A és B blokk: 4! · 2 = 48.", "Osztjuk a kedvezőt az összessel."], "p = 48 / 120 = 0,4",
    "Ha a kedvező esetekben a betűket megkülönbözteted, az összesben is meg kell különböztetni.", blocks([["A", "B"], "C", "D", "E"])),
]

# ---------------- gyakorló ----------------
def alt(t, boys):
    s = [x in boys for x in t]
    return all(s[i] != s[i + 1] for i in range(len(s) - 1))

P = [
 (0, "A pad", "Négy barát ül le egy padra egymás mellé. Hányféle sorrendben ülhetnek?", 24, arr(4),
  "Gondolj a helyekre balról jobbra.|Az első helyre 4, a másodikra 3 ember jöhet.|4 · 3 · 2 · 1.", "4! = <b>24</b>.", "A 4 · 4 = 16 azt engedné, hogy valaki két helyen üljön.", "Rögzítsd, ki ül a bal szélen: mindegyikhez 6 sorrend, 4 · 6 = 24.", {16: "Aki már leült, nem ülhet le még egyszer.", 10: "A helyek lehetőségeit szorozni kell, nem összeadni."}),
 (0, "Könyvespolc", "Öt különböző könyvet teszünk egymás mellé a polcra. Hányféle sorrend lehetséges?", 120, arr(5),
  "Öt különböző elemet rendezel sorba.|Ez 5 faktoriális.|5 · 4 · 3 · 2 · 1.", "5! = <b>120</b>.", "", "4 könyvnél 24 sorrend; az ötödik 5 helyre szúrható be: 24 · 5.", {25: "Nem 5 · 5: minden lépésben eggyel fogy a választék.", 15: "Ez az 1-től 5-ig terjedő számok összege; itt szorozni kell."}),
 (0, "Egyszerűsíts!", "Mennyi 7! / 5! értéke?", 42, F(7) // F(5),
  "Ne számold ki a 7!-t.|7! = 7 · 6 · 5!|Az 5! kiesik.", "7! / 5! = 7 · 6 = <b>42</b>.", "A törtet nem lehet „faktoriálison belül” egyszerűsíteni: 7!/5! ≠ (7/5)!.", "5040 / 120 = 42.", {2: "A (7 − 5)! = 2 hibás gondolat: a faktoriálisok hányadosa nem a különbség faktoriálisa."}),
 (0, "Futóverseny", "Hat futó versenyez, holtverseny nincs. Hányféle lehet a teljes befutási sorrend?", 720, arr(6),
  "Az első helyezett 6-féle lehet.|A második már csak 5-féle.|6!", "6! = <b>720</b>.", "", "5 futónál 120, a hatodik 6 helyre érkezhet: 120 · 6.", {36: "A 6 · 6 nem sorrend: a helyek száma 6, mindegyiken más futó áll."}),
 (0, "Három betű", "A BOR szó betűiből hány különböző, nem feltétlenül értelmes hárombetűs „szó” rakható ki, ha minden betűt egyszer használunk?", 6, len(words("BOR")),
  "Három különböző betű.|Írd fel ábécérendben.|3!", "BOR, BRO, OBR, ORB, RBO, ROB: <b>6</b>.", "", "Két-két szó kezdődik mindegyik betűvel.", {27: "Minden betű pontosan egyszer szerepelhet."}),
 (0, "ANNA", "Hány különböző „szó” rakható ki az ANNA szó összes betűjéből?", 6, len(words("ANNA")),
  "Van-e egyforma betű?|A két A és a két N cseréje nem ad új szót.|4! / (2! · 2!).", "24 / (2 · 2) = <b>6</b>: AANN, ANAN, ANNA, NAAN, NANA, NNAA.", "A 24 minden szót négyszer számol.", "A két A helyét választjuk ki a 4 helyből: 6-féle.", {24: "Az egyforma betűk cseréje nem látszik.", 12: "Mindkét betűpár miatt osztani kell 2-vel."}),
 (0, "Piros és kék golyók", "3 egyforma piros és 2 egyforma kék golyót sorba rakunk. Hányféle színsorrend lehet?", 10, ndistinct("PPPKK"),
  "5 golyó, de nem mind különböző.|5! sorrendet számolnál, ha meg lennének számozva.|Oszd el 3!-sal és 2!-sal.", "5! / (3! · 2!) = 120 / 12 = <b>10</b>.", "Az 5! = 120 minden sorrendet 12-szer számol.", "Elég megmondani, melyik 2 helyre kerül kék: 4 + 3 + 2 + 1 = 10.", {120: "A golyók egyformák: a cseréjük nem ad új sorrendet.", 6: "Ellenőrizd a nevezőt: 3! · 2! = 12."}),
 (0, "Faktoriális-összeg", "Mennyi 0! + 1! + 2! + 3! + 4! értéke?", 34, sum(F(k) for k in range(5)),
  "Számold ki külön mindegyiket.|0! megállapodás szerint nem 0.|1 + 1 + 2 + 6 + 24.", "1 + 1 + 2 + 6 + 24 = <b>34</b>.", "A 0! = 0 tévedés 33-at ad.", "", {33: "0! = 1, nem 0.", 10: "Faktoriálisokat adsz össze, nem magukat a számokat."}),
 (1, "Anna az első", "Hat diák sorban áll a büfénél, Anna mindenképpen az első. Hány sorrend lehetséges?", 120, arr(6, lambda t: t[0] == 0),
  "Anna helye adott.|Hány diákot kell még sorba állítani?|5!", "Anna 1-féleképpen, a többiek 5! = <b>120</b>.", "", "Szimmetria: mind a 6 diák ugyanolyan gyakran első: 720 / 6.", {720: "Ez az összes sorrend, Anna kikötése nélkül."}),
 (1, "Matekkönyvek egymás mellett", "Öt különböző könyv között két matematikakönyv van. Hány olyan sorrend van, amelyben a két matekkönyv egymás mellett áll?", 48, arr(5, lambda t: adj(t, 0, 1)),
  "Ragaszd össze a két matekkönyvet.|Hány „elemet” rendezel most?|4! sorrend, és a blokkon belül még 2.", "4! · 2 = <b>48</b>.", "A blokkon belüli cserét elfelejtve 24 jön ki.", "A blokk bal széle 4 helyen lehet, a könyvek 2-féleképpen, a többi 3!: 4 · 2 · 6.", {24: "A két matekkönyv egymáshoz képest is felcserélhető."}),
 (1, "Matekkönyvek külön", "Az előző öt könyv közül a két matematikakönyv ne álljon egymás mellett. Hány ilyen sorrend van?", 72, arr(5, lambda t: not adj(t, 0, 1)),
  "Számold meg az összes sorrendet.|Vond ki a rosszakat.|120 − 48.", "5! − 4! · 2 = 120 − 48 = <b>72</b>.", "", "Rés-módszer: a 3 másik könyv 3! = 6, a 4 résből kettőbe a matekkönyvek: 4 · 3 = 12; 6 · 12 = 72.", {96: "Az egymás melletti esetek száma 48, nem 24.", 48: "Ez az egymás melletti esetek száma."}),
 (1, "Felváltva", "3 lány és 3 fiú áll egy sorba úgy, hogy fiúk és lányok felváltva következnek. Hány sorrend lehetséges?", 72, arr(6, lambda t: alt(t, (0, 1, 2))),
  "Kétféle minta van: fiúval vagy lánnyal kezdődik.|Egy mintában a fiúk 3!, a lányok 3! sorrendben.|2 · 3! · 3!", "2 · 6 · 6 = <b>72</b>.", "Csak az egyik kezdést számolva 36 jön ki.", "", {36: "A sor fiúval is, lánnyal is kezdődhet.", 720: "Ez a feltétel nélküli sorrendek száma."}),
 (1, "Négyjegyű számok", "A 0, 1, 2, 3 számjegyek mindegyikét egyszer használva hány négyjegyű szám írható fel?", 18, cnt(permutations("0123"), lambda t: t[0] != "0"),
  "Melyik jegy nem állhat az első helyen?|Az első helyre 3 lehetőség.|3 · 3!", "3 · 3 · 2 · 1 = <b>18</b>.", "A 4! = 24 a 0-val kezdődőket is számolja.", "24 − 6 = 18.", {24: "A 0123 nem négyjegyű szám."}),
 (1, "Páros ötjegyűek", "Az 1, 2, 3, 4, 5 mindegyikét egyszer használva hány páros ötjegyű szám írható fel?", 48, cnt(permutations("12345"), lambda t: t[4] in "24"),
  "Melyik hely a kötött?|Az utolsó jegy 2 vagy 4.|2 · 4!", "2 · 24 = <b>48</b>.", "", "Az öt utolsó jegy közül 2 páros: 120 · 2/5.", {60: "A páros és páratlan számok nem egyforma sokan vannak.", 120: "Ez az összes ötjegyű."}),
 (1, "MATEK", "A MATEK szó betűiből hány olyan „szó” rakható ki, amelyben a két magánhangzó (A, E) egymás mellett áll?", 48, cnt(words("MATEK"), lambda w: abs(w.index("A") - w.index("E")) == 1),
  "Ragaszd össze az A-t és az E-t.|4 elemet rendezel.|A blokk kétféle lehet: AE vagy EA.", "4! · 2 = <b>48</b>.", "Csak az AE blokkot számolva 24.", "120 sorrendből a két magánhangzó helypárja 10-féle, ebből 4 szomszédos: 120 · 4/10.", {24: "Az EA sorrend is jó."}),
 (1, "BANÁN", "Hány különböző „szó” rakható ki a BANÁN szó betűiből? (Az A és az Á különböző betű.)", 60, len(words("BANÁN")),
  "Hány betű egyforma?|Csak a két N egyforma.|5! / 2!", "120 / 2 = <b>60</b>.", "Az A és az Á összemosása 30-at ad.", "", {30: "Az A és az Á két külön betű.", 120: "A két N cseréje nem ad új szót."}),
 (1, "Zászlók", "Egy kötélre 4 egyforma piros és 3 egyforma fehér zászlót tűzünk egymás mellé. Hányféle sorozat lehet?", 35, ndistinct("PPPPFFF"),
  "7 elem, két fajta.|7! / (4! · 3!)|Egyszerűsítsd 4!-sal: 7 · 6 · 5 / 6.", "7! / (4! · 3!) = 7 · 6 · 5 / 6 = <b>35</b>.", "A 7! = 5040 az egyforma zászlókat megkülönbözteti.", "", {5040: "Az azonos színű zászlók egyformák.", 210: "A 3! = 6-tal még osztani kell."}),
 (1, "Koncertprogram", "Egy zenekar 6 dalt játszik. A nyitószám és a záródal már eldőlt (két adott dal). Hányféle lehet a program?", 24, arr(6, lambda t: t[0] == 0 and t[5] == 1),
  "Két hely foglalt.|Hány dal sorrendje nyitott?|4!", "4! = <b>24</b>.", "", "", {48: "A nyitó és a záró dal nem cserélhető fel: a feladat rögzítette őket.", 720: "A két rögzített dal nem mozoghat."}),
 (2, "Hány könyv?", "Néhány különböző könyvet 120-féleképpen lehet sorba rakni. Hány könyv van?", 5, only(n for n in range(1, 12) if F(n) == 120),
  "n könyv n!-féleképpen rakható sorba.|Melyik faktoriális 120?|Számold ki sorban: 1, 2, 6, 24, …", "n! = 120, és 5! = 120, tehát <b>n = 5</b>.", "", "", {4: "4! = 24.", 6: "6! = 720."}),
 (2, "Faktoriális-egyenlet", "Melyik pozitív egész n-re igaz, hogy (n + 1)! / n! = 9?", 8, only(n for n in range(1, 30) if F(n + 1) // F(n) == 9),
  "Írd fel (n + 1)!-t n! segítségével.|(n + 1)! = (n + 1) · n!|n + 1 = 9.", "A tört értéke n + 1, tehát <b>n = 8</b>.", "", "9! / 8! = 9.", {9: "A tört értéke n + 1, nem n."}),
 (2, "Másodfokú lesz", "Oldd meg a pozitív egészek körében: n! / (n − 2)! = 56. Mennyi n?", 8, only(n for n in range(2, 30) if F(n) // F(n - 2) == 56),
  "Egyszerűsíts (n − 2)!-sal.|n(n − 1) = 56|n² − n − 56 = 0", "n² − n − 56 = 0 → n = 8 vagy n = −7. Az alaphalmazban <b>n = 8</b>.", "A negatív gyök elfogadása.", "8 · 7 = 56.", {-7: "A faktoriális csak nemnegatív egészekre értelmezett.", 28: "n! / (n − 2)! = n(n − 1), nem 2n."}),
 (2, "Még egy egyenlet", "Melyik n természetes számra (n ≥ 1) igaz: (n + 1)! / (n − 1)! = 110?", 10, only(n for n in range(1, 40) if F(n + 1) // F(n - 1) == 110),
  "Mi marad a törtből?|(n + 1) · n = 110|n² + n − 110 = 0", "n(n + 1) = 110 → n = 10 vagy n = −11; a megoldás <b>n = 10</b>.", "Az (n + 1)n helyett n(n − 1)-et írni: az n = 11-et ad.", "11! / 9! = 11 · 10.", {11: "A két szorzótényező n + 1 és n."}),
 (2, "Nulla a végén", "Az {1; 2; …; 12} halmaz hány n elemére végződik n! nullára?", 8, cnt(range(1, 13), lambda n: F(n) % 10 == 0),
  "Mitől lesz egy szorzat osztható 10-zel?|Kell benne 2 és 5 tényező.|Az 5 először 5!-ban jelenik meg.", "n ≥ 5 esetén n! tartalmazza a 2 és az 5 tényezőt: n = 5, …, 12, azaz <b>8</b> szám.", "", "4! = 24 még nem, 5! = 120 már nullára végződik.", {12: "Az 1!, 2!, 3!, 4! nem végződik nullára.", 2: "Azt kérdezzük, hány n jó, nem a nullák számát."}),
 (2, "Hány fehér golyó?", "2 egyforma piros és néhány egyforma fehér golyót éppen 28-féle színsorrendben lehet egy sorba rakni. Hány fehér golyó van?", 6, only(n for n in range(1, 30) if ndistinct("PP" + "F" * n) == 28),
  "n fehér esetén (n + 2) golyó van.|(n + 2)! / (2! · n!) = 28|(n + 2)(n + 1) = 56", "(n + 2)(n + 1) / 2 = 28 → n² + 3n − 54 = 0 → n = 6 vagy n = −9. Tehát <b>6</b> fehér golyó.", "Az összes golyó számát (8) válaszolni.", "8 helyből 2 a pirosaké: 28.", {8: "Ez az összes golyó; a fehérek száma a kérdés.", -9: "Golyók száma nem lehet negatív."}),
 (3, "Kerek asztal", "Öt ember ül egy kerek asztalhoz. Két ülésrend azonos, ha forgatással egymásba vihető. Hány különböző ülésrend van?", 24, len({min(p[i:] + p[:i] for i in range(5)) for p in permutations(range(5))}),
  "Forgatással egy ülésrendből hány „sornézet” keletkezik?|Mind az 5 forgatás ugyanaz az ülésrend.|5! / 5", "5! / 5 = 4! = <b>24</b>.", "Az 5! = 120 minden ülésrendet ötször számol.", "Ültess le valakit fix helyre, a többi 4 ember 4! sorrendben.", {120: "A forgatással egymásba vihetők egyformák.", 12: "A tükörképek itt különbözőnek számítanak."}),
 (3, "Fiúk külön", "4 lány és 3 fiú áll egy sorba úgy, hogy két fiú soha nem kerül egymás mellé. Hány sorrend van?", 1440, arr(7, lambda t: all(not (t[i] < 3 and t[i + 1] < 3) for i in range(6))),
  "Először állítsd sorba a lányokat.|A 4 lány körül 5 hely (rés) van.|A 3 fiú 3 különböző résbe: 5 · 4 · 3.", "4! · (5 · 4 · 3) = 24 · 60 = <b>1440</b>.", "A 7! − (egy blokkos) kivonás hibás: a „nincs két szomszédos” ellentéte nem csak a 3 fős blokk.", "", {4320: "Ez csak azt zárja ki, hogy mindhárom fiú egyszerre legyen egymás mellett.", 144: "A fiúk 5 résből választhatnak, nem csak 3-ból."}),
 (3, "30 000-nél nagyobb", "Az 1, 2, 3, 4, 5 mindegyikét egyszer használva hány 30 000-nél nagyobb ötjegyű szám írható fel?", 72, cnt(permutations("12345"), lambda t: int("".join(t)) > 30000),
  "Melyik jegy dönti el a nagyságot?|Az első jegy 3, 4 vagy 5.|3 · 4!", "3 · 24 = <b>72</b>.", "", "120 · 3/5 = 72.", {120: "Az 1-gyel és 2-vel kezdődők kisebbek."}),
 (3, "Hányadik a sorban?", "Az 1, 2, 3, 4 jegyekből (mindegyik egyszer) készült négyjegyű számokat növekvő sorrendbe írjuk. Hányadik a 3142?", 14, sorted(permutations("1234")).index(tuple("3142")) + 1,
  "Hány szám kezdődik 1-gyel, illetve 2-vel?|Kezdőjegyenként 6 szám.|A 3-mal kezdődők között: 3124, 3142, …", "6 + 6 = 12 szám kisebb 3-as kezdet előtt, utána 3124, 3142: a <b>14.</b>", "", "Sorold fel a 3-assal kezdődőket.", {13: "A 3142 előtt a 3124 is áll.", 12: "Ennyi szám kezdődik 1-gyel vagy 2-vel."}),
 (3, "Az összes szám összege", "Mennyi az 1, 2, 3, 4 jegyekből (mindegyik egyszer) készíthető összes négyjegyű szám összege?", 66660, sum(int("".join(p)) for p in permutations("1234")),
  "Ne add össze a 24 számot egyenként.|Az egyesek helyén melyik jegy hányszor áll?|Mindegyik 6-szor: helyiértékenként 6 · (1+2+3+4).", "Minden helyiértéken 6 · 10 = 60; 60 · (1000 + 100 + 10 + 1) = <b>66 660</b>.", "A helyiértékek elhagyása (240).", "A számok átlaga 2777,5, és 24 · 2777,5 = 66 660.", {240: "A jegyek helyiértéke is számít."}),
 (3, "MISSISSIPPI", "Hány különböző „szó” rakható ki a MISSISSIPPI betűiből?", 34650, ndistinct("MISSISSIPPI"),
  "Számold össze a betűket: M, I, S, P.|M: 1, I: 4, S: 4, P: 2.|11! / (4! · 4! · 2!)", "11! / (4! · 4! · 2!) = 39 916 800 / 1152 = <b>34 650</b>.", "Valamelyik betű ismétlődésének kihagyása.", "Helyeket választunk: M 11, S C(10,4) = 210, I C(6,4) = 15, P 1: 11 · 210 · 15.", {69300: "A két P cseréjével is osztani kell."}),
]

Q = [
 (0, "Mennyi 4! értéke?", None, 24, "4 · 3 · 2 · 1 = 24."),
 (0, "Mennyi 9! / 7!?", None, 72, "9 · 8 = 72."),
 (0, "Melyik állítás hamis?", ["0! = 1", "5! = 5 · 4!", "6! / 3! = 2!", "3! + 3! = 12"], 2, ["Ez igaz megállapodás szerint.", "Igaz.", "Hamis: 6!/3! = 6 · 5 · 4 = 120.", "Igaz: 6 + 6 = 12."]),
 (1, "Hét kép egy sorban a falon: hányféle sorrend lehet?", None, 5040, "7! = 5040."),
 (1, "Melyik feladatra válasz a 6!?", ["6 különböző ember sorba állítása", "6 emberből kettő kiválasztása", "6 kocka feldobása", "6 egyforma golyó sorba rakása"], 0, ["Pontosan ez.", "Az 15.", "Az 6 a hatodikon.", "Az egyforma golyók csak 1 sorrendet adnak."]),
 (2, "Hány különböző sorrendje van az AABBB betűsornak?", None, 10, "5! / (2! · 3!) = 10."),
 (2, "Miért osztunk 2-vel az ALMA szó átrendezéseinél?", ["Mert két A van, és a cseréjük nem látszik.", "Mert a sorrend nem számít.", "Mert 4 betű fele 2.", "Mert a mássalhangzók száma 2."], 0, ["Pontosan.", "A sorrend nagyon is számít.", "Nem a betűk száma dönt.", "A különböző mássalhangzók nem okoznak ismétlést."]),
 (3, "Öt ember közül Zoli mindenképpen az utolsó. Hány sorrend van?", None, 24, "4! = 24."),
 (3, "Hat ember sorban, A és B egymás mellett: melyik a helyes számítás?", ["5!", "5! · 2", "6! − 2", "4! · 2"], 1, ["A blokkon belüli sorrend kimaradt.", "Blokk és belső csere.", "Ez nem követi a szerkezetet.", "A blokkal együtt 5 elem van."]),
 (3, "Négy ember sorban, A és B NEM egymás mellett. Hány sorrend?", None, 12, "24 − 12 = 12."),
 (3, "A 0, 5, 7 jegyek mindegyikét egyszer használva hány háromjegyű szám írható fel?", None, 4, "507, 570, 705, 750."),
 (2, "Melyikből lehet több különböző betűsort kirakni?", ["ABCD", "AABC", "AABB", "AAAB"], 0, ["4! = 24.", "12.", "6.", "4."]),
]

B = [
 ("Könyvek", "Hányféle sorrendben tehető a polcra 5 különböző könyv?", ["Az első helyre 5 könyv közül választok.", "A második helyre már csak 4 jöhet.", "Ezért 5 · 4 = 20 sorrend van."], 2,
  "A döntéssorozat nem ér véget a második helynél.", "5 · 4 · 3 · 2 · 1 = 120."),
 ("ANNA", "Hány szó rakható ki az ANNA betűiből?", ["Négy betűt rendezek sorba.", "Négy betű sorrendje 4!.", "Tehát 24 különböző szó van."], 1,
  "A 4! csak különböző elemekre igaz. Itt két-két betű egyforma.", "4! / (2! · 2!) = 6."),
 ("Egymás mellett", "Öten állnak sorba, Réka és Soma egymás mellett.", ["Rékát és Somát egy blokknak veszem.", "Így 4 elemet rendezek: 4! = 24.", "Ezzel kész is vagyok: 24 sorrend."], 2,
  "A blokkon belül két sorrend van: RS és SR.", "4! · 2 = 48."),
 ("Négyjegyű", "A 0, 1, 2, 3 mindegyikét egyszer használva hány négyjegyű szám írható?", ["Négy különböző jegyet rendezek sorba.", "Bármelyik kerülhet az első helyre.", "4! = 24 szám."], 1,
  "A 0 az első helyen nem ad négyjegyű számot.", "3 · 3! = 18."),
 ("Egyszerűsítés", "Oldd meg: n! / (n − 2)! = 30.", ["A faktoriálisjelet egyszerűsítem: n! / (n − 2)! = n / (n − 2).", "n / (n − 2) = 30, azaz n = 30n − 60.", "n = 60/29, nincs egész megoldás."], 0,
  "A faktoriális nem tényező, amit ki lehet húzni. n! = n · (n − 1) · (n − 2)!.", "n(n − 1) = 30, azaz n = 6."),
 ("Hányados", "Mennyi 7! / 4!?", ["A számláló 7!, a nevező 4!.", "Kivonom: 7 − 4 = 3.", "A tört tehát 3! = 6."], 1,
  "Faktoriálisok hányadosa nem a különbség faktoriálisa.", "7 · 6 · 5 = 210."),
]

SK = ["Faktoriális", "Sorba rendezés", "Azonos elemek", "Feltételek"]
CH = [
 lib.chapter("sorrend", "Sorrendek", "Hányféle sorrend van?", "Ha minden elemet fel kell használni, és számít, ki hányadik, <b>sorba rendezésről</b> beszélünk.", c1),
 lib.chapter("faktor", "Faktoriális", "A faktoriális", "Egy rövid jel egy hosszú szorzatra – és a vizsgán a leghasznosabb egyszerűsítési eszköz.", c2),
 lib.chapter("ismetlodo", "Azonos elemek", "Ha vannak egyformák", "Előbb úgy teszünk, mintha mind különbözne, aztán kijavítjuk a túlszámolást.", c3),
 lib.chapter("feltetel", "Feltételek", "Sorba rendezés feltételekkel", "Kötött hely, egymás mellett, nem egymás mellett: három módszer szinte mindent megold.", c4),
] + lib.std_chapters("m2", E, B, P, Q, SK, ["faktor", "sorrend", "ismetlodo", "feltetel"])

MOD = dict(key="m2", num=2, title="Sorba rendezés", short="Sorba rendezés",
           tagline="Ki hányadik? Permutációk, faktoriális, egyforma elemek és feltételek.",
           card="Permutáció, faktoriális, azonos elemek, egymás mellett és nem.", chapters=CH, js=JS)
