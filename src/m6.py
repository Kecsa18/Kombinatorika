# -*- coding: utf-8 -*-
"""6. modul: stratégiák – melyik módszer, mikor."""
from itertools import permutations, product, combinations
import lib
from lib import C, F, V, cnt, only, words, ndistinct, arr, adj, ask, choose, reveal, note, adv, card, ex, slots, table, binom, blocks

c1 = ("<p>A legtöbb hiba nem számolási, hanem <b>modellválasztási</b> hiba. Ez a három kérdés a helyes útra visz. Vegyél elő egy feladatot, és válaszolj!</p>"
      + card("Döntési térkép", '<div id="m6d"></div>', "Interaktív")
      + table(["Minden elemet?", "Sorrend?", "Ismétlés?", "Modell", "Képlet"], [
          ["igen", "számít", "nincs", "sorba rendezés", "n!"],
          ["igen", "számít", "egyforma elemek", "sorba rendezés azonosakkal", "n! / (k! · l! · …)"],
          ["nem, k-t", "számít", "nincs", "kiválasztás sorrenddel", "n! / (n − k)!"],
          ["nem, k-t", "számít", "lehet", "kiválasztás ismétléssel", "n<sup>k</sup>"],
          ["nem, k-t", "nem számít", "nincs", "kombináció", binom("n", "k")],
          ["akárhányat", "nem számít", "nincs", "részhalmazok", "2<sup>n</sup>"]])
      + note("Ha egyik sem illik rá", "Sok feladat több lépésből áll. Bontsd <b>esetekre</b>, vagy <b>egymás utáni döntésekre</b>, és mindegyikre külön alkalmazd a modellt.", "lav")
      )

SCEN = [
 ("Hatan egy csónakban 6 helyre ülnek egymás mögé.", 0, "Mindenki kap helyet, a sorrend számít."),
 ("Egy 20 fős csoportból 3 ember megy takarítani.", 3, "Egyenrangúak: a sorrend nem számít."),
 ("Egy 20 fős csoportból kapitányt, kormányost és evezőst választunk.", 1, "Három különböző szerep."),
 ("Egy 4 jegyű zárkód a 0–9 jegyekből.", 2, "A jegyek ismétlődhetnek, a sorrend számít."),
 ("Az APA szó betűiből hány szó rakható ki?", 0, "Minden betű helyet kap; az egyforma A-k miatt osztani is kell."),
 ("Egy 32 lapos pakliból 4 lapot osztanak.", 3, "A lapok sorrendje a kézben nem számít."),
 ("Egy kockát ötször feldobunk, a sorrendet feljegyezzük.", 2, "Öt hely, mindegyiken 6 lehetőség."),
 ("Tíz futó közül az arany, ezüst, bronz kiosztása.", 1, "Különböző érmek."),
 ("Egy 8 tagú társaság minden tagja mindegyikkel sakkozik egyszer.", 3, "Egy parti = egy kétfős halmaz."),
]
MODELS = ["Sorba rendezés", "Kiválasztás, sorrend számít", "Ismétléssel (nᵏ)", "Kiválasztás, sorrend nem számít"]
c2 = ("<p>Ne számolj semmit! Csak döntsd el, melyik modell illik a helyzetre. Ha tévedsz, olvasd el a magyarázatot.</p>"
      + "".join(choose(q, [(m, i == ans, why if i == ans else "Gondold végig: minden elem szerepel? Számít a sorrend? Lehet ismétlés?") for i, m in enumerate(MODELS)]) for q, ans, why in SCEN))

c3 = ("<p>Néha sokkal könnyebb azt megszámolni, ami <b>nem</b> jó. A „legalább egy”, „nem mind egyforma”, „van benne” kifejezések erre csábítanak.</p>"
      + card("Komplementer-labor", '<p>Két kockával dobunk. Melyik feltételt vizsgáljuk?</p><div class="row" id="m6kb"></div><div class="dice" id="m6kg"></div><p class="eq" id="m6ke"></p><p class="msg" id="m6km"></p>', "36 mező")
      + note("A komplementer szabály", "jó esetek = összes eset − rossz esetek. Előtte mindig fogalmazd meg pontosan a tagadást: „legalább egy” ↔ „egy sem”; „mind különböző” ↔ „van két egyforma”.", "warm")
      + choose("Mi a tagadása annak, hogy „legfeljebb egy lány van a csapatban”?", [
          ("Egy lány sincs.", False, "Ez része a „legfeljebb egy”-nek."),
          ("Legalább két lány van.", True, "Igen: 0 vagy 1 helyett 2, 3, …"),
          ("Pontosan egy lány van.", False, "Ez nem tagadás."),
          ("Mind lányok.", False, "A 2 lányos csapat sem „legfeljebb egy”.")])
      + ask("Hány olyan háromjegyű szám van, amelyben a jegyek nem mind egyformák?", 891, "900 háromjegyű, ebből 9 csupa egyforma: 900 − 9 = 891.")
      )

