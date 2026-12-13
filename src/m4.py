# -*- coding: utf-8 -*-
"""4. modul: kiválasztás, ha a sorrend nem számít."""
from itertools import permutations, product, combinations
import lib
from lib import C, F, V, cnt, only, ask, choose, reveal, note, adv, card, ex, slots, blocks, frac, binom, table

def comb(n, k, cond=lambda s: True):
    return cnt(combinations(range(n), k), cond)

c1 = ("<p>Ötös lottónál mindegy, hogy a 7-est vagy a 42-est húzták ki előbb. Kétfős küldöttségnél mindegy, kit neveztünk meg először. Ilyenkor nem sorozatot, hanem <b>halmazt</b> választunk.</p>"
      + lib.collector("m4a", ["A", "B", "C", "D", "E"], 2, order=False, title="Ügyeletes párok", intro="Gyűjtsd össze az összes kétfős párt az A, B, C, D, E diákok közül. Figyeld meg: az AB és a BA ugyanaz.")
      + card("Hatosával egyforma", '<p>5 ember közül 3-at választunk. Ha számítana a sorrend, 5 · 4 · 3 = 60 eset lenne. Kapcsold át, és nézd meg, hogyan olvadnak össze!</p><div class="row"><button type="button" class="btn warm" id="m4g" aria-pressed="false">A sorrend nem számít</button></div><p class="eq" id="m4ge"></p><div class="gridlist" id="m4gl"></div>', "Összeolvasztás")
      + reveal("A nagy ötlet: túlszámolunk, aztán osztunk", [
          "Először tegyünk úgy, mintha számítana a sorrend: 5 · 4 · 3 = 60.",
          "Egy háromfős csapatot, pl. {A, B, C}-t, hányszor számoltunk? Ahányféleképpen sorba rakható: 3! = 6-szor.",
          "Minden csapatot <b>ugyanannyiszor</b> számoltunk, ezért oszthatunk: 60 / 6 = <b>10</b>.",
          "Általában: n elemből k-t kiválasztani <b>n · (n − 1) · … · (n − k + 1) / k!</b> módon lehet."])
      + note("Ismétlés nélküli kombináció", "n különböző elemből k darab kiválasztása, ha <b>a sorrend nem számít</b>: ennyi a k elemű részhalmazok száma.")
      )

c2 = (note("Jelölés", "A k elemű részhalmazok számát <b>binomiális együtthatónak</b> nevezzük. Jele " + binom("n", "k") + ", olvasva: „n alatt a k”.")
      + "<p class='eq'>" + binom("n", "k") + " = " + frac("n!", "k! · (n − k)!") + "</p>"
      + "<h3>Kézzel is gyorsan</h3><p>A számlálóba <b>k darab</b> csökkenő tényező kerül n-től indulva, a nevezőbe k!:</p><p class='eq'>" + binom(8, 3) + " = " + frac("8 · 7 · 6", "3 · 2 · 1") + " = 56</p>"
      + ask("Számold ki: „10 alatt a 2” (10 elemből 2-t hányféleképpen választhatunk).", 45, "10 · 9 / 2 = 45.")
      + card("Ki marad kint?", '<div class="row"><label for="m4sn">n =</label><input type="range" id="m4sn" min="3" max="10" value="7"><output id="m4sno" class="timer">7</output></div><p>Koppints a körökre: a <b>zöldeket választod ki</b>, a fehérek kimaradnak.</p><div class="blkrow" id="m4sc"></div><p class="eq" id="m4se"></p><p class="msg" id="m4sm"></p>', "Szimmetria")
      + note("Szimmetria", "k elemet kiválasztani ugyanaz, mint a maradék n − k-t <b>kihagyni</b>: " + binom("n", "k") + " = " + binom("n", "n − k") + ". Ezért " + binom(20, 18) + " = " + binom(20, 2) + " = 190.", "warm")
      + note("Határesetek", binom("n", 0) + " = " + binom("n", "n") + " = 1 (semmit, illetve mindent egyféleképpen választhatunk), " + binom("n", 1) + " = n.", "lav")
      + ask("Melyik a legkisebb k &gt; 3, amelyre „10 alatt a k” egyenlő „10 alatt a 3”-mal?", 7, "Szimmetria: 10 − 3 = 7.")
      )

