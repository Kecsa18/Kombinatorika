# -*- coding: utf-8 -*-
"""3. modul: kiválasztás, ha számít a sorrend."""
from itertools import permutations, product
import lib
from lib import V, cnt, only, ask, choose, reveal, note, adv, card, ex, slots, blocks, frac, table

c1 = ("<p>Nem mindig kell mindenkit sorba állítani. A dobogóra csak hárman férnek fel a nyolc futó közül, mégsem mindegy, ki melyik fokra.</p>"
      + lib.collector("m3a", ["Ada", "Bori", "Csabi", "Dani"], 2, title="Kapitány és helyettes", intro="Négy jelölt közül válassz <b>kapitányt</b> (első koppintás) és <b>helyettest</b> (második). Hány különböző páros lehet?")
      + reveal("Dobogó: 3 hely, 8 futó", [
          "Az aranyérmet 8 futó bármelyike megkaphatja.",
          "Az ezüstöt már csak a maradék 7 valamelyike.",
          "A bronzot a maradék 6 egyike.",
          "Szorzási elv: <b>8 · 7 · 6 = 336</b>. A szorzat pontosan annyi tényezős, ahány helyet töltünk be.",
          "Faktoriálissal: 8 · 7 · 6 = 8! / 5!, mert az 5 · 4 · 3 · 2 · 1 rész hiányzik."])
      + slots([("8", "arany"), ("7", "ezüst"), ("6", "bronz")], "336")
      + note("Ismétlés nélküli variáció", "n különböző elemből k darabot választunk ki úgy, hogy <b>számít a sorrend</b> (vagy a szerep), és egy elem <b>csak egyszer</b> szerepelhet: <b>n · (n − 1) · … · (n − k + 1) = n! / (n − k)!</b>")
      + ask("Egy 12 fős szakkör elnököt, titkárt és pénztárost választ. Hányféleképpen teheti?", 1320, "12 · 11 · 10 = 1320.")
      + adv("Miért n! / (n − k)!?", "<p>Az összes n elemet n! sorrendbe rendezhetjük. Ha csak az első k hely érdekel, a maradék n − k elem sorrendje mindegy: minden kiválasztást (n − k)!-szor számoltunk. Ezért n! / (n − k)!.</p>")
      )

c2 = ("<p>Ha egy elem <b>újra</b> választható – például egy kód számjegye –, a lehetőségek száma nem fogy.</p>"
      + card("Urnalabor", '<div class="row"><label for="m3n">Golyók száma (n):</label><input type="range" id="m3n" min="2" max="9" value="5"><output id="m3no" class="timer">5</output></div><div class="row"><label for="m3k">Húzások száma (k):</label><input type="range" id="m3k" min="1" max="5" value="3"><output id="m3ko" class="timer">3</output></div>'
             '<div class="two"><div class="stage"><h4>Visszatevés nélkül</h4><div class="slots" id="m3s1"></div></div><div class="stage"><h4>Visszatevéssel</h4><div class="slots" id="m3s2"></div></div></div>'
             '<div class="row"><button type="button" class="btn primary" id="m3d1">Húzás visszatevés nélkül</button><button type="button" class="btn warm" id="m3d2">Húzás visszatevéssel</button></div><div class="blkrow" id="m3draw"></div><p class="msg" id="m3dm"></p>', "Kísérlet")
      + note("Ismétléses variáció", "n-féle elemből k helyet töltünk ki, a sorrend számít, egy elem <b>többször is</b> szerepelhet: <b>n · n · … · n = n<sup>k</sup></b>.", "warm")
      + choose("Melyik a helyes: hányféle 3 betűs kód készíthető az A, B, C, D, E betűkből, ha a betűk ismétlődhetnek?", [
          ("3<sup>5</sup> = 243", False, "Fordítva: a helyek száma 3, mindegyikre 5 betű: 5³."),
          ("5<sup>3</sup> = 125", True, "Három hely, mindegyikre 5-féle betű."),
          ("5 · 4 · 3 = 60", False, "Ez az ismétlés nélküli kódok száma."),
          ("5 · 3 = 15", False, "A helyek döntései egymás után következnek, ezért szorzunk, mégpedig háromszor 5-öt.")])
      + ask("Egy 13 + 1-es totóban 14 mérkőzés kimenetelét tippeljük (1, 2 vagy X). Hány tippsor kell, ha csak az első 4 mérkőzés kérdéses, a többit biztosan tudod?", 81, "3⁴ = 81.")
      )