c4 = ("<h3>Halmazok átfedése</h3><p>Ha két tulajdonság egyszerre is előfordulhat, a sima összeadás duplán számol. A Venn-diagram mutatja a négy tartományt.</p>"
      + card("Szitagép", '<div class="row"><label for="m6u">Osztálylétszám:</label><input type="range" id="m6u" min="20" max="40" value="32"><output id="m6uo"></output></div><div class="row"><label for="m6a">Focizik:</label><input type="range" id="m6a" min="0" max="30" value="18"><output id="m6ao"></output></div><div class="row"><label for="m6b">Kosarazik:</label><input type="range" id="m6b" min="0" max="30" value="14"><output id="m6bo"></output></div><div class="row"><label for="m6ab">Mindkettő:</label><input type="range" id="m6ab" min="0" max="30" value="6"><output id="m6abo"></output></div>'
             '<svg class="fig" id="m6v" viewBox="0 0 320 200" style="width:320px" role="img" aria-label="Venn-diagram"></svg><p class="eq" id="m6ve"></p><p class="msg" id="m6vm"></p>', "Csúszkák")
      + note("Szitaformula két halmazra", "|A ∪ B| = |A| + |B| − |A ∩ B|. Egyik sem: összes − |A ∪ B|.")
      + adv("Három halmaz", "<p class='eq'>|A∪B∪C| = |A|+|B|+|C| − |A∩B| − |A∩C| − |B∩C| + |A∩B∩C|</p><p>A háromszoros közös részt háromszor hozzáadtuk, majd háromszor levontuk, ezért egyszer vissza kell adni.</p>")
      )

c5 = ("<p>Ha a feladat „vagy” szerkezetű, vagy a lehetőségek száma egy döntéstől függ, <b>esetekre bontunk</b>. A jó esetszétválasztás <b>teljes</b> (minden esetet lefed) és <b>átfedés nélküli</b>.</p>"
      + reveal("Háromjegyű páros számok különböző jegyekkel", [
          "Két kötött hely: az utolsó (páros) és az első (nem 0). Ezek „ütköznek”, mert a 0 páros.",
          "1. eset: utolsó jegy 0 → első 9, középső 8: <b>72</b>.",
          "2. eset: utolsó jegy 2, 4, 6, 8 → 4 lehetőség; első: nem 0 és nem az utolsó: 8; középső: 8 → <b>256</b>.",
          "Összesen 72 + 256 = <b>328</b>."])
      + note("Négy taktika egy lapon", "① A legkötöttebb helyet töltsd ki először. ② Egymás mellett: ragaszd össze. ③ „Legalább”: nézd meg a tagadást. ④ Ha a döntés száma változik: esetek.")
      )