c3 = ("<p>Rendezzük háromszögbe a binomiális együtthatókat: az n. sorban " + binom("n", 0) + ", " + binom("n", 1) + ", …, " + binom("n", "n") + " áll. Koppints egy számra!</p>"
      + card("Pascal-háromszög", '<div class="pascal" id="m4p"></div><p class="eq" id="m4pe">Koppints egy mezőre!</p><p class="msg" id="m4pm"></p>', "Fedezd fel")
      + choose("Mit veszel észre az egyes sorok összegén (1, 2, 4, 8, …)?", [
          ("Mindig eggyel nő.", False, "1, 2, 4, 8: nem egyesével nő."),
          ("Soronként megduplázódik: az n. sor összege 2ⁿ.", True, "Igen. Ez az n elemű halmaz összes részhalmazának száma."),
          ("A sorszám négyzete.", False, "A 3. sor összege 8, nem 9.")])
      + adv("Miért a két felső szám összege?", "<p>Az n elem közül válasszunk k-t, és nézzünk meg egy kijelölt elemet, például Zsófit. <b>Ha Zsófi benne van</b>, a maradék k − 1 tagot n − 1 emberből választjuk. <b>Ha nincs benne</b>, mind a k tagot n − 1-ből. A két eset kizárja egymást, ezért " + binom("n", "k") + " = " + binom("n − 1", "k − 1") + " + " + binom("n − 1", "k") + ".</p>")
      + adv("Binomiális tétel", "<p class='eq'>(a + b)ⁿ = Σ " + binom("n", "k") + " aⁿ⁻ᵏ bᵏ</p><p>Például (a + b)⁴ = a⁴ + 4a³b + 6a²b² + 4ab³ + b⁴. Az együttható azt számolja meg, hányféleképpen választhatjuk ki, melyik k zárójelből vesszük a b-t.</p>")
      )

c4 = ("<h3>Részhalmazok: minden elemről döntünk</h3><p>Ha akárhány elemet választhatunk (akár egyet sem), elemenként két döntés van: <b>benne van</b> vagy <b>nincs benne</b>.</p>"
      + card("Pizzafeltétek", '<div class="row" id="m4t"></div><p class="eq" id="m4te"></p><p class="msg" id="m4tm"></p>', "2ⁿ")
      + note("Összes részhalmaz", "Egy n elemű halmaznak <b>2ⁿ</b> részhalmaza van.")
      + "<h3>Két csoportból: szorzunk</h3><p>6 lány és 5 fiú közül 2 lányt és 1 fiút választunk: a két kiválasztás egymástól független, ezért " + binom(6, 2) + " · " + binom(5, 1) + " = 15 · 5 = 75.</p>"
      + ask("4 orvosból 2-t, 7 ápolóból 3-at választunk egy ügyeleti csapatba. Hányféleképpen?", 210, "6 · 35 = 210.")
      + "<h3>„Legalább” és „legfeljebb”</h3>"
      + reveal("5 fiú és 4 lány közül 3 tagú csapat, legalább egy lánnyal", [
          "Esetekre bontva: 1 lány + 2 fiú: 4 · 10 = 40.",
          "2 lány + 1 fiú: 6 · 5 = 30.",
          "3 lány: 4.",
          "Összesen 40 + 30 + 4 = <b>74</b>.",
          "Komplementerrel gyorsabb: összes " + binom(9, 3) + " = 84, lány nélkül " + binom(5, 3) + " = 10, tehát 84 − 10 = <b>74</b>."])
      + note("Vigyázz a „előbb egy lányt” csapdával!", "4 (egy lány) · " + binom(8, 2) + " (bárki még kettő) = 112 túl sok: a két- és háromlányos csapatokat többször számolja.", "warm")
      )