c3 = ("<p>Egy kódzáron három tárcsa van. A kérdés mindig ugyanaz – hány kód felel meg? –, de a feltétel és az <b>alaphalmaz</b> (milyen jegyek vannak a tárcsákon) változik. Először tippelj, aztán kapcsold be a feltételt!</p>"
      + card("Kódzár", '<p><b>Milyen jegyek vannak a tárcsákon?</b></p><div class="row" id="m3al"></div><p style="margin-top:14px"><b>Feltételek</b> (több is bekapcsolható):</p><div class="row" id="m3fl"></div><p class="eq" id="m3le"></p><p class="msg" id="m3lm"></p><div class="chips" id="m3lx"></div>', "Alaphalmaz-játék")
      + note("Stratégia", "A <b>legkötöttebb helyet</b> töltsd ki először. Ha a feltétel „legalább egy…”, számold meg az <b>ellenkezőjét</b>, és vond ki az összesből.")
      + ask("Hány háromjegyű kód van a 0–9 jegyekből, amelyben legalább egy 7-es szerepel?", 271, "Összes: 1000; 7-es nélkül: 9³ = 729; 1000 − 729 = 271.")
      )

c4 = ("<h3>Négy kérdés, amely eldönti a modellt</h3>"
      + table(["", "Ismétlés nem lehet", "Ismétlés lehet"], [["<b>Minden elemet felhasználunk</b>", "sorba rendezés: n!", "(azonos elemek: osztás)"], ["<b>Csak k elemet, a sorrend számít</b>", "n! / (n − k)!", "n<sup>k</sup>"], ["<b>Csak k elemet, a sorrend nem számít</b>", "4. modul", "–"]])
      + note("Ellenőrző kérdés", "Cseréld fel két kiválasztott elemet. Ha <b>más eredményt</b> kapsz, a sorrend számít.")
      + choose("Egy 30 fős osztályból két hetest választanak (a két hetes feladata ugyanaz). Számít a sorrend?", [
          ("Igen, ezért 30 · 29", False, "A két hetes feladata ugyanaz: Anna–Béla és Béla–Anna egy eset."),
          ("Nem, ez a 4. modul témája", True, "Így van: itt még osztani kell 2-vel.")])
      + choose("Ugyanebből az osztályból egy osztályelnököt és egy titkárt választanak. Számít a sorrend?", [
          ("Igen: 30 · 29 = 870", True, "A két tisztség különböző, a csere új eset."),
          ("Nem: 435", False, "Ha Anna az elnök és Béla a titkár, az más, mint fordítva.")])
      + choose("Hányféle 4 jegyű PIN-kód van?", [
          ("10 · 9 · 8 · 7", False, "A PIN-ben ismétlődhetnek a jegyek."),
          ("10⁴", True, "Négy hely, mindegyikre 10 jegy; a 0 az első helyen is állhat."),
          ("9 · 10³", False, "A PIN nem szám: kezdődhet 0-val.")])
      )

JS = r"""
const {$,$$,el,msg,fmt}=K;
function urn(){
  const n=+$('m3n').value,k=+$('m3k').value;$('m3no').textContent=n;$('m3ko').textContent=k;
  const slot=v=>'<span class="slot"><b>'+v+'</b></span>';
  const a=[],b=[];for(let i=0;i<k;i++){a.push(Math.max(n-i,0));b.push(n)}
  const prod=x=>x.reduce((p,q)=>p*q,1);
  $('m3s1').innerHTML=a.map(slot).join('<i>·</i>')+'<i>=</i><strong>'+fmt(prod(a))+'</strong>';
  $('m3s2').innerHTML=b.map(slot).join('<i>·</i>')+'<i>=</i><strong>'+fmt(prod(b))+'</strong>';
  $('m3draw').innerHTML='';msg($('m3dm'),k>n?'Visszatevés nélkül nem lehet több golyót húzni, mint amennyi van.':'');
}
function draw(back){
  const n=+$('m3n').value,k=+$('m3k').value,bag=Array.from({length:n},(_,i)=>i+1),out=[];
  if(!back&&k>n){msg($('m3dm'),'Nincs elég golyó!','bad');return}
  for(let i=0;i<k;i++){const j=Math.floor(Math.random()*bag.length);out.push(bag[j]);if(!back)bag.splice(j,1)}
  const col=['#f4b184','#a9d0bd','#c9bbe4','#f2d58a','#b9cfe6','#e8a0a8','#c6d99a','#d9c0a8','#f0b0d0'];
  $('m3draw').innerHTML=out.map(v=>'<span class="tok big" style="border-radius:50%;background:'+col[v-1]+'">'+v+'</span>').join('');
  const rep=new Set(out).size<out.length;
  msg($('m3dm'),back?(rep?'Most volt ismétlődés – ez visszatevéssel lehetséges.':'Most nem volt ismétlődés, de lehetett volna.'):'Visszatevés nélkül sosem jön kétszer ugyanaz.');
}
$('m3n').addEventListener('input',urn);$('m3k').addEventListener('input',urn);$('m3d1').onclick=()=>draw(false);$('m3d2').onclick=()=>draw(true);urn();
/* kódzár */
const AL=[['0–9','0123456789'],['1–6','123456'],['páratlan jegyek','13579'],['0, 2, 4, 6, 8','02468'],['0–3','0123']];
const FL=[['minden jegy különböző',c=>new Set(c).size===3],['nem kezdődik 0-val',c=>c[0]!=='0'],['páros szám',c=>+c[2]%2===0],['van benne 3-as',c=>c.includes('3')],['szigorúan növekvő jegyek',c=>c[0]<c[1]&&c[1]<c[2]]];
let al=0;const on=new Set();
function lock(){
  const a=[...AL[al][1]],list=[];a.forEach(x=>a.forEach(y=>a.forEach(z=>{const c=[x,y,z];if([...on].every(i=>FL[i][1](c)))list.push(x+y+z)})));
  $('m3le').textContent=on.size?fmt(list.length)+' kód felel meg a(z) '+a.length+'³ = '+a.length**3+' közül':a.length+'³ = '+a.length**3+' kód';
  const pick=[];for(let i=0;i<list.length&&pick.length<10;i+=Math.max(1,Math.floor(list.length/10)))pick.push(list[i]);
  $('m3lx').innerHTML=pick.map(c=>'<span class="chip">'+c+'</span>').join('')+(list.length>pick.length?'<span class="chip">…</span>':'');
  msg($('m3lm'),list.length?'Próbáld meg szorzattal is kiszámolni!':'Ennek a feltételnek egy kód sem felel meg.');
}
AL.forEach(([name],i)=>{const b=el('button',{type:'button',class:'btn','aria-pressed':i===0},name);$('m3al').appendChild(b);b.onclick=()=>{al=i;$$('#m3al button').forEach((x,j)=>x.setAttribute('aria-pressed',j===i));lock()}});
FL.forEach(([name],i)=>{const b=el('button',{type:'button',class:'btn','aria-pressed':'false'},name);$('m3fl').appendChild(b);b.onclick=()=>{on.has(i)?on.delete(i):on.add(i);b.setAttribute('aria-pressed',on.has(i));lock()}});
lock();
"""