JS = r"""
const {$,$$,el,msg}=K;
/* döntési térkép */
const T={q:'Az összes elem sorra kerül? (pl. mindenki beáll a sorba)',y:{q:'Van köztük egyforma?',y:{r:'Sorba rendezés azonos elemekkel',f:'n! / (k! · l! · …)'},n:{r:'Sorba rendezés',f:'n!'}},
 n:{q:'Számít a sorrend (vagy a szerep)?',y:{q:'Ugyanaz az elem többször is jöhet?',y:{r:'Kiválasztás ismétléssel',f:'nᵏ'},n:{r:'Kiválasztás sorrenddel',f:'n! / (n − k)!'}},n:{q:'Rögzített, hogy hány elemet választunk?',y:{r:'Kiválasztás sorrend nélkül',f:'n alatt a k'},n:{r:'Részhalmazok',f:'2ⁿ'}}}};
let path=[];
function tree(){
  let n=T;const trail=[];path.forEach(a=>{trail.push(n.q+' <b>'+(a?'igen':'nem')+'</b>');n=a?n.y:n.n});
  const box=$('m6d');box.innerHTML=(trail.length?'<ol class="steps">'+trail.map(t=>'<li>'+t+'</li>').join('')+'</ol>':'');
  if(n.r){box.appendChild(el('p',{class:'eq'},n.r+': '+n.f));const b=el('button',{type:'button',class:'btn'},'Új feladat, elölről');b.onclick=()=>{path=[];tree()};box.appendChild(b)}
  else{box.appendChild(el('p',{},'<b>'+n.q+'</b>'));const r=el('div',{class:'row'});[['Igen',true],['Nem',false]].forEach(([t,v])=>{const b=el('button',{type:'button',class:'btn primary'},t);b.onclick=()=>{path.push(v);tree()};r.appendChild(b)});if(path.length){const b=el('button',{type:'button',class:'btn'},'← Vissza');b.onclick=()=>{path.pop();tree()};r.appendChild(b)}box.appendChild(r)}
}
tree();
/* komplementer */
const conds=[['legalább egy 6-os',(a,b)=>a===6||b===6,'egy 6-os sincs: 5 · 5 = 25'],['nem egyforma',(a,b)=>a!==b,'egyforma: 6'],['a szorzat páros',(a,b)=>a*b%2===0,'mindkettő páratlan: 9'],['az összeg legalább 4',(a,b)=>a+b>=4,'az összeg 2 vagy 3: 3'],['nem mindkettő 4-nél nagyobb',(a,b)=>!(a>4&&b>4),'mindkettő 5 vagy 6: 4']];
let cells='<div class="h"></div>';for(let j=1;j<=6;j++)cells+='<div class="h"><b>'+j+'</b></div>';
for(let i=1;i<=6;i++){cells+='<div class="h"><b>'+i+'</b></div>';for(let j=1;j<=6;j++)cells+='<div data-a="'+i+'" data-b="'+j+'">'+i+';'+j+'</div>'}
$('m6kg').innerHTML=cells;
conds.forEach(([name,f,bad],i)=>{const b=el('button',{type:'button',class:'btn','aria-pressed':'false'},name);$('m6kb').appendChild(b);b.onclick=()=>{let n=0;$$('#m6kg [data-a]').forEach(c=>{const on=f(+c.dataset.a,+c.dataset.b);c.classList.toggle('lit',on);if(on)n++});$$('#m6kb button').forEach(x=>x.setAttribute('aria-pressed',x===b));$('m6ke').textContent='36 − '+(36-n)+' = '+n;msg($('m6km'),'Rossz eset: '+bad+'. A fehér mezők sokkal kevesebben vannak – őket érdemes számolni.')}});
$('m6kb').firstElementChild.click();
/* szita */
function venn(){
  const U=+$('m6u').value,A=+$('m6a').value,B=+$('m6b').value,X=+$('m6ab').value;
  [['m6uo',U],['m6ao',A],['m6bo',B],['m6abo',X]].forEach(([i,v])=>$(i).textContent=v);
  const onlyA=A-X,onlyB=B-X,un=A+B-X,none=U-un,ok=onlyA>=0&&onlyB>=0&&none>=0;
  $('m6v').innerHTML='<rect x="4" y="4" width="312" height="192" rx="14" fill="#f4f6ee" stroke="#86a28f"/><circle cx="125" cy="98" r="76" fill="#f4b184" fill-opacity=".55" stroke="#c47a47" stroke-width="2"/><circle cx="195" cy="98" r="76" fill="#a9d0bd" fill-opacity=".55" stroke="#3b8567" stroke-width="2"/>'
   +[[86,104,ok?onlyA:'?'],[160,104,ok?X:'?'],[234,104,ok?onlyB:'?'],[38,184,ok?none:'?']].map(p=>'<text x="'+p[0]+'" y="'+p[1]+'" text-anchor="middle" font-size="22" font-weight="700" fill="#203b34">'+p[2]+'</text>').join('')
   +'<text x="92" y="20" text-anchor="middle" font-size="14" fill="#8a4b1f" font-weight="700">foci</text><text x="232" y="20" text-anchor="middle" font-size="14" fill="#245844" font-weight="700">kosár</text>';
  $('m6ve').textContent=ok?'legalább az egyik: '+A+' + '+B+' − '+X+' = '+un+'; egyik sem: '+U+' − '+un+' = '+none:'Ez a négy adat ellentmond egymásnak.';
  msg($('m6vm'),ok?'':(X>Math.min(A,B)?'A „mindkettő” nem lehet több, mint bármelyik sportolók száma.':'Az egyesítés nem lehet nagyobb az osztálynál.'),ok?'':'bad');
}
['m6u','m6a','m6b','m6ab'].forEach(i=>$(i).addEventListener('input',venn));venn();
"""

def n3(cond):
    return cnt(range(100, 1000), cond)

assert n3(lambda v: v % 2 == 0 and len(set(str(v))) == 3) == 328
assert n3(lambda v: len(set(str(v))) > 1) == 891