JS = r"""
const {$,$$,el,msg,fmt}=K;
const C=(n,k)=>{if(k<0||k>n)return 0;let r=1;for(let i=1;i<=k;i++)r=r*(n-k+i)/i;return Math.round(r)};
const col={A:'#f4b184',B:'#a9d0bd',C:'#c9bbe4',D:'#f2d58a',E:'#b9cfe6'};
const tok=c=>'<span class="tok" style="background:'+col[c]+'">'+c+'</span>';
let merged=false;
function grp(){
  const L=['A','B','C','D','E'],all=[];L.forEach(a=>L.forEach(b=>L.forEach(c=>{if(a!==b&&a!==c&&b!==c)all.push(a+b+c)})));
  if(!merged){$('m4gl').innerHTML=all.map(s=>'<span>'+[...s].map(tok).join('')+'</span>').join('');$('m4ge').textContent='5 · 4 · 3 = 60 sorrend'}
  else{const g={};all.forEach(s=>{const k=[...s].sort().join('');g[k]=(g[k]||0)+1});$('m4gl').innerHTML=Object.keys(g).map(k=>'<span class="lit">'+[...k].map(tok).join('')+'</span>').join('');$('m4ge').textContent='60 / 3! = 60 / 6 = 10 csapat'}
}
$('m4g').onclick=()=>{merged=!merged;$('m4g').setAttribute('aria-pressed',merged);grp()};grp();
let pick=new Set();
function sym(){
  const n=+$('m4sn').value;$('m4sno').textContent=n;pick=new Set([...pick].filter(i=>i<n));
  $('m4sc').innerHTML='';for(let i=0;i<n;i++){const b=el('button',{type:'button',class:'btn','aria-pressed':pick.has(i),'aria-label':(i+1)+'. elem',style:'width:44px;height:44px;border-radius:50%;padding:0'},i+1);b.onclick=()=>{pick.has(i)?pick.delete(i):pick.add(i);sym();$('m4sc').children[i].focus()};$('m4sc').appendChild(b)}
  const k=pick.size;$('m4se').textContent=n+' alatt a '+k+' = '+C(n,k)+' = '+n+' alatt a '+(n-k);
  msg($('m4sm'),k+' elemet választottál, '+(n-k)+' maradt kint. Ugyanennyiféleképpen választhatnád ki a kimaradókat.');
}
$('m4sn').addEventListener('input',sym);sym();
/* Pascal */
const P=$('m4p');let ph='';for(let n=0;n<=9;n++){ph+='<div>';for(let k=0;k<=n;k++)ph+='<button type="button" data-n="'+n+'" data-k="'+k+'" aria-label="'+n+' alatt a '+k+'">'+C(n,k)+'</button>';ph+='</div>'}P.innerHTML=ph;
P.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;const n=+b.dataset.n,k=+b.dataset.k;
  $$('button',P).forEach(x=>{x.classList.toggle('sel',x===b);x.classList.toggle('par',+x.dataset.n===n-1&&(+x.dataset.k===k||+x.dataset.k===k-1))});
  $('m4pe').textContent=n+' alatt a '+k+' = '+C(n,k);
  msg($('m4pm'),n===0?'A csúcs.':(k===0||k===n)?'A háromszög szélein mindig 1 áll.':'Felette: '+C(n-1,k-1)+' + '+C(n-1,k)+' = '+C(n,k)+'. A '+n+'. sor összege 2^'+n+' = '+2**n+'.');
});
/* feltétek */
const T=['sonka','gomba','kukorica','olíva','paprika','hagyma','ananász'];const on=new Set();let shown=4;
function top4(){
  const n=shown;$('m4t').innerHTML='';
  T.slice(0,n).forEach((t,i)=>{const b=el('button',{type:'button',class:'btn','aria-pressed':on.has(i)},t);b.onclick=()=>{on.has(i)?on.delete(i):on.add(i);top4()};$('m4t').appendChild(b)});
  if(n<T.length){const p=el('button',{type:'button',class:'btn warm'},'+ új feltét a kínálatba');p.onclick=()=>{shown++;top4()};$('m4t').appendChild(p)}
  else{const r=el('button',{type:'button',class:'btn warm'},'vissza 4 feltétre');r.onclick=()=>{shown=4;[...on].forEach(i=>i>3&&on.delete(i));top4()};$('m4t').appendChild(r)}
  const k=on.size;$('m4te').textContent=n+' feltétből összesen 2^'+n+' = '+2**n+' pizza';
  msg($('m4tm'),'A mostani pizzán '+k+' feltét van. Pontosan '+k+' feltétes pizzából '+C(n,k)+' féle készíthető.');
}
top4();
"""

assert comb(9, 3, lambda s: any(i >= 5 for i in s)) == 74
assert cnt(combinations(range(11), 0)) + sum(comb(11, k) for k in range(1, 6)) == 1024
assert comb(9, 3, lambda s: not (all(i < 4 for i in s) or all(i >= 4 for i in s))) == 70
assert comb(10, 4, lambda s: 0 in s or 1 in s) == 210 - 70