D = "0123456789"
def nums(digits, k, rep=False, cond=lambda s: True):
    it = product(digits, repeat=k) if rep else permutations(digits, k)
    return cnt(it, lambda t: t[0] != "0" and cond("".join(t)))

assert cnt(permutations(range(9), 3)) == 504
assert cnt(permutations(range(8), 3), lambda t: 0 in t) == 126
assert cnt(permutations("12346789", 3)) == 336
assert nums("012345", 3, cond=lambda s: int(s) > 300) == 60
assert 6 ** 3 - 5 ** 3 == cnt(product(range(6), repeat=3), lambda t: 0 in t) == 91
assert cnt(product("ABC", "ABC"), lambda t: True) == 9

E = [
 ex("Érmek a döntőben", "szerepek", "Egy úszóverseny döntőjében 9-en indulnak. Hányféleképpen oszthatják ki az arany-, ezüst- és bronzérmet, ha holtverseny nincs?",
    ["Három különböző érem: a sorrend számít.", "Egy úszó legfeljebb egy érmet kap: a választék fogy."], "9 · 8 · 7 = 504", "9³ = 729 azt engedné, hogy egy úszó három érmet kapjon.", slots([("9", "arany"), ("8", "ezüst"), ("7", "bronz")], "504")),
 ex("Dani mindenképpen benne van", "kötött elem", "Nyolc diák közül elnököt, titkárt és pénztárost választanak. Hány olyan választás van, amelyben Dani valamelyik tisztséget megkapja?",
    ["Először Dani szerepét választjuk meg: 3 lehetőség.", "A másik két tisztséget a maradék 7 diákból: 7 · 6."], "3 · 7 · 6 = 126", "7 · 6 = 42: elfelejteni, hogy Dani háromféle tisztséget kaphat.",
    ),
 ex("Elfelejtett PIN", "szűkített alaphalmaz", "Zsófi elfelejtette a négyjegyű PIN-jét. Arra emlékszik, hogy 5-tel kezdődik, és mind a négy jegye különböző. Legfeljebb hány próbálkozás kell?",
    ["Az első jegy adott.", "A második helyre a maradék 9 jegy, a harmadikra 8, a negyedikre 7."], "9 · 8 · 7 = 504", "A PIN-ben a 0 is állhat bármelyik szabad helyen.", slots([("1", "az 5-ös"), ("9", "2. hely"), ("8", "3. hely"), ("7", "4. hely")], "504")),
 ex("Háromszáznál nagyobb", "a kezdőjegy dönt", "A 0, 1, 2, 3, 4, 5 jegyekből ismétlés nélkül hány 300-nál nagyobb háromjegyű szám írható fel?",
    ["A szám akkor nagyobb 300-nál, ha a százasok jegye 3, 4 vagy 5 (a 300 maga nem írható fel ismétlés nélkül).", "Utána a tízesekre 5, az egyesekre 4 jegy marad."], "3 · 5 · 4 = 60", "A 0 kizárása a tízes és egyes helyekről is – ott nyugodtan állhat."),
 ex("Legalább egy hatos", "komplementer", "Egy dobókockát háromszor egymás után feldobunk. Hány olyan dobássorozat van, amelyben legalább egyszer hatos a dobás?",
    ["Összes sorozat: 6³ = 216.", "Hatos nélküli sorozat: minden dobás 5-féle: 5³ = 125.", "A kettő különbsége a jó esetek száma."], "216 − 125 = 91", "3 · 36 = 108 a több hatost tartalmazó sorozatokat többször számolja."),
 ex("Valószínűség a jelszónál", "kedvező / összes", "Az A, B, C betűkből véletlenszerűen kétbetűs jelszót készítünk (betű ismétlődhet). Mekkora az esélye, hogy a két betű különböző?",
    ["Összes jelszó: 3² = 9.", "Különböző betűk: 3 · 2 = 6."], "p = 6 / 9 = 2 / 3", "A sorrendet az egyik helyen figyelembe venni, a másikon nem."),
]