E = [
 ex("Nem mind egyforma", "komplementer", "Hány olyan háromjegyű szám van, amelynek jegyei közt van legalább két különböző?",
    ["Összes háromjegyű: 900.", "Rossz: 111, 222, …, 999 – 9 darab."], "900 − 9 = 891", "A közvetlen esetszétválasztás (két egyforma / mind különböző) is jó, de hosszabb: 243 + 648."),
 ex("Osztály-felmérés", "szita", "Egy 34 fős osztályban 20-an tanulnak angolul, 17-en németül, és 6-an egyiket sem. Hányan tanulják mindkét nyelvet?",
    ["Legalább az egyiket 34 − 6 = 28-an.", "28 = 20 + 17 − x."], "x = 9", "A 20 + 17 = 37 több, mint a létszám – ebből látszik az átfedés."),
 ex("Esetek két kötöttséggel", "esetek", "A 0, 1, 2, 3, 4 jegyekből (mindegyik legfeljebb egyszer) hány háromjegyű, 5-tel osztható vagy páratlan szám írható fel?",
    ["Ez azt jelenti: az utolsó jegy 0, 1 vagy 3 (5-ös nincs).", "0 végű: 4 · 3 = 12.", "1 vagy 3 végű (2 eset): első nem 0 és nem az utolsó: 3; közép: 3 → 2 · 3 · 3 = 18."], "12 + 18 = 30", "A 0-ra végződő és a páratlanra végződő esetet egy szorzattal akarni megoldani."),
 ex("Több lépés egyszerre", "szorzás + kombináció", "Egy iskolából 5 fiú és 6 lány jelentkezett egy vetélkedőre. 2 fiút és 2 lányt választunk, majd a négytagú csapatból szóvivőt jelölünk. Hányféleképpen?",
    ["Fiúk: " + binom(5, 2) + " = 10, lányok: " + binom(6, 2) + " = 15.", "A szóvivő a négy tag egyike: 4."], "10 · 15 · 4 = 600", "A szóvivőt a 11 jelentkező közül választani – csak a csapattagok közül lehet."),
 ex("Valószínűség komplementerrel", "legalább egy", "Négyszer dobunk érmét. Mekkora a valószínűsége, hogy legalább egy fej lesz?",
    ["Összes sorozat: 2⁴ = 16.", "Rossz: csupa írás, 1 eset."], "p = 15 / 16", "A „pontosan egy fej” (4/16) valószínűségét számolni."),
]
assert cnt(permutations("01234", 3), lambda t: t[0] != "0" and t[2] in "013") == 30
assert cnt(combinations(range(5), 2)) * cnt(combinations(range(6), 2)) * 4 == 600

def letters(s, k):
    return len(set(permutations(s, k)))