E = [
 ex("Focista küldöttség", "alapfeladat", "Egy 16 fős keretből 3 játékost küldenek el egy sajtótájékoztatóra. Hányféleképpen választhatók ki?",
    ["A három küldött egyenrangú: a sorrend nem számít.", "16 · 15 · 14 sorrendet számolnánk, de minden csapatot 3! = 6-szor."], frac("16 · 15 · 14", "6") + " = 560",
    "3360 az, amikor kapitányt, helyettest és harmadikat választunk – itt nincsenek szerepek."),
 ex("Cserék a meccsen", "legfeljebb", "Egy edzőnek 11 cserejátékosa van, és legfeljebb 5-öt küldhet pályára (akár egyet sem). Hányféle lehet a becserélt játékosok halmaza?",
    ["Esetek a cserék száma szerint: 0, 1, 2, 3, 4, 5.", "1 + 11 + 55 + 165 + 330 + 462.", "Ellenőrzés szimmetriával: az összes részhalmaz 2¹¹ = 2048, és a legfeljebb 5 eleműek éppen a fele."], "1024",
    "A 0 csere (1 eset) könnyen kimarad.", table(["cserék száma", "0", "1", "2", "3", "4", "5"], [["halmazok", "1", "11", "55", "165", "330", "462"]]), exam="Típus: 2026. májusi érettségi"),
 ex("Vegyes csapat", "esetek és komplementer", "5 fiúból és 4 lányból 3 fős csapatot alakítunk úgy, hogy legyen benne legalább egy lány. Hányféle csapat van?",
    ["Komplementer: az összes csapat " + binom(9, 3) + " = 84.", "Rossz a csupa fiú csapat: " + binom(5, 3) + " = 10."], "84 − 10 = 74", "„Előbb egy lány, aztán bárki” → 4 · 28 = 112: többszörös számolás."),
 ex("Háromszögek két egyenesen", "összes mínusz rossz", "Egy egyenesen 4, egy vele párhuzamos másikon 5 pontot jelöltünk ki. Hány háromszög csúcsai lehetnek ezek közül a pontok közül?",
    ["Három pontot választunk a 9-ből: " + binom(9, 3) + " = 84.", "Nem kapunk háromszöget, ha mindhárom egy egyenesen van: " + binom(4, 3) + " + " + binom(5, 3) + " = 4 + 10."], "84 − 14 = 70",
    "Az egy egyenesre eső ponthármasok benne hagyása.",
    '<svg class="fig" viewBox="0 0 300 120" style="width:300px" role="img" aria-label="Két párhuzamos egyenes 4 és 5 ponttal, egy háromszög"><path d="M10 25H290M10 95H290" stroke="#203b34" stroke-width="2"/><path d="M60 25L220 25L150 95Z" fill="#f4b18455" stroke="#c8553d" stroke-width="2"/>' + "".join('<circle cx="%d" cy="25" r="6" fill="#245844"/>' % x for x in (60, 120, 170, 220)) + "".join('<circle cx="%d" cy="95" r="6" fill="#76629c"/>' % x for x in (40, 95, 150, 205, 260)) + "</svg>"),
 ex("Kártya a kézben", "két csoportból", "A 32 lapos magyar kártyából 4 lapot osztanak neked. Hány olyan leosztás van, amelyben pontosan 2 piros lap van? (8 piros lap van a pakliban.)",
    ["A 8 piros lapból 2-t: " + binom(8, 2) + " = 28.", "A másik 2 lapot a 24 nem piros közül: " + binom(24, 2) + " = 276."], "28 · 276 = 7728", "A maradék 2 lapot a 30 lapból venni – akkor 2-nél több piros is lehet."),
 ex("Ötös lottó", "valószínűség", "A 90 számból 5-öt húznak. Mekkora eséllyel lesz egy szelvényen mind az 5 talált? Hányszor annyi a 2 találatos kimenetel, mint a telitalálat?",
    ["Összes húzás: " + binom(90, 5) + " = 43 949 268, mind egyformán valószínű.", "Telitalálat: 1 eset.", "Pontosan 2 találat: " + binom(5, 2) + " · " + binom(85, 3) + " = 10 · 98 770 = 987 700."], "p = 1 / 43 949 268; a 2-es 987 700-szor gyakoribb",
    "A 2 találatnál a többi 3 húzott számot is meg kell választani a 85 nem jelölt közül."),
]
assert C(8, 2) * C(24, 2) == 7728 and C(5, 2) * C(85, 3) == 987700 and C(90, 5) == 43949268

K4 = range(4)
def cards(n, k, special, pred):
    """n lapból k, ebből az első `special` lap a kitüntetett."""
    return sum(C(special, i) * C(n - special, k - i) for i in range(k + 1) if pred(i))
assert cards(12, 5, 3, lambda i: i == 2) == comb(12, 5, lambda s: sum(x < 3 for x in s) == 2)