def has(t, d):
    return d in t

P = [
 (0, "Dobogó", "Nyolc atléta versenyez, holtverseny nincs. Hányféleképpen alakulhat az első három helyezett sorrendje?", 336, cnt(permutations(range(8), 3)),
  "Három különböző helyet töltesz be.|Az elsőre 8, a másodikra 7 futó jöhet.|8 · 7 · 6", "8 · 7 · 6 = <b>336</b>.", "A 8³ = 512 egy futót több helyre is beengedne.", "8! / 5! = 40320 / 120 = 336.", {512: "Egy futó nem lehet egyszerre első és második.", 24: "Az összeadás helyett szorzás kell, és három tényezős."}),
 (0, "Elnök és titkár", "Egy 10 tagú bizottság elnököt és titkárt választ a tagjai közül. Hányféleképpen teheti?", 90, cnt(permutations(range(10), 2)),
  "A két tisztség különböző.|Elnök 10-féle, titkár 9-féle.|10 · 9", "10 · 9 = <b>90</b>.", "Ha a két tisztséget felcserélhetőnek veszed, 45 jön ki.", "10² = 100 eset, ebből 10-ben ugyanaz a személy: 90.", {45: "Elnök és titkár nem cserélhető fel.", 100: "Egy ember nem lehet egyszerre elnök és titkár."}),
 (0, "PIN-kód", "Hányféle négyjegyű PIN-kód készíthető a 0–9 számjegyekből (a jegyek ismétlődhetnek)?", 10000, 10 ** 4,
  "A PIN nem „szám”: kezdődhet 0-val.|Minden helyre hány jegy jöhet?|10 · 10 · 10 · 10", "10⁴ = <b>10 000</b>.", "A 9000 a 0-val kezdődő kódokat kihagyja.", "A 0000-tól 9999-ig terjedő kódok száma.", {9000: "A PIN kezdődhet 0-val is.", 5040: "Itt a jegyek ismétlődhetnek."}),
 (0, "Totó", "Három focimeccsre tippelünk, mindegyikre 1, 2 vagy X. Hányféle tippsor lehetséges?", 27, cnt(product("12X", repeat=3)),
  "Három hely, mindegyikre 3 jel.|A tippek függetlenek.|3 · 3 · 3", "3³ = <b>27</b>.", "3 · 3 = 9: a harmadik meccs kimarad.", "Fadiagram: 3 szint, mindenütt 3 ág.", {9: "Három meccs: három tényező.", 6: "Ez a 3 jel sorrendjeinek száma."}),
 (0, "Háromcsíkos zászló", "Háromsávos zászlót tervezünk 5 rendelkezésre álló színből úgy, hogy a három sáv színe különböző. Hányféle zászló készülhet?", 60, cnt(permutations(range(5), 3)),
  "A sávok helye számít.|A felső sáv 5-féle.|5 · 4 · 3", "5 · 4 · 3 = <b>60</b>.", "", "", {125: "A sávok színe különböző.", 10: "A sávok sorrendje is számít."}),
 (0, "Kétbetűs kód", "Az angol ábécé 26 betűjéből hány kétbetűs kód készíthető, ha a betű ismétlődhet?", 676, cnt(product(range(26), repeat=2)),
  "Két hely.|Mindkettőre 26 betű.|26 · 26", "26² = <b>676</b>.", "", "", {650: "Az AA, BB, … kódok is megengedettek.", 52: "Az első és második betű együtt: szorozni kell."}),
 (0, "Hat érmedobás", "Egy érmét hatszor egymás után feldobunk, és feljegyezzük az eredményeket sorban. Hányféle sorozat lehetséges?", 64, cnt(product("FI", repeat=6)),
  "Minden dobás kétféle.|6 egymás utáni döntés.|2⁶", "2⁶ = <b>64</b>.", "6² = 36 – a kitevő és az alap felcserélése.", "", {36: "2 a hatodikon, nem 6 a másodikon.", 12: "Szorozni kell, nem 6 · 2-t számolni."}),
 (0, "Három különböző díj", "12 diák között három különböző díjat sorsolnak ki, egy diák legfeljebb egy díjat kaphat. Hányféle eredmény lehet?", 1320, cnt(permutations(range(12), 3)),
  "A díjak különbözők.|Az elsőt 12, a másodikat 11 diák kaphatja.|12 · 11 · 10", "12 · 11 · 10 = <b>1320</b>.", "", "", {1728: "Egy diák nem kaphat két díjat.", 220: "A díjak különböznek, ezért a sorrend számít."}),
 (1, "Négy különböző jegy", "Az 1–9 számjegyekből hány olyan négyjegyű szám írható, amelyben minden jegy különböző?", 3024, cnt(permutations("123456789", 4)),
  "A 0 most nincs a jegyek között.|Ezresek: 9, százasok: 8…|9 · 8 · 7 · 6", "9 · 8 · 7 · 6 = <b>3024</b>.", "", "", {6561: "A jegyek nem ismétlődhetnek."}),
 (1, "Csupa páratlan", "Hány olyan háromjegyű szám van, amelynek mindhárom jegye páratlan?", 125, cnt(range(100, 1000), lambda v: all(int(c) % 2 for c in str(v))),
  "Melyek a páratlan jegyek?|Mindhárom helyre 5 jegy jöhet.|5³", "5³ = <b>125</b>.", "", "", {60: "A feladat nem kéri, hogy a jegyek különbözzenek."}),
 (1, "Csupa páros", "Hány olyan háromjegyű szám van, amelynek mindhárom jegye páros?", 100, cnt(range(100, 1000), lambda v: all(int(c) % 2 == 0 for c in str(v))),
  "A 0 is páros.|Az első helyen a 0 nem állhat.|4 · 5 · 5", "4 · 5 · 5 = <b>100</b>.", "5³ = 125 a 0-val kezdődőket is számolja.", "", {125: "A 0 nem lehet az első jegy."}),
 (1, "Különböző jegyű négyjegyűek", "Hány olyan négyjegyű szám van, amelynek minden jegye különböző?", 4536, cnt(range(1000, 10000), lambda v: len(set(str(v))) == 4),
  "Az első helyre 9 jegy jön (0 nem).|A másodikra már a 0 is jöhet.|9 · 9 · 8 · 7", "9 · 9 · 8 · 7 = <b>4536</b>.", "9 · 8 · 7 · 6: elfelejteni, hogy a 0 a második helytől újra választható.", "", {5040: "A 0-val kezdődők nem négyjegyűek.", 3024: "A második helyre 9 jegy jöhet: a 0 is."}),
 (1, "Díjak ismétléssel", "Öt diák között három különböző díjat osztanak ki, egy diák akár mindhármat is megkaphatja. Hányféle eredmény lehet?", 125, cnt(product(range(5), repeat=3)),
  "Gondolkodj díjanként.|Minden díj 5 diák egyikéhez kerül.|5³", "5³ = <b>125</b>.", "3⁵ = 243: a diákok helyett a díjakat kell „elosztani”.", "", {243: "Nem a diákok választanak díjat: minden díjnak van egy gazdája.", 60: "Most egy diák több díjat is kaphat."}),
 (1, "Jelszó", "Egy jelszó egy magánhangzóval (a, e, i, o, u) kezdődik, utána két számjegy (0–9) következik. Hány ilyen jelszó van?", 500, cnt(product("aeiou", D, D)),
  "Három hely, különböző választékkal.|Az első hely 5-féle.|5 · 10 · 10", "5 · 10 · 10 = <b>500</b>.", "", "", {450: "A két számjegy lehet azonos is.", 25: "Szorzás kell, mindhárom helyre."}),
 (1, "Legalább egy ötös", "Háromszor dobunk egy kockával, és sorban feljegyezzük az eredményt. Hány sorozatban szerepel legalább egy ötös?", 91, cnt(product(range(1, 7), repeat=3), lambda t: 5 in t),
  "Számold meg, amiben nincs ötös.|5³ sorozatban nincs.|6³ − 5³", "216 − 125 = <b>91</b>.", "3 · 36 = 108 többszörösen számol.", "Pontosan egy: 75, pontosan kettő: 15, három: 1.", {108: "A több ötöst tartalmazókat többször számoltad.", 125: "Ez az ötös nélküli sorozatok száma."}),
 (1, "Palindrom", "Hány ötjegyű palindrom szám van? (Visszafelé olvasva is ugyanaz, pl. 12321.)", 900, cnt(range(10000, 100000), lambda v: str(v) == str(v)[::-1]),
  "Hány jegyet választhatsz szabadon?|Az első három jegy meghatározza a számot.|9 · 10 · 10", "9 · 10 · 10 = <b>900</b>.", "Mind az öt helyet szabadnak venni.", "", {1000: "Az első jegy nem lehet 0.", 90000: "A 4. és 5. jegyet az eleje már meghatározza."}),
 (1, "Rendszám", "Egy régi típusú rendszám 3 betűből (26-féle) és 3 számjegyből (0–9) áll, ebben a sorrendben. Hány ilyen rendszám készíthető?", 17576000, cnt(product(range(26), repeat=3)) * cnt(product(D, repeat=3)),
  "Hat hely van.|Betűhelyek: 26, számhelyek: 10.|26³ · 10³", "26³ · 10³ = 17 576 · 1000 = <b>17 576 000</b>.", "", "", {18576: "A két részt szorozni kell, nem összeadni."}),
 (1, "Üres székek", "Egy váróteremben 7 üres szék áll egy sorban. Hányféleképpen ülhet le 3 ember? (Számít, ki melyik székre ül.)", 210, cnt(permutations(range(7), 3)),
  "Az emberek válasszanak széket.|Az első 7 szék közül.|7 · 6 · 5", "7 · 6 · 5 = <b>210</b>.", "3⁷ = a székek „választanak” embert.", "", {35: "Az is számít, ki melyik székre ül.", 343: "Egy székre csak egy ember ülhet."}),
 (2, "Hány tag?", "Egy egyesület a tagjai közül elnököt és alelnököt választ. Ez 72-féleképpen történhet. Hány tagja van az egyesületnek?", 9, only(n for n in range(2, 60) if n * (n - 1) == 72),
  "n tag esetén hány a lehetőség?|n(n − 1) = 72|n² − n − 72 = 0", "n² − n − 72 = 0 → n = 9 vagy −8; <b>n = 9</b>.", "A negatív gyök elfogadása.", "9 · 8 = 72.", {-8: "A tagok száma nem lehet negatív.", 36: "Az elnök és alelnök nem cserélhető fel: nem kell felezni."}),
 (2, "Hányféle jel?", "Néhány különböző jelből kétjelű kódokat készítünk (a jelek ismétlődhetnek). Pontosan 64 kód van. Hányféle jel van?", 8, only(n for n in range(1, 60) if n ** 2 == 64),
  "n jel, két hely.|A kódok száma n².|n² = 64", "n² = 64, n pozitív: <b>n = 8</b>.", "A −8 gyök elfogadása.", "", {32: "n a négyzeten, nem 2n.", -8: "A jelek száma pozitív."}),
 (2, "Milyen hosszú?", "A 0 és 1 jelekből álló, azonos hosszúságú sorozatból 128 különböző van. Milyen hosszúak a sorozatok?", 7, only(k for k in range(1, 20) if 2 ** k == 128),
  "k hosszú sorozat: hányféle?|2^k = 128|Duplázgass: 2, 4, 8, …", "2⁷ = 128, tehát <b>7</b> jegyűek.", "128 / 2 = 64 – a kitevőt nem osztással kapjuk.", "", {64: "A hossz a kitevő."}),
 (2, "Két új taggal", "Egy csapat n tagjából kapitányt és helyettest választanak. Ha a csapat 2 taggal több lenne, 34-gyel több lehetőség volna. Mennyi n?", 8, only(n for n in range(2, 60) if (n + 2) * (n + 1) - n * (n - 1) == 34),
  "Írd fel mindkét esetet.|(n + 2)(n + 1) − n(n − 1) = 34|A négyzetes tagok kiesnek.", "(n² + 3n + 2) − (n² − n) = 4n + 2 = 34 → <b>n = 8</b>.", "A zárójel előtti mínusz elhibázása.", "8 · 7 = 56, 10 · 9 = 90, a különbség 34.", {17: "Előbb bontsd ki a szorzatokat."}),
 (2, "Legalább 30 jel", "A Morse-szerű kódban két jel van (pont és vonás). Legalább hány jel hosszú (azonos hosszúságú) kódszavak kellenek, hogy 30 különböző karaktert jelölhessünk?", 5, next(k for k in range(1, 20) if 2 ** k >= 30),
  "k hosszú kódszóból 2^k van.|2⁴ = 16 még kevés.|2⁵ = 32", "2⁴ = 16 < 30 ≤ 32 = 2⁵, tehát <b>5</b>.", "30 / 2 = 15.", "", {4: "Négy jellel csak 16 kódszó van.", 15: "A kódszavak száma hatvány, nem szorzat."}),
 (2, "Alaphalmaz-bővítés", "200 versenyzőnek adunk 3 karakteres azonosítót. Legalább hányféle karakterre van szükség, ha a karakterek ismétlődhetnek?", 6, next(n for n in range(1, 50) if n ** 3 >= 200),
  "n karakterből n³ azonosító.|5³ = 125|6³ = 216", "5³ = 125 < 200 ≤ 216 = 6³: <b>6</b> karakter.", "", "", {5: "5 karakterrel csak 125 azonosító van.", 67: "Nem 200 / 3."}),
 (3, "Pontosan egy nulla", "Hány olyan háromjegyű szám van, amelyben pontosan egy 0 számjegy szerepel?", 162, cnt(range(100, 1000), lambda v: str(v).count("0") == 1),
  "Az első jegy nem lehet 0.|A 0 a 2. vagy a 3. helyen áll.|2 · 9 · 9", "A 0 helye 2-féle, a másik két hely 9-9 (nem 0): <b>2 · 9 · 9 = 162</b>.", "", "", {81: "A 0 kétféle helyen állhat.", 180: "A nem nulla helyekre csak 9 jegy jöhet."}),
 (3, "Az összes szám összege", "Az 1, 2, 3, 4, 5 jegyekből minden lehetséges, csupa különböző jegyű háromjegyű számot felírunk. Mennyi az összegük?", 19980, sum(int("".join(p)) for p in permutations("12345", 3)),
  "Hány ilyen szám van?|60 szám; egy helyiértéken minden jegy 12-szer áll.|12 · 15 · 111", "Helyiértékenként 12 · (1+2+3+4+5) = 180, összesen 180 · 111 = <b>19 980</b>.", "", "A számok átlaga 333: 60 · 333 = 19 980.", {}),
 (3, "Öttel osztható", "Hány olyan háromjegyű, 5-tel osztható szám van, amelynek jegyei különbözők?", 136, cnt(range(100, 1000), lambda v: v % 5 == 0 and len(set(str(v))) == 3),
  "Az utolsó jegy 0 vagy 5: bontsd esetekre.|0 végű: 9 · 8.|5 végű: az első jegy nem 0 és nem 5.", "0 végű: 9 · 8 = 72. 5 végű: 8 · 8 = 64. Összesen <b>136</b>.", "Az 5 végű esetben 9 · 8-at számolni.", "", {144: "Az 5-re végződőknél az első jegy sem 0, sem 5 nem lehet: 8-féle."}),
 (3, "Három különböző kocka", "Egy piros, egy kék és egy zöld kockát dobunk fel. Hány dobásban mutat mindhárom különböző számot?", 120, cnt(permutations(range(6), 3)),
  "A kockák megkülönböztethetők.|A piros 6-féle, a kék már csak 5-féle.|6 · 5 · 4", "6 · 5 · 4 = <b>120</b>.", "", "", {20: "A kockák különböző színűek: számít, melyik mit mutat.", 216: "Ez az összes dobás."}),
 (3, "Ismétlődő jegy a PIN-ben", "Hány négyjegyű PIN-kódban (0–9) szerepel legalább egy jegy többször?", 4960, cnt(product(D, repeat=4), lambda t: len(set(t)) < 4),
  "Mi az ellentéte?|Minden jegy különböző: 10 · 9 · 8 · 7.|10 000 − 5040", "10⁴ − 10 · 9 · 8 · 7 = 10 000 − 5040 = <b>4960</b>.", "A „legalább egy ismétlés” közvetlen összeszámlálása sok esetre bomlik.", "", {5040: "Ez a csupa különböző jegyű kódok száma."}),
 (3, "Lift", "Egy liftbe 5 ember száll be a földszinten, mindegyikük a 8 emelet valamelyikén száll ki. Hány olyan kiszállási rend van, amelyben legalább ketten ugyanazon az emeleten szállnak ki?", 26048, cnt(product(range(8), repeat=5), lambda t: len(set(t)) < 5),
  "Minden ember 8 emelet közül választ.|Mi az ellentéte? Mindenki máshol száll ki.|8⁵ − 8 · 7 · 6 · 5 · 4", "8⁵ − 8 · 7 · 6 · 5 · 4 = 32 768 − 6720 = <b>26 048</b>.", "", "", {6720: "Ez az, amikor mind különböző emeleten száll ki.", 32768: "Ez az összes lehetőség."}),
]