P = [
 (0, "Komplementer alapok", "Hány kétjegyű számban szerepel legalább egy 5-ös számjegy?", 18, cnt(range(10, 100), lambda v: "5" in str(v)), "Összes kétjegyű: 90.|5-ös nélküli: 8 · 9.|90 − 72", "90 − 72 = <b>18</b>.", "Az 55 kétszeri számolása (19).", "Egyesek: 9, tízesek: 10, közös 1: 18.", {19: "Az 55-öt kétszer számoltad."}),
 (0, "Sport", "30 diákból 17 úszik, 12 fut, 5 mindkettőt. Hányan űzik legalább az egyiket?", 24, len(set(range(17)) | set(range(12, 24))), "Add össze a két csoportot.|A közöset kétszer számoltad.|17 + 12 − 5", "17 + 12 − 5 = <b>24</b>.", "29 – a közös rész duplázása.", "Csak úszik 12, csak fut 7, mindkettő 5.", {29: "A mindkettőt csinálók kétszer szerepelnek."}),
 (0, "Egyik sem", "Az előző osztályban hányan nem sportolnak a kettő közül egyiket sem?", 6, 30 - len(set(range(17)) | set(range(12, 24))), "Hányan sportolnak legalább egyet?|24|30 − 24", "30 − 24 = <b>6</b>.", "30 − 29 = 1.", "", {1: "Előbb az egyesítést számold ki helyesen."}),
 (0, "Modellválasztás: díszítés", "8 különböző dísz közül 3-at akasztunk ki egy sorba a falra, a sorrend látszik. Hányféleképpen?", 336, V(8, 3), "Kiválasztasz és sorba rakod.|Számít a sorrend.|8 · 7 · 6", "8 · 7 · 6 = <b>336</b>.", "", "", {56: "A sorrend a falon látszik."}),
 (0, "Modellválasztás: ajándék", "8 különböző dísz közül 3-at ajándékba csomagolunk egy dobozba. Hányféle csomag lehet?", 56, C(8, 3), "A dobozban nincs sorrend.|„8 alatt a 3”|336 / 6", binom(8, 3) + " = <b>56</b>.", "", "", {336: "A dobozban a sorrend nem számít."}),
 (0, "Menü", "3 előétel, 4 főétel, 2 desszert: hány háromfogásos menü van?", 24, cnt(product(range(3), range(4), range(2))), "Egymás utáni döntések.|Szorzás.|3 · 4 · 2", "3 · 4 · 2 = <b>24</b>.", "9 = 3 + 4 + 2.", "", {9: "Itt mindhárom fogást választod."}),
 (0, "Vagy-vagy", "Egy boltban 6 féle csoki és 4 féle keksz van. Egyetlen édességet veszünk. Hány lehetőség van?", 10, len(range(6)) + len(range(4)), "Egyet veszel.|Csoki VAGY keksz.|6 + 4", "6 + 4 = <b>10</b>.", "24 egy csoki és egy keksz lenne.", "", {24: "Csak egy édességet veszel."}),
 (0, "Ragasztás", "5 ember sorban, kettő ragaszkodik ahhoz, hogy egymás mellett álljon. Hány sorrend?", 48, arr(5, lambda t: adj(t, 0, 1)), "Blokk.|4! a blokkal.|· 2", "4! · 2 = <b>48</b>.", "", "", {24: "A blokkon belüli csere."}),
 (1, "Nem egymás mellett", "6 ember sorban áll, A és B nem állhat egymás mellett. Hány sorrend lehetséges?", 480, arr(6, lambda t: not adj(t, 0, 1)), "Komplementer.|720 − a szomszédos esetek|5! · 2 = 240", "720 − 240 = <b>480</b>.", "720 − 120 = 600: a blokk két sorrendje kimaradt.", "Rés: 4! = 24, 5 résből 2 sorrenddel: 20; 24 · 20 = 480.", {600: "A blokkon belül 2 sorrend van."}),
 (1, "Legalább egy magánhangzó", "Az A, B, C, D, E betűkből háromjelű (ismétlés nélküli) kódokat készítünk. Hány tartalmaz legalább egy magánhangzót (A vagy E)?", 54, cnt(permutations("ABCDE", 3), lambda t: "A" in t or "E" in t), "Összes: 5 · 4 · 3.|Magánhangzó nélkül: B, C, D.|60 − 6", "60 − 6 = <b>54</b>.", "A „pontosan egy” számítása.", "", {}),
 (1, "Páros három különböző jegyből", "Hány háromjegyű páros szám van, amelynek jegyei különbözők?", 328, n3(lambda v: v % 2 == 0 and len(set(str(v))) == 3), "Esetek az utolsó jegy szerint.|0 végű: 9 · 8.|Nem 0 páros: 4 · 8 · 8.", "72 + 256 = <b>328</b>.", "5 · 9 · 8 = 360: a 0-val kezdődők is benne.", "", {360: "Az első helyre a 0 nem írható."}),
 (1, "Színes zászlók", "3 sávos zászlót festünk 4 színből úgy, hogy a szomszédos sávok különbözzenek. Hányféle?", 36, cnt(product(range(4), repeat=3), lambda t: t[0] != t[1] != t[2]), "Balról jobbra.|Első 4, második 3.|Harmadik: a másodiktól különböző: 3.", "4 · 3 · 3 = <b>36</b>.", "4 · 3 · 2 = 24: a 1. és 3. sáv lehet azonos.", "", {24: "Az 1. és 3. sáv azonos is lehet."}),
 (1, "Küldöttség feltétellel", "7 fiú és 5 lány közül 4 fős küldöttség 2 fiúval és 2 lánnyal. Hányféle?", 210, C(7, 2) * C(5, 2), "Két független választás.|21 és 10|Szorzás.", "21 · 10 = <b>210</b>.", "", "", {31: "Szorozni kell."}),
 (1, "Legfeljebb egy lány", "7 fiú és 5 lány közül 4 fős küldöttség legfeljebb egy lánnyal. Hányféle?", 210, sum(C(5, i) * C(7, 4 - i) for i in (0, 1)), "Esetek: 0 vagy 1 lány.|0: „7 alatt a 4” = 35.|1: 5 · „7 alatt a 3” = 175.", "35 + 175 = <b>210</b>.", "A 0 lányos esetet kihagyni.", "", {175: "A lány nélküli eset is „legfeljebb egy”."}),
 (1, "Vizsgatételek", "20 tételből egy diák 15-öt megtanult. 2 tételt húz. Hány húzásban tudja mindkettőt?", 105, C(15, 2), "Csak a megtanultak közül.|„15 alatt a 2”|15 · 14 / 2", binom(15, 2) + " = <b>105</b>.", "", "", {210: "A sorrend nem számít."}),
 (1, "Legalább az egyiket", "Az előző diáknál hány húzásban van legalább egy olyan tétel, amelyet tud?", 180, C(20, 2) - C(5, 2), "Mi a rossz? Egyiket sem tudja.|„5 alatt a 2” = 10.|190 − 10", "190 − 10 = <b>180</b>.", "15 · 19 = 285 többszörösen számol.", "", {285: "Az „előbb egy tudottat” módszer duplán számol."}),
 (1, "Szavak egyforma betűkkel", "Hány „szó” rakható ki a KAKAÓ betűiből (K, K, A, A, Ó)?", 30, ndistinct("KAKAÓ"), "5 betű, két pár egyforma.|5! / (2! · 2!)|120 / 4", "5! / (2! · 2!) = <b>30</b>.", "Az Ó és az A azonosnak vétele.", "", {120: "Az egyforma betűk cseréje nem látszik.", 10: "Az Ó külön betű."}),
 (1, "Oszthatóság", "1-től 100-ig hány egész szám osztható 4-gyel vagy 6-tal?", 33, cnt(range(1, 101), lambda v: v % 4 == 0 or v % 6 == 0), "25 darab osztható 4-gyel, 16 darab 6-tal.|A közös rész: 12-vel oszthatók.|8 darab", "25 + 16 − 8 = <b>33</b>.", "A közös részt 24-gyel számolni.", "", {37: "A közös rész a 12 (legkisebb közös többszörös) többszöröseiből áll.", 41: "Vond le a közös részt."}),
 (2, "Átfedés keresése", "Egy 40 fős évfolyamon 25-en sportolnak, 22-en zenélnek, mindenki csinál legalább egyet. Hányan csinálják mindkettőt?", 7, only(x for x in range(0, 23) if 25 + 22 - x == 40), "Egyesítés = 40.|25 + 22 − x = 40|x = ?", "x = 25 + 22 − 40 = <b>7</b>.", "", "", {47: "Ez az összeg, a közös rész ebből 47 − 40."}),
 (2, "Hány jegyű?", "A 0 és 1 jelekből álló n hosszú sorozatok közül 31 tartalmaz legalább egy 1-est. Mennyi n?", 5, only(n for n in range(1, 20) if 2 ** n - 1 == 31), "Komplementer: csupa 0 egy van.|2ⁿ − 1 = 31|2ⁿ = 32", "2ⁿ − 1 = 31 → <b>n = 5</b>.", "", "", {}),
 (2, "Létszám", "Egy csapatból 2 fős párt választunk. A párok közül 15-ben benne van Gergő vagy Hanna (vagy mindkettő). Hány tagú a csapat?", 9, only(n for n in range(3, 60) if C(n, 2) - C(n - 2, 2) == 15), "Komplementer: egyikük sincs benne.|„n alatt a 2” − „n−2 alatt a 2” = 15|2n − 3 = 15", "2n − 3 = 15 → <b>n = 9</b>.", "A „mindkettő” esetet kétszer számolni.", "9: 36 − 21 = 15.", {}),
 (2, "Karszalagok", "Egy táborban mindenki visel kék vagy piros karszalagot, néhányan mindkettőt. 18-an viselnek kéket, 15-en pirosat, 4-en mindkettőt. Hányan vannak a táborban?", 29, len(set(range(18)) | set(range(14, 29))), "Egyesítés.|18 + 15|− 4", "18 + 15 − 4 = <b>29</b>.", "", "", {33: "A mindkét karszalagot viselők kétszer szerepelnek."}),
 (2, "Menüszám", "Egy étteremben n leves és 5 főétel van. A vendég levest is, főételt is választhat, vagy kihagyhatja a levest. 30 féle rendelés lehet. Mennyi n?", 5, only(n for n in range(0, 40) if (n + 1) * 5 == 30), "Leves: n + 1 lehetőség.|(n + 1) · 5 = 30|n = ?", "(n + 1) · 5 = 30 → <b>n = 5</b>.", "n = 6: a „nem kérek” lehetőséget elfelejteni.", "", {6: "A 6 az n + 1."}),
 (3, "Egymás mellett, de nem a szélen", "6 ember sorban áll. A és B egymás mellett, de egyikük sem a sor szélén. Hány sorrend?", 144, arr(6, lambda t: adj(t, 0, 1) and t[0] > 1 and t[5] > 1), "Blokk, de a helye korlátozott.|A blokk a 2–3, 3–4, 4–5 helyen lehet: 3.|3 · 2 · 4!", "3 · 2 · 24 = <b>144</b>.", "A 5 blokkhelyet mind elfogadni (240).", "", {240: "A szélső blokkhelyek nem jók."}),
 (3, "Két pár", "6 ember (köztük A, B, C, D) sorban áll: A és B egymás mellett, és C és D is egymás mellett. Hány sorrend?", 96, arr(6, lambda t: adj(t, 0, 1) and adj(t, 2, 3)), "Két blokk.|4 „elem”: 4!|· 2 · 2", "4! · 2 · 2 = <b>96</b>.", "", "", {24: "Mindkét blokkban két sorrend van."}),
 (3, "Legalább egyik pár", "6 ember közül A és B egymás mellett VAGY C és D egymás mellett (vagy mindkettő). Hány sorrend?", 384, arr(6, lambda t: adj(t, 0, 1) or adj(t, 2, 3)), "Szita!|Egy-egy pár: 240.|Mindkettő: 96.", "240 + 240 − 96 = <b>384</b>.", "A közös rész levonásának elhagyása.", "", {480: "A mindkét feltételt teljesítőket kétszer számoltad."}),
 (3, "Jegyösszeg", "Hány háromjegyű szám jegyeinek szorzata páros?", 775, n3(lambda v: eval("*".join(str(v))) % 2 == 0), "A tagadás: a szorzat páratlan.|Ez akkor van, ha minden jegy páratlan: 5³.|900 − 125", "900 − 125 = <b>775</b>.", "A „páros jegy” eseteinek közvetlen összeszámlálása.", "", {125: "Ez a páratlan szorzatúak száma."}),
 (3, "Semleges csapat", "4 matekos, 5 fizikus és 3 biológus közül 3 fős csapatot választunk úgy, hogy legalább két különböző szakos legyen benne. Hány csapat?", 205, C(12, 3) - C(4, 3) - C(5, 3) - C(3, 3), "Rossz: mind egyforma szakos.|„4 alatt a 3”, „5 alatt a 3”, „3 alatt a 3”|220 − 4 − 10 − 1", "220 − 15 = <b>205</b>.", "Az egyforma szakos csapatok közül valamelyik kihagyása.", "", {}),
 (3, "Betűk rések között", "A MAMMA szó betűiből (M, M, M, A, A) hány olyan „szó” rakható, amelyben a két A nincs egymás mellett?", 6, cnt(words("MAMMA"), lambda w: "AA" not in w), "Először a három M.|A 3 M 4 rést ad.|A két A két különböző résbe: „4 alatt a 2”.", binom(4, 2) + " = <b>6</b>.", "Sorrendes résválasztás (12): a két A egyforma.", "Összes 10, egymás mellett 4: 6.", {12: "A két A egyforma, a rések sorrendje nem számít."}),
]