P = [
 (0, "Két felelős", "5 tanuló közül 2 osztályfelelőst választunk (egyforma feladattal). Hányféleképpen tehetjük?", 10, comb(5, 2),
  "Számít a sorrend?|5 · 4 sorrendet számolnál, ha számítana.|Oszd el 2-vel.", "5 · 4 / 2 = <b>10</b>.", "A 20 minden párt kétszer számol.", "4 + 3 + 2 + 1 = 10.", {20: "A két felelős egyenrangú."}),
 (0, "Kézfogás", "8 ember mindegyike mindegyikkel kezet fog. Hány kézfogás történik?", 28, comb(8, 2),
  "Egy kézfogás = 2 ember.|8 elemből 2-t választunk.|8 · 7 / 2", "8 · 7 / 2 = <b>28</b>.", "", "", {56: "Minden kézfogást kétszer számoltál."}),
 (0, "Három a tízből", "10 könyv közül hármat viszünk magunkkal nyaralni. Hányféle lehet a csomag?", 120, comb(10, 3),
  "A sorrend nem számít.|10 · 9 · 8 sorrend lenne.|Osztás 3! = 6-tal.", "10 · 9 · 8 / 6 = <b>120</b>.", "", "", {720: "A könyvek sorrendje a csomagban nem számít."}),
 (0, "Lottószelvény", "Az ötös lottón 90 számból 5-öt jelölünk meg. Hányféleképpen tölthető ki a szelvény?", 43949268, C(90, 5),
  "A sorrend nem számít.|90 elemből 5-öt választunk.|90 · 89 · 88 · 87 · 86 / 120", binom(90, 5) + " = <b>43 949 268</b>.", "A 120-szal való osztás kihagyása.", "Számológépen: 90 nCr 5.", {}),
 (0, "Majdnem mindenki", "8 ember közül 6-ot hívunk meg. Hányféleképpen tehetjük?", 28, comb(8, 6),
  "Könnyebb azt megadni, ki marad ki.|Hányan maradnak ki?|„8 alatt a 2”", binom(8, 6) + " = " + binom(8, 2) + " = <b>28</b>.", "", "", {48: "A hívottak sorrendje nem számít; a 8 · 6 nem ezt számolja."}),
 (0, "Szakaszok", "Egy körvonalon 12 pontot jelöltünk ki. Hány szakaszt határoznak meg?", 66, comb(12, 2),
  "Egy szakaszt két végpontja ad meg.|A végpontok sorrendje nem számít.|12 · 11 / 2", "12 · 11 / 2 = <b>66</b>.", "", "", {132: "Az AB és a BA szakasz ugyanaz.", 54: "Ez az átlók száma; itt az oldalak is számítanak."}),
 (0, "Háromszögek", "Egy körvonalon 7 pont van. Hány olyan háromszög van, amelynek csúcsai közülük valók?", 35, comb(7, 3),
  "Egy háromszög = 3 pont.|Kör pontjai közül semelyik három nincs egy egyenesen.|7 · 6 · 5 / 6", binom(7, 3) + " = <b>35</b>.", "", "", {210: "A csúcsok sorrendje nem számít."}),
 (0, "Binomiális", "Mennyi „6 alatt a 3”?", 20, C(6, 3),
  "Számláló: 3 csökkenő tényező 6-tól.|Nevező: 3!|6 · 5 · 4 / 6", "6 · 5 · 4 / 6 = <b>20</b>.", "6/3 = 2 – a binomiális együttható nem tört.", "A Pascal-háromszög 6. sora: 1, 6, 15, 20, …", {2: "Ez nem törtvonal!", 120: "Osztani kell még 3!-sal."}),
 (1, "Vegyes páros csapat", "4 fiú és 5 lány közül 2 fiút és 2 lányt választunk. Hányféleképpen?", 60, comb(4, 2) * comb(5, 2),
  "Két független kiválasztás.|Fiúk: „4 alatt a 2”, lányok: „5 alatt a 2”.|6 · 10", binom(4, 2) + " · " + binom(5, 2) + " = 6 · 10 = <b>60</b>.", "A két eredmény összeadása (16).", "", {16: "Fiúkat ÉS lányokat is választunk: szorzás.", 126: "Ez a megkötés nélküli négyes csapatok száma."}),
 (1, "Legalább egy lány", "4 fiú és 5 lány közül 3 fős csapatot választunk úgy, hogy legalább egy lány legyen benne. Hányféle csapat lehet?", 80, comb(9, 3, lambda s: any(i >= 4 for i in s)),
  "Melyik csapat a „rossz”?|A csupa fiú csapat.|„9 alatt a 3” − „4 alatt a 3”", "84 − 4 = <b>80</b>.", "5 · „8 alatt a 2” = 140 többszörösen számol.", "Esetek: 5·6 + 10·4 + 10 = 80.", {140: "Az „előbb egy lány” módszer többször számol."}),
 (1, "Magyar kártya", "A 32 lapos magyar kártyából 5 lapot húzunk (a sorrend nem számít). Hányféle lehet a lapjaink halmaza?", 201376, C(32, 5),
  "32 elemből 5-öt választunk.|32 · 31 · 30 · 29 · 28 / 120|Számológépen: 32 nCr 5.", binom(32, 5) + " = <b>201 376</b>.", "", "", {24165120: "A lapok sorrendje nem számít: oszd el 5!-sal."}),
 (1, "Két ász", "A 32 lapos magyar kártyából 5 lapot osztanak. Hány leosztásban van pontosan 2 ász (4 ász van)?", 19656, C(4, 2) * C(28, 3),
  "Válaszd külön az ászokat és a többit.|2 ász a 4-ből, 3 lap a 28 nem ászból.|6 · 3276", binom(4, 2) + " · " + binom(28, 3) + " = 6 · 3276 = <b>19 656</b>.", "A maradék 3 lapot 30-ból venni: akkor lehet 3 vagy 4 ász is.", "", {}),
 (1, "Feltétek", "Egy pizzázóban 8 feltét közül akárhányat kérhetünk (akár egyet sem). Hányféle pizza rendelhető?", 256, sum(comb(8, k) for k in range(9)),
  "Minden feltétről külön döntesz.|Kettő lehetőség feltétenként.|2⁸", "2⁸ = <b>256</b>.", "Az üres pizza (feltét nélkül) kihagyása: 255.", "1+8+28+56+70+56+28+8+1 = 256.", {255: "A feltét nélküli pizza is egy lehetőség.", 40320: "A feltétek sorrendje nem számít."}),
 (1, "Két egyforma csapat", "6 diákot két 3 fős csapatra osztunk. A csapatoknak nincs neve. Hányféle beosztás lehet?", 10, len({frozenset([frozenset(s), frozenset(set(range(6)) - set(s))]) for s in combinations(range(6), 3)}),
  "Válaszd ki az egyik csapatot.|„6 alatt a 3” = 20.|A két csapat felcserélése nem ad új beosztást.", "20 / 2 = <b>10</b>.", "A 2-vel osztás elhagyása.", "Rögzítsd, kik vannak egy csapatban Annával: „5 alatt a 2” = 10.", {20: "Az {ABC}|{DEF} és a {DEF}|{ABC} ugyanaz a beosztás."}),
 (1, "Kötelező kérdés", "Egy vizsgán 12 kérdésből 8-at kell megválaszolni, az első kérdés kötelező. Hányféleképpen választhatunk?", 330, comb(12, 8, lambda s: 0 in s),
  "Az első kérdés már eldőlt.|Hány kérdést kell még választani, és hányból?|7-et a 11-ből.", binom(11, 7) + " = <b>330</b>.", "", "„11 alatt a 4” = 330 (a kihagyottakat választjuk).", {495: "A kötelező kérdést is figyelembe kell venni."}),
 (1, "Két párhuzamos", "Egy egyenesen 3, egy vele párhuzamoson 6 pont van. Hány háromszöget határoznak meg?", 63, comb(9, 3, lambda s: not (all(i < 3 for i in s) or all(i >= 3 for i in s))),
  "Összes ponthármas: „9 alatt a 3”.|Mely hármasok nem adnak háromszöget?|Az egy egyenesen levők.", "84 − 1 − 20 = <b>63</b>.", "Csak az egyik egyenes hármasait levonni.", "2+1 elosztás: 3·6 + 3·15 = 63.", {84: "Az egy egyenesen lévő ponthármasok nem háromszögek."}),
 (1, "Téglalapok a rácson", "Egy 3 × 4 kis négyzetből álló rácson (4 vízszintes és 5 függőleges vonal) hány téglalap található?", 60, comb(4, 2) * comb(5, 2),
  "Egy téglalapot négy vonal határol.|2 vízszintes és 2 függőleges vonal.|„4 alatt a 2” · „5 alatt a 2”", "6 · 10 = <b>60</b>.", "A 12 csak a kis négyzeteket számolja.", "", {12: "A nagyobb téglalapok is számítanak."}),
 (1, "Két orvos, három ápoló", "6 orvos és 8 ápoló közül 2 orvost és 3 ápolót küldenek ki. Hányféleképpen?", 840, C(6, 2) * C(8, 3),
  "Két külön kiválasztás, majd szorzás.|„6 alatt a 2” = 15|„8 alatt a 3” = 56", "15 · 56 = <b>840</b>.", "", "", {71: "Szorozni kell a két számot."}),
 (2, "Hányan koccintottak?", "Egy baráti társaságban mindenki mindenkivel koccintott, összesen 45-ször. Hányan voltak?", 10, only(n for n in range(2, 60) if C(n, 2) == 45),
  "n ember: „n alatt a 2” koccintás.|n(n − 1) / 2 = 45|n² − n − 90 = 0", "n = 10 vagy −9; <b>n = 10</b>.", "A 2-vel való szorzás elfelejtése.", "10 · 9 / 2 = 45.", {9: "9 ember 36-szor koccintana."}),
 (2, "Alatta a kettő", "Melyik n természetes számra igaz, hogy „n alatt a n−2” egyenlő 55?", 11, only(n for n in range(2, 60) if C(n, n - 2) == 55),
  "Használd a szimmetriát.|„n alatt a n−2” = „n alatt a 2”|n(n − 1) = 110", "n(n − 1)/2 = 55 → <b>n = 11</b>.", "", "11 · 10 / 2 = 55.", {10: "10 alatt a 8 = 45."}),
 (2, "Részhalmazok száma", "Egy halmaznak 128 részhalmaza van. Hány eleme van?", 7, only(n for n in range(0, 20) if 2 ** n == 128),
  "Hány részhalmaza van egy n elemű halmaznak?|2ⁿ = 128|Duplázgass!", "2⁷ = 128, tehát <b>7</b> eleme van.", "128 / 2 = 64.", "", {64: "A részhalmazok száma hatvány: 2ⁿ."}),
 (2, "Szimmetria", "Mennyi n, ha „n alatt a 3” egyenlő „n alatt a 7”-tel (n ≥ 7)?", 10, only(n for n in range(7, 40) if C(n, 3) == C(n, 7)),
  "Ne írd fel a képleteket!|Mikor egyenlő két binomiális együttható ugyanabban a sorban?|3 + 7 = n", "A szimmetria miatt 7 = n − 3, tehát <b>n = 10</b>.", "", "„10 alatt a 3” = 120 = „10 alatt a 7”.", {4: "n legalább 7."}),
 (2, "Egy taggal több", "Ha egy n fős társaságba még egy ember érkezik, a lehetséges kétfős párok száma 9-cel nő. Mennyi n?", 9, only(n for n in range(2, 60) if C(n + 1, 2) - C(n, 2) == 9),
  "Az új ember hány párt alkothat?|Mindenkivel egyet.|Tehát n új pár.", "Az új ember n új párt hoz, ezért <b>n = 9</b>.", "", "(n+1)n/2 − n(n−1)/2 = n.", {10: "n az eredeti létszám, az új ember érkezése előtt."}),
 (2, "Hány kör?", "Egy n szög csúcsai közül 3-at kiválasztva éppen 84 háromszöget kapunk. Mennyi n?", 9, only(n for n in range(3, 40) if C(n, 3) == 84),
  "„n alatt a 3” = 84.|Harmadfokú egyenlet helyett próbálgass!|„8 alatt a 3” = 56, …", "Értéktáblázat: 35 (n=7), 56 (n=8), <b>84 (n=9)</b>. Mivel az érték szigorúan nő, ez az egyetlen megoldás.", "", "9 · 8 · 7 / 6 = 84.", {8: "8 csúccsal 56 háromszög van.", 10: "10 csúccsal 120 háromszög van."}),
 (3, "Legalább két király", "A 32 lapos magyar kártyából 4 lapot húzunk. Hány húzásban van legalább 2 király (4 király van)?", 2381, sum(C(4, i) * C(28, 4 - i) for i in range(2, 5)),
  "Esetek: 2, 3 vagy 4 király.|2 király: 6 · 378; 3 király: 4 · 28.|4 király: 1.", "6 · 378 + 4 · 28 + 1 = 2268 + 112 + 1 = <b>2381</b>.", "„Előbb 2 király, aztán bármi” többszörösen számol.", "Komplementer: 35960 − 20475 − 4 · 3276 = 2381.", {2610: "Az „előbb két király” módszer a 3 és 4 királyos eseteket többször számolja."}),
 (3, "Pontosan három találat", "Az ötös lottón (5 szám a 90-ből) hányféle húzás ad egy adott szelvényen pontosan 3 találatot?", 35700, C(5, 3) * C(85, 2),
  "3 eltalált szám a megjelölt 5-ből.|A másik 2 húzott szám a 85 nem jelölt közül.|10 · 3570", binom(5, 3) + " · " + binom(85, 2) + " = 10 · 3570 = <b>35 700</b>.", "A maradék 2 számot a 87-ből venni.", "", {}),
 (3, "Nem együtt", "10 emberből 4 fős bizottságot választunk. Anna és Bea nem lehet egyszerre tagja. Hányféle bizottság lehet?", 182, comb(10, 4, lambda s: not (0 in s and 1 in s)),
  "Mi a rossz eset?|Anna és Bea is benne: a maradék 2 tagot 8-ból.|„10 alatt a 4” − „8 alatt a 2”", "210 − 28 = <b>182</b>.", "Azokat is levonni, ahol csak az egyikük van benne.", "Egyikük sem: 70; pontosan egyikük: 2 · 56 = 112; összesen 182.", {70: "Az egyikük benne lehet!", 140: "Csak a „mindketten” eset a rossz."}),
 (3, "Házaspárok", "5 házaspár találkozik. Mindenki mindenkivel kezet fog, kivéve a saját párját. Hány kézfogás történik?", 40, comb(10, 2, lambda s: s[0] // 2 != s[1] // 2),
  "10 ember, először mindenki mindenkivel.|Hány „tiltott” pár van?|45 − 5", binom(10, 2) + " − 5 = <b>40</b>.", "A 10 · 8 = 80 minden kézfogást kétszer számol.", "10 · 8 / 2 = 40.", {80: "Felezni kell.", 45: "A házaspárok egymással nem fognak kezet."}),
 (3, "Könyvek három gyereknek", "9 különböző könyvet osztunk szét Ali, Bea és Cili között úgy, hogy mindegyikük 3-at kap. Hányféleképpen lehet?", 1680, C(9, 3) * C(6, 3),
  "Először Ali könyveit válaszd ki.|Aztán Bea a maradék 6-ból.|Cilié a maradék.", binom(9, 3) + " · " + binom(6, 3) + " · 1 = 84 · 20 = <b>1680</b>.", "A 6-tal osztás itt hibás: a gyerekek különbözők.", "9! / (3!·3!·3!) = 1680.", {280: "A gyerekek különböznek: nem kell osztani 3!-sal."}),
 (3, "Átlók metszéspontjai", "Egy konvex 8-szög átlói közül semelyik három nem megy át egy ponton. Hány metszéspontja van az átlóknak a sokszög belsejében?", 70, comb(8, 4),
  "Egy belső metszésponthoz hány csúcs tartozik?|Két egymást metsző átló: 4 csúcs.|Bármely 4 csúcs pontosan egy metszéspontot ad.", "Minden 4 csúcshoz pontosan egy belső metszéspont: " + binom(8, 4) + " = <b>70</b>.", "Az átlópárok száma (190) a nem metsző párokat is tartalmazza.", "Négyszögnél 1, ötszögnél 5 – egyezik a képlettel.", {190: "Nem minden átlópár metszi egymást belül."}),
]

Q = [
 (0, "Melyik feladatban nem számít a sorrend?", ["Első, második, harmadik díj", "3 fős küldöttség", "PIN-kód", "Ülésrend"], 1, ["A díjak különbözők.", "A tagok egyenrangúak.", "A jegyek sorrendje számít.", "A helyek különbözők."]),
 (1, "Mennyi „7 alatt a 2”?", None, 21, "7 · 6 / 2 = 21."),
 (1, "Melyik egyenlő „15 alatt a 13”-mal?", ["„15 alatt a 2”", "„13 alatt a 2”", "15 · 13", "„15 alatt a 3”"], 0, ["Szimmetria: 15 − 13 = 2.", "A felső szám marad.", "Ez nem binomiális együttható.", "15 − 13 = 2, nem 3."]),
 (1, "Mennyi „9 alatt a 0”?", None, 1, "Semmit egyféleképpen választhatunk."),
 (0, "6 emberből 3 fős csapat: hányféle?", None, 20, "6 · 5 · 4 / 6 = 20."),
 (2, "3 fiúból 2, 4 lányból 1: hányféle csapat?", None, 12, "3 · 4 = 12."),
 (2, "Egy 4 elemű halmaz részhalmazainak száma?", None, 16, "2⁴ = 16."),
 (2, "5 emberből 2 fős csapat, amelyben Ede benne van: hányféle?", None, 4, "Ede mellé 1 ember a 4-ből."),
 (2, "Hogyan számolnád: „legalább egy piros” 3 lap közt?", ["Összes − egy piros sincs", "Egy piros · a többi bármi", "Összes − minden piros", "Piros + nem piros"], 0, ["Komplementer – így a legegyszerűbb.", "Ez többszörösen számol.", "A „minden piros” nem a „legalább egy” ellentéte.", "Ennek nincs értelme."]),
 (3, "„n alatt a 2” = 15. Mennyi n?", None, 6, "6 · 5 / 2 = 15."),
 (3, "Egy halmaznak 32 részhalmaza van. Hány eleme van?", None, 5, "2⁵ = 32."),
 (0, "20 ember közül 2 ugyanolyan jegyet sorsolunk ki: hányféle eredmény?", None, 190, "20 · 19 / 2 = 190."),
]

B = [
 ("Csapatválasztás", "6 emberből hányféle 3 fős csapat lehet?", ["Az első tag 6-féle.", "A második 5-féle, a harmadik 4-féle.", "Tehát 6 · 5 · 4 = 120 csapat."], 2, "A csapat tagjai egyenrangúak: minden csapatot 3! = 6-szor számoltunk.", "120 / 6 = 20."),
 ("Legalább egy", "4 fiú, 3 lány: 2 fős pár legalább egy lánnyal.", ["Először kiválasztok egy lányt: 3 lehetőség.", "Mellé bárkit a maradék 6-ból: 6 lehetőség.", "3 · 6 = 18."], 1, "A két lányból álló párt kétszer számoljuk (előbb az egyiket, majd a másikat választva).", "„7 alatt a 2” − „4 alatt a 2” = 21 − 6 = 15."),
 ("Binomiális", "Számold ki „8 alatt a 3”-at.", ["„8 alatt a 3” = 8! / 3!.", "8! / 3! = 40320 / 6.", "Az eredmény 6720."], 0, "A nevezőben (8 − 3)! = 5! is szerepel.", "8! / (3! · 5!) = 56."),
 ("Kártya", "32 lapból 3 lap, pontosan 1 ász.", ["1 ászt választok a 4-ből: 4.", "A másik 2 lapot a maradék 31-ből: „31 alatt a 2” = 465.", "4 · 465 = 1860."], 1, "A maradék 31 lapban még 3 ász van: így 2 vagy 3 ász is kijöhet.", "4 · „28 alatt a 2” = 4 · 378 = 1512."),
 ("Két csapat", "8 diákot két 4 fős, név nélküli csapatra osztunk.", ["Az egyik csapatot „8 alatt a 4” = 70-féleképpen választom.", "A másik csapat a maradék: 1 lehetőség.", "Tehát 70 beosztás."], 2, "Minden beosztást kétszer számoltunk: egyszer az egyik, egyszer a másik csapatot választva.", "70 / 2 = 35."),
 ("Részhalmaz", "Egy 5 elemű halmaz hány részhalmazt tartalmaz?", ["1 elemű 5 van, 2 elemű 10.", "3 elemű 10, 4 elemű 5, 5 elemű 1.", "Összesen 5 + 10 + 10 + 5 + 1 = 31."], 2, "Az üres halmaz is részhalmaz.", "32 = 2⁵."),
]

SK = ["Felismerés", "Binomiális együttható", "Összetett kiválasztás", "Visszafelé"]
CH = [
 lib.chapter("halmaz", "Sorrend nélkül", "Ha a sorrend nem számít", "Csapat, küldöttség, lottószámok: csak az a kérdés, <b>kik</b> vannak benne.", c1),
 lib.chapter("binom", "Binomiális együttható", "A binomiális együttható", "Egy jelölés, amelyet ki kell tudnod számolni – kézzel és géppel is.", c2),
 lib.chapter("pascal", "Pascal-háromszög", "A Pascal-háromszög", "A binomiális együtthatók térképe, tele mintázatokkal.", c3),
 lib.chapter("osszetett", "Összetett", "Részhalmazok és összetett kiválasztások", "Több csoport, „legalább”, „legfeljebb”, akárhány elem.", c4),
] + lib.std_chapters("m4", E, B, P, Q, SK, ["halmaz", "binom", "osszetett", "binom"])

MOD = dict(key="m4", num=4, title="Kiválasztás sorrend nélkül", short="Kiválasztás sorrend nélkül",
           tagline="Csapatok, lapok, lottó: kombinációk és binomiális együtthatók.",
           card="Kombinációk, binomiális együttható, Pascal-háromszög, részhalmazok.", chapters=CH, js=JS)