Q = [
 (0, "Hány kétjegyű „érem-sorrend” van: 6 futóból arany és ezüst?", None, 30, "6 · 5 = 30."),
 (0, "Melyik egyenlő 9 · 8 · 7-tel?", ["9! / 6!", "9! / 7!", "9! / 3!", "3 · 9!"], 0, ["9! / 6! = 9 · 8 · 7.", "Ez 9 · 8.", "Ez 9 · 8 · 7 · 6 · 5 · 4.", "Ez sokkal nagyobb."]),
 (1, "Hány háromjelű kód készíthető 4 jelből, ha a jelek ismétlődhetnek?", None, 64, "4³ = 64."),
 (1, "Tízszer feldobunk egy érmét. Hány sorozat lehet?", ["10²", "2¹⁰", "20", "10!"], 1, ["Az alap és a kitevő felcserélve.", "Tíz hely, mindegyik kétféle.", "Szorozni kell.", "Ez sorrendek száma."]),
 (3, "Melyikben számít a sorrend?", ["Lottószámok kihúzása", "Kétfős küldöttség választása", "Első és második díj kiosztása", "Három könyv kölcsönzése"], 2, ["A lottóban a húzás sorrendje nem számít.", "A két küldött egyenrangú.", "A két díj különböző.", "A kikölcsönzött halmaz számít."]),
 (3, "Melyik helyzetben lehet ismétlődés?", ["Elnök és titkár választása", "Dobogósok", "Telefon feloldókód számjegyei", "Sorban állás"], 2, ["Egy ember nem kaphat két tisztséget itt.", "Egy futó egy helyen végez.", "A jegyek ismétlődhetnek.", "Mindenki egyszer áll a sorban."]),
 (2, "0, 1, 2, 3 jegyekből ismétlés nélkül hány háromjegyű szám írható?", None, 18, "3 · 3 · 2 = 18."),
 (2, "Hány kétjegyű szám áll két különböző jegyből?", None, 81, "9 · 9 = 81."),
 (0, "7 ember közül 2 különböző feladatra választunk. Hány mód?", None, 42, "7 · 6 = 42."),
 (1, "Egy zárnak 3 tárcsája van 6-6 jeggyel. Hány beállítás?", None, 216, "6³ = 216."),
 (2, "3 dobás kockával: hány sorozatban nincs hatos?", None, 125, "5³ = 125."),
 (3, "n(n − 1) = 30 megoldása a pozitív egészek között?", None, 6, "6 · 5 = 30."),
]