Q = [
 (0, "Melyik modell: 5 emberből elnök és titkár?", ["5²", "5 · 4", "„5 alatt a 2”", "2⁵"], 1, ["Egy ember nem lehet mindkettő.", "Sorrend számít, ismétlés nincs.", "A két tisztség különbözik.", "Ez részhalmazok száma."]),
 (0, "Melyik modell: 5 emberből 2 takarító?", ["5 · 4", "„5 alatt a 2”", "5!", "5²"], 1, ["Itt nincs szerepkülönbség.", "Igen.", "Ez sorba rendezés.", "Nincs ismétlés."]),
 (1, "Mi a „legalább egy fiú” tagadása?", ["Egy fiú sincs.", "Legfeljebb egy fiú van.", "Minden tag fiú.", "Pontosan egy fiú."], 0, ["Igen.", "Ez egy fiút is megenged.", "Ez nem tagadás.", "Ez nem tagadás."]),
 (1, "Hány 3 dobásos érmesorozatban van legalább egy írás?", None, 7, "8 − 1."),
 (2, "20 fős csoport: 12 sakkozik, 10 kártyázik, 4 mindkettő. Egyik sem: ?", None, 2, "20 − (12 + 10 − 4)."),
 (2, "1–30: hány osztható 3-mal vagy 5-tel?", None, 14, "10 + 6 − 2."),
 (3, "Az 0, 1, 2, 3 jegyekből különböző jegyű háromjegyű páros számok száma?", None, 10, "0 végű 6, 2 végű 4."),
 (3, "Mikor kell esetekre bontani?", ["Ha a lehetőségek száma egy korábbi döntéstől függ.", "Ha a sorrend nem számít.", "Ha a számok nagyok.", "Sosem, ha van képlet."], 0, ["Igen.", "Attól még lehet egyetlen képlet.", "A méret nem számít.", "A képlet nem mindig alkalmazható."]),
 (2, "Két halmaz egyesítése: |A|=8, |B|=5, |A∩B|=3. |A∪B| = ?", None, 10, "8 + 5 − 3."),
 (0, "Hány 2 jegyű kód van az 1, 2, 3 jegyekből ismétléssel?", None, 9, "3²."),
 (1, "Hány olyan kétkockás dobás van, ahol nem egyforma a két szám?", None, 30, "36 − 6."),
 (3, "5 ember sorban, A és B nem szomszédos. Hány sorrend?", None, 72, "120 − 48."),
]