B = [
 ("Dobogó", "8 futóból hányféle dobogó lehet?", ["Az első hely 8 futó bármelyike.", "A második hely is 8-féle, mert bárki lehet jó.", "Így 8 · 8 · 8 = 512."], 1, "Aki már első, nem lehet második is.", "8 · 7 · 6 = 336."),
 ("PIN", "Hány négyjegyű PIN-kód van?", ["Négy helyre kell jegyet választani.", "Az első helyre nem írhatok 0-t.", "Tehát 9 · 10 · 10 · 10 = 9000."], 1, "A PIN nem szám: 0-val is kezdődhet.", "10⁴ = 10 000."),
 ("Kétjegyű számok", "0, 2, 4, 6 jegyekből hány kétjegyű szám írható (ismétlődhet)?", ["Az első helyre 4 jegy.", "A második helyre 4 jegy.", "4 · 4 = 16."], 0, "A 0 nem állhat az első helyen.", "3 · 4 = 12."),
 ("Legalább egy", "Két kockadobásból hányban van hatos?", ["Az első dobás lehet hatos: 6 eset.", "A második dobás lehet hatos: 6 eset.", "Összesen 6 + 6 = 12."], 2, "A (6;6) mindkét listában benne van.", "11 (vagy 36 − 25)."),
 ("Hatvány", "Ötször dobunk érmét. Hány sorozat lehet?", ["Minden dobásnak 2 kimenetele van.", "5 dobás van.", "Tehát 5² = 25 sorozat."], 2, "A hatvány alapja a lehetőségek száma, kitevője a helyeké.", "2⁵ = 32."),
 ("Jelölés", "Számold ki: 10! / 8!.", ["A törtet egyszerűsítem 8!-sal.", "10! / 8! = 10 / 8 · !", "Az eredmény 1,25!."], 1, "A faktoriális nem szorzótényező.", "10 · 9 = 90."),
]

SK = ["Ismétlés nélkül", "Ismétléssel", "Feltételek", "Modellválasztás"]
CH = [
 lib.chapter("dobogo", "Ismétlés nélkül", "Kiválasztás sorrenddel", "k elemet választunk n közül, és az is számít, ki melyik szerepet kapja.", c1),
 lib.chapter("ismetles", "Ismétléssel", "Ha egy elem többször is jöhet", "Visszatevéssel a választék nem fogy.", c2),
 lib.chapter("kod", "Kódzár", "Feltételek és alaphalmaz", "Ugyanaz a zár, más jegyek, más kikötések.", c3),
 lib.chapter("melyik", "Melyik modell?", "Melyik modell illik ide?", "A képletnél fontosabb a helyzet felismerése.", c4),
] + lib.std_chapters("m3", E, B, P, Q, SK, ["dobogo", "ismetles", "kod", "melyik"])

MOD = dict(key="m3", num=3, title="Kiválasztás sorrenddel", short="Kiválasztás sorrenddel",
           tagline="Dobogó, tisztségek, kódok: amikor az is számít, ki hova kerül.",
           card="Variációk ismétlés nélkül és ismétléssel, kódok, feltételek.", chapters=CH, js=JS)