B = [
 ("Tagadás", "Hány kétkockás dobásban van legalább egy 1-es?", ["Összes: 36.", "Rossz eset: mindkettő 1-es, 1 darab.", "36 − 1 = 35."], 1, "A „legalább egy” tagadása: egyik sem 1-es.", "36 − 25 = 11."),
 ("Szita", "Egy 25 fős csoportban 15 angolos, 12 németes, mindenki tanul valamit. Hányan tanulnak mindkettőt?", ["15 + 12 = 27.", "A csoport 25 fős.", "Tehát mindkettőt 27 + 25 = 52-en tanulják."], 2, "A többlet a kétszer számoltak száma: kivonni kell.", "27 − 25 = 2."),
 ("Modell", "10 diákból 3 könyvjutalmat osztunk (egyforma könyvek, egy diák max. egyet).", ["Az első könyvet 10, a másodikat 9, a harmadikat 8 diák kaphatja.", "A könyvek egyformák, de ez nem változtat.", "Tehát 720 lehetőség."], 1, "Egyforma díjaknál a sorrend nem számít: osztani kell 3!-sal.", "120."),
 ("Esetek", "Hány háromjegyű 5-tel osztható szám van különböző jegyekkel?", ["Az utolsó jegy 0 vagy 5: 2 lehetőség.", "Az első jegy 8-féle (nem 0, nem az utolsó), a középső 8-féle.", "2 · 8 · 8 = 128."], 1, "Ha az utolsó jegy 0, az első 9-féle lehet. Esetszétválasztás kell.", "72 + 64 = 136."),
 ("Átfedő esetek", "3 lány, 3 fiú: 2 fős pár legalább egy lánnyal.", ["1. eset: az első tag lány: 3 · 5.", "Ez minden „legalább egy lány” párt tartalmaz.", "Tehát 15 pár."], 2, "A lány–lány párokat kétszer számoltuk (mindkét lány lehet „első”).", "15 − 3 = 12."),
 ("Ragasztás", "4 ember, A és B NEM egymás mellett.", ["Ragasztom A-t és B-t: 3! · 2 = 12.", "Ez a jó sorrendek száma.", "Tehát 12 ilyen sorrend."], 1, "A ragasztással a ROSSZ eseteket számoltuk meg.", "24 − 12 = 12. (Itt véletlenül egyezik a két szám, de a gondolat hibás: 5 embernél 48 helyett 72 a jó.)"),
]

SK = ["Modellválasztás", "Komplementer", "Szita", "Esetek"]
CH = [
 lib.chapter("terkep", "Döntési térkép", "Melyik modellt válaszd?", "Három kérdés, amely a legtöbb feladatnál megmutatja az utat.", c1),
 lib.chapter("valaszto", "Modellválasztó", "Modellválasztó edzés", "Kilenc helyzet. Itt nem számolunk, csak felismerünk.", c2),
 lib.chapter("komplementer", "Komplementer", "Komplementer: a rossz eseteket számold", "Amikor a kerülőút a rövidebb.", c3),
 lib.chapter("szita", "Szita", "Szita: átfedő halmazok", "Aki kétszer van megszámolva, azt egyszer le kell vonni.", c4),
 lib.chapter("esetek", "Esetek", "Esetszétválasztás", "Bontsd kisebb, biztosan kezelhető darabokra.", c5),
] + lib.std_chapters("m6", E, B, P, Q, SK, ["terkep", "komplementer", "szita", "esetek"])

MOD = dict(key="m6", num=6, title="Stratégiák", short="Stratégiák",
           tagline="Melyik módszert, mikor? Döntési térkép, komplementer, szita, esetek.",
           card="Modellválasztás, komplementer, szitaformula, esetszétválasztás.", chapters=CH, js=JS)
