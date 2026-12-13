# -*- coding: utf-8 -*-
"""5. modul: számolóműhely – algebra faktoriálisokkal és binomiális együtthatókkal."""
from itertools import permutations, combinations
import lib
from lib import C, F, V, cnt, only, ask, choose, reveal, note, adv, card, ex, slots, frac, binom, table

def sol(f, lo=1, hi=200):
    return only(n for n in range(lo, hi) if f(n))

X = '<span class="cancel">%s</span>'
c1 = ("<p>A vizsgán a képlet csak a kezdet: utána számolni kell. Aki jól egyszerűsít, az gyorsabb és kevesebbet téved.</p>"
      + card("Egyszerűsítő gép", '<div class="row"><label for="m5n">n =</label><input type="range" id="m5n" min="4" max="12" value="8"><output id="m5no" class="timer">8</output></div><div class="row"><label for="m5k">k =</label><input type="range" id="m5k" min="1" max="6" value="3"><output id="m5ko" class="timer">3</output></div><p class="eq" id="m5a"></p><div class="row"><button type="button" class="btn primary" id="m5st">Következő lépés</button></div><div id="m5steps"></div>', "Lépésről lépésre")
      + note("Három aranyszabály", "1. Írd ki a <b>nagyobb</b> faktoriálist a kisebbig: 8! = 8 · 7 · 6 · 5!. 2. Összeget, különbséget <b>nem</b> lehet tagonként egyszerűsíteni: előbb emelj ki! 3. Faktoriálist „a jelen belül” sosem osztunk: 6!/3! ≠ 2!.")
      + reveal("Kiemelés: (n + 1)! − n!", [
          "A két tag közös tényezője az n!, mert (n + 1)! = (n + 1) · n!.",
          "Kiemelve: (n + 1)! − n! = n! · (n + 1 − 1).",
          "Tehát (n + 1)! − n! = <b>n · n!</b>.",
          "Ellenőrzés n = 4-re: 120 − 24 = 96 = 4 · 24. ✓"])
      + ask("Mennyi (10! − 9!) / 9!?", 9, "9! · (10 − 1) / 9! = 9.")
      + ask("Mennyi (7! + 6!) / 6!?", 8, "6! · (7 + 1) / 6! = 8.")
      )

c2 = ("<p>A zsebszámológépen a legtöbb kombinatorikai szám egyetlen művelet. A billentyűk helye típusonként eltér; a sok iskolában használt Casio gépeken így találod őket:</p>"
      + table(["Művelet", "Jelölés a gépen", "Casio billentyűk", "Példa"], [
          ["faktoriális", "x!", "SHIFT, majd x⁻¹", "5 x! = 120"],
          ["kiválasztás sorrend nélkül", "nCr", "SHIFT, majd ÷", "10 C 3 = 120"],
          ["kiválasztás sorrenddel", "nPr", "SHIFT, majd ×", "10 P 3 = 720"],
          ["hatvány", "x^y vagy xʸ", "xʸ gomb", "2 ^ 10 = 1024"]])
      + note("Figyelj", "A gép csak számol, a <b>modellt</b> te választod. A megoldásban írd le a gondolatmenetet is (pl. „10 alatt a 3”), ne csak a végeredményt.", "warm")
      + note("Nagy számok", "A 20! a kijelzőn így jelenhet meg: 2,432902008 × 10¹⁸. Ez normálalak: a tizedesvesszőt 18 hellyel jobbra kell vinni.", "lav")
      + ask("Számológéppel: „30 alatt a 4” = ?", 27405, "30 nCr 4 = 27 405.")
      + ask("Számológéppel: 12! = ?", 479001600, "12! = 479 001 600.")
      + choose("Melyik kifejezés adja meg, hányféleképpen ülhet le 4 ember 9 egymás melletti székre?", [
          ("9 nCr 4", False, "Így csak a 4 foglalt széket választanád ki; az is számít, ki hova ül."),
          ("9 nPr 4", True, "9 · 8 · 7 · 6 = 3024."),
          ("4 ^ 9", False, "Egy ember nem ülhet egyszerre több széken."),
          ("9 x!", False, "Ez 9 ember 9 székre ültetése.")])
      )

c3 = ("<p>Visszafelé kérdezünk: ismert az eredmény, keressük n-et. Az egyenlet mindig legfeljebb <b>másodfokú</b> lesz, ha jól egyszerűsítesz.</p>"
      + reveal("Oldjuk meg: n! / (n − 2)! = 72", [
          "<b>Alaphalmaz:</b> a faktoriális miatt n természetes szám és n ≥ 2.",
          "<b>Egyszerűsítés:</b> n! / (n − 2)! = n · (n − 1).",
          "<b>Egyenlet:</b> n(n − 1) = 72, azaz n² − n − 72 = 0.",
          "<b>Megoldóképlet:</b> n = (1 ± √289) / 2, tehát n = 9 vagy n = −8.",
          "<b>Az alaphalmaz szűr:</b> csak n = 9 felel meg. Ellenőrzés: 9 · 8 = 72. ✓"])
      + reveal("Oldjuk meg: „n alatt a 2” = 45", [
          "Alaphalmaz: n ≥ 2 egész.",
          binom("n", 2) + " = n(n − 1) / 2.",
          "n(n − 1) / 2 = 45, azaz n² − n − 90 = 0.",
          "n = 10 vagy n = −9; a megoldás <b>n = 10</b>."])
      + note("Gyors ellenőrzés", "n(n − 1) két <b>szomszédos</b> egész szorzata: 72 = 9 · 8. Fejben is megtalálhatod, de a vizsgán írd le az egyenletet és az alaphalmazt!")
      )

c4 = ("<p>Végtelen sok feladat, véletlen számokkal. Annyit gyakorolsz, amennyit akarsz; a sorozat hossza megmutatja, mennyire vagy biztos a dolgodban.</p>"
      + card("Edzőterem", '<div class="row" id="m5t"></div><p class="eq" id="m5q">Válassz feladattípust!</p><form class="row" id="m5f" autocomplete="off"><input type="text" id="m5in" inputmode="numeric" placeholder="válasz" aria-label="Válasz"><button class="btn primary">Ellenőrzés</button><button type="button" class="btn warm" id="m5new">Új feladat</button><button type="button" class="btn" id="m5show">Megoldás</button></form><p class="msg" id="m5m" aria-live="polite"></p><div class="note" id="m5so" hidden></div><div class="kv"><div><small>Sorozatban helyes</small><b id="m5s">0</b></div><div><small>Összesen helyes</small><b id="m5c">0</b></div></div>', "Gyakorlógép")
      )

JS = r"""
const {$,$$,el,msg,fmt,parse}=K;
const fact=n=>{let r=1;for(let i=2;i<=n;i++)r*=i;return r};
const C=(n,k)=>Math.round(fact(n)/(fact(k)*fact(n-k)));
const binom=(n,k)=>'<span class="binom"><i><span>'+n+'</span><span>'+k+'</span></i></span>';
const frac=(a,b)=>'<span class="frac"><span>'+a+'</span><span>'+b+'</span></span>';
let step=0;
function canc(){
  const n=+$('m5n').value,kk=$('m5k');kk.max=Math.min(6,n-1);const k=Math.min(+kk.value,n-1);$('m5no').textContent=n;$('m5ko').textContent=k;step=0;
  $('m5a').innerHTML=binom(n,k)+' = '+frac(n+'!',k+'! · '+(n-k)+'!');$('m5steps').innerHTML='';$('m5st').textContent='Következő lépés';
}
$('m5st').onclick=()=>{
  const n=+$('m5n').value,k=Math.min(+$('m5k').value,n-1),top=Array.from({length:k},(_,i)=>n-i),bot=Array.from({length:k},(_,i)=>k-i);
  const s=['Írjuk ki a számlálót a nagyobbik nevezőbeli faktoriálisig: '+frac(top.join(' · ')+' · '+(n-k)+'!',k+'! · '+(n-k)+'!'),
    'Az '+(n-k)+'! kiesik: '+frac(top.join(' · ')+' · <span class="cancel">'+(n-k)+'!</span>',k+'! · <span class="cancel">'+(n-k)+'!</span>')+' = '+frac(top.join(' · '),bot.join(' · ')),
    'Számoljunk: '+frac(fmt(top.reduce((a,b)=>a*b,1)),fmt(fact(k)))+' = <b>'+C(n,k)+'</b>'];
  if(step>=s.length){canc();return}
  $('m5steps').appendChild(el('p',{class:'eq'},s[step]));step++;
  if(step===s.length)$('m5st').textContent='Elölről';
};
$('m5n').addEventListener('input',canc);$('m5k').addEventListener('input',canc);canc();
/* edzőterem */
const R=(a,b)=>a+Math.floor(Math.random()*(b-a+1));
const quad=(b,c,x,y)=>'n² '+(b<0?'− ':'+ ')+(Math.abs(b)===1?'':Math.abs(b))+'n − '+c+' = 0 → n = '+x+' vagy n = '+y+'; az alaphalmazban <b>n = '+x+'</b>.';
const GEN={
 'Faktoriális-hányados':()=>{const n=R(5,30),d=R(2,3);let v=1;for(let i=0;i<d;i++)v*=n-i;return{q:frac(n+'!',(n-d)+'!'),a:v,s:'A közös rész kiesik: '+Array.from({length:d},(_,i)=>n-i).join(' · ')+' = '+fmt(v)}},
 'Binomiális érték':()=>{const n=R(5,15),k=R(2,3);return{q:binom(n,k),a:C(n,k),s:frac(Array.from({length:k},(_,i)=>n-i).join(' · '),fact(k))+' = '+C(n,k)}},
 'Egyenlet: n! / (n − 2)!':()=>{const n=R(3,25),m=n*(n-1);return{q:frac('n!','(n − 2)!')+' = '+m+', n = ?',a:n,s:'n(n − 1) = '+m+' → '+quad(-1,m,n,1-n)}},
 'Egyenlet: (n + 1)! / (n − 1)!':()=>{const n=R(2,24),m=n*(n+1);return{q:frac('(n + 1)!','(n − 1)!')+' = '+m+', n = ?',a:n,s:'(n + 1) · n = '+m+' → '+quad(1,m,n,-1-n)}},
 'Egyenlet: n alatt a 2':()=>{const n=R(4,30),m=n*(n-1)/2;return{q:binom('n',2)+' = '+m+', n = ?',a:n,s:'n(n − 1) / 2 = '+m+' → '+quad(-1,2*m,n,1-n)}},
 'Egyenlet: átlók':()=>{const n=R(5,25),m=n*(n-3)/2;return{q:'Egy sokszögnek '+m+' átlója van. Hány oldalú?',a:n,s:'n(n − 3) / 2 = '+m+' → '+quad(-3,2*m,n,3-n)}},
 'Vegyesen':()=>{const k=Object.keys(GEN).filter(x=>x!=='Vegyesen');return GEN[k[R(0,k.length-1)]]()}
};
let cur=null,type=null,streak=0,total=0,done=false;
function next(){cur=GEN[type]();done=false;$('m5q').innerHTML=cur.q;$('m5in').value='';msg($('m5m'),'');$('m5so').hidden=true}
Object.keys(GEN).forEach(k=>{const b=el('button',{type:'button',class:'btn','aria-pressed':'false'},k);$('m5t').appendChild(b);b.onclick=()=>{type=k;$$('#m5t button').forEach(x=>x.setAttribute('aria-pressed',x===b));next()}});
$('m5new').onclick=()=>{if(!type){$('m5t').lastElementChild.click();return}next()};
$('m5f').onsubmit=e=>{e.preventDefault();if(!cur){msg($('m5m'),'Előbb válassz feladattípust!','bad');return}const v=parse($('m5in').value);if(v===null){msg($('m5m'),'Írj be egy egész számot!','bad');return}
  if(v===cur.a){if(!done){streak++;total++;done=true}msg($('m5m'),'✓ Helyes! Kérj új feladatot.','good')}else{streak=0;msg($('m5m'),'Nem jó. Próbáld újra, vagy nézd meg a megoldást.','bad')}$('m5s').textContent=streak;$('m5c').textContent=total};
$('m5show').onclick=()=>{if(!cur)return;done=true;streak=0;$('m5s').textContent=0;$('m5so').hidden=false;$('m5so').innerHTML='<p>'+cur.s+'</p>'};
"""

E = [
 ex("Törtek egyszerűsítése", "faktoriális", "Számítsd ki számológép nélkül: 12! / (10! · 2!).",
    ["Írjuk ki a 12!-t a 10!-ig: 12 · 11 · 10!.", "A 10! kiesik, a 2! = 2."], frac("12 · 11", "2") + " = 66", "A 12!/10! = 1,2! gondolat: a faktoriálist nem lehet jelen belül osztani."),
 ex("Egyenlet binomiális együtthatóval", "másodfokú", "Oldd meg: " + binom("n", "n − 2") + " = 36.",
    ["Alaphalmaz: n ≥ 2 egész.", "Szimmetria: " + binom("n", "n − 2") + " = " + binom("n", 2) + ".", "n(n − 1) / 2 = 36 → n² − n − 72 = 0.", "n = 9 vagy n = −8."], "n = 9", "A szimmetriát nem használva a (n − 2)! és 2! szerepét összekeverni."),
 ex("Paraméteres egyszerűsítés", "kiemelés", "Melyik n-re igaz: (n! + (n + 1)!) / n! = 12?",
    ["(n + 1)! = (n + 1) · n!.", "A számláló: n! · (1 + n + 1) = n! · (n + 2).", "Egyszerűsítés után n + 2 = 12."], "n = 10", "Tagonkénti „egyszerűsítés”: az n! csak az egész összegből emelhető ki."),
 ex("Alaphalmaz-játék", "megoldások száma", "Az A = {1; 2; …; 20} halmaz hány n elemére teljesül: " + binom("n", 2) + " &lt; 50?",
    ["n = 1-re a kifejezés értéke 0 (nem lehet 2-t választani).", "n(n − 1) / 2 &lt; 50 ⇔ n(n − 1) &lt; 100.", "10 · 9 = 90 még jó, 11 · 10 = 110 már nem."], "n = 1, …, 10: 10 darab", "Az n = 1 kihagyása: a 0 is kisebb 50-nél."),
 ex("Átlók visszafelé", "geometria + algebra", "Egy konvex sokszögnek kétszer annyi átlója van, mint ahány oldala. Hány oldalú?",
    ["Átlók: n(n − 3) / 2, oldalak: n.", "n(n − 3) / 2 = 2n.", "n² − 7n = 0 → n = 0 vagy n = 7."], "n = 7 (hétszög)", "n-nel elosztani anélkül, hogy megjegyeznénk: n ≠ 0, mert n ≥ 3."),
]
assert sol(lambda n: C(n, 2) == 36, 2) == 9 and cnt(range(1, 21), lambda n: C(n, 2) < 50) == 10 and sol(lambda n: n * (n - 3) / 2 == 2 * n, 3) == 7

D = lambda n: cnt(combinations(range(n), 2), lambda p: (p[1] - p[0]) % n not in (1, n - 1))
P = [
 (0, "Hányados", "Mennyi 8! / 6!?", 56, F(8) // F(6), "Írd ki 8!-t 6!-ig.|8 · 7 · 6!|A 6! kiesik.", "8 · 7 = <b>56</b>.", "A (8 − 6)! = 2 tévedés.", "", {2: "Faktoriálisok hányadosa nem a különbség faktoriálisa."}),
 (0, "Háromszoros", "Mennyi 5! / (3! · 2!)?", 10, F(5) // (F(3) * F(2)), "5! = 5 · 4 · 3!|A 3! kiesik.|20 / 2", "20 / 2 = <b>10</b>.", "", "Ez „5 alatt a 3”.", {}),
 (0, "Binomiális", "Mennyi „7 alatt a 3”?", 35, C(7, 3), "Három tényező felülről.|7 · 6 · 5|Osztás 6-tal.", "7 · 6 · 5 / 6 = <b>35</b>.", "", "", {210: "A 3!-sal még osztani kell."}),
 (0, "Majdnem mind", "Mennyi „100 alatt a 99”?", 100, C(100, 99), "Használd a szimmetriát!|„100 alatt a 99” = „100 alatt a ?”|100 − 99 = 1", binom(100, 99) + " = " + binom(100, 1) + " = <b>100</b>.", "", "", {9900: "Ez 100 · 99."}),
 (0, "Különbség", "Mennyi 6! − 5!?", 600, F(6) - F(5), "Emelj ki 5!-t.|5! · (6 − 1)|120 · 5", "5! · 5 = <b>600</b>.", "A (6 − 5)! = 1 hibás.", "720 − 120 = 600.", {1: "Faktoriálisok különbsége nem a különbség faktoriálisa."}),
 (0, "Négyzet", "Mennyi (3!)² + (2!)³?", 44, F(3) ** 2 + F(2) ** 3, "Előbb a faktoriálisok.|3! = 6, 2! = 2|36 + 8", "36 + 8 = <b>44</b>.", "", "", {}),
 (0, "Sorrenddel", "Mennyi 9! / 6!?", 504, F(9) // F(6), "9! = 9 · 8 · 7 · 6!|A 6! kiesik.|9 · 8 · 7", "9 · 8 · 7 = <b>504</b>.", "", "Ez 9 elemből 3 sorrenddel: 9 nPr 3.", {}),
 (0, "Összeg", "Mennyi „12 alatt a 2” + „12 alatt a 1”?", 78, C(12, 2) + C(12, 1), "Számold külön!|„12 alatt a 2” = 66|66 + 12", "66 + 12 = <b>78</b>.", "", "Pascal-szabály: ez „13 alatt a 2”.", {}),
 (1, "Gépbe!", "Mennyi „20 alatt a 3”?", 1140, C(20, 3), "20 · 19 · 18 a számláló.|Osztás 6-tal.|20 nCr 3", "20 · 19 · 18 / 6 = <b>1140</b>.", "", "", {6840: "Ez a sorrendes változat; 3!-sal osztani kell."}),
 (1, "Hatoslottó", "A hatoslottón 45 számból 6-ot húznak. Hányféle húzás lehet?", 8145060, C(45, 6), "A sorrend nem számít.|„45 alatt a 6”|45 nCr 6", binom(45, 6) + " = <b>8 145 060</b>.", "", "", {}),
 (1, "Száz", "Mennyi 100! / 98!?", 9900, F(100) // F(98), "Nem kell 100!-t kiszámolni.|100 · 99 · 98!|A 98! kiesik.", "100 · 99 = <b>9900</b>.", "", "", {2: "Nem a különbség faktoriálisa."}),
 (1, "Kiemelés", "Mennyi (11! + 10!) / 10!?", 12, (F(11) + F(10)) // F(10), "Emelj ki 10!-t a számlálóban.|10! · (11 + 1)|A 10! kiesik.", "10! · 12 / 10! = <b>12</b>.", "Csak az egyik tagot egyszerűsíteni.", "", {11: "Az összeg második tagja is megmarad: + 1."}),
 (1, "Pascal-szabály", "Mennyi „8 alatt a 3” + „8 alatt a 4”?", 126, C(8, 3) + C(8, 4), "Mindkettőt kiszámolhatod.|56 + 70|Vagy a Pascal-háromszög: „9 alatt a 4”.", "56 + 70 = <b>126</b> = " + binom(9, 4) + ".", "A felső számok összeadása (16 alatt a 7).", "", {}),
 (1, "Egész sor", "Mennyi „6 alatt a 0” + „6 alatt a 1” + … + „6 alatt a 6”?", 64, sum(C(6, k) for k in range(7)), "1, 6, 15, …|A Pascal-háromszög 6. sora.|Ez a részhalmazok száma.", "1+6+15+20+15+6+1 = <b>64</b> = 2⁶.", "A 0. tag kihagyása: 63.", "", {63: "„6 alatt a 0” = 1 is beletartozik."}),
 (1, "Arány", "Mennyivel egyenlő (9!/6!) / „9 alatt a 3”?", 6, (F(9) // F(6)) // C(9, 3), "Mit számol a két kifejezés?|Sorrenddel, illetve nélküle.|A hányados 3!.", "504 / 84 = <b>6</b> = 3!.", "", "Minden hármas 6 sorrendben szerepel.", {}),
 (1, "Végén a nullák", "Hány nullára végződik 10!?", 2, len(str(F(10))) - len(str(F(10)).rstrip("0")), "A nullák a 10 = 2 · 5 tényezőkből jönnek.|Hány 5-ös van 1 · 2 · … · 10-ben?|5 és 10.", "10! = 3 628 800: <b>2</b> nullára végződik.", "", "", {1: "A 10 és az 5 is ad egy-egy 5-ös tényezőt."}),
 (1, "Sorrenddel és anélkül", "Mennyivel nagyobb 10 nPr 3, mint 10 nCr 3?", 600, V(10, 3) - C(10, 3), "nPr: 10 · 9 · 8|nCr: ugyanez osztva 3!-sal.|720 − 120", "720 − 120 = <b>600</b>.", "A két gomb felcserélése.", "A különbség a sorrendes érték 5/6 része.", {6: "Ez a hányadosuk; a különbséget kérdezzük."}),
 (2, "Első egyenlet", "Oldd meg: n! / (n − 2)! = 90. n = ?", 10, sol(lambda n: n * (n - 1) == 90, 2), "Egyszerűsíts.|n(n − 1) = 90|n² − n − 90 = 0", "n = 10 vagy −9; <b>n = 10</b>.", "", "10 · 9 = 90.", {-9: "Az alaphalmaz: n ≥ 2."}),
 (2, "Kettő alatt", "Oldd meg: „n alatt a 2” = 120. n = ?", 16, sol(lambda n: C(n, 2) == 120, 2), "Írd fel törttel.|n(n − 1) = 240|n² − n − 240 = 0", "n = 16 vagy −15; <b>n = 16</b>.", "A 2 elhagyása.", "16 · 15 / 2 = 120.", {15: "15 · 14 / 2 = 105."}),
 (2, "Plusz-mínusz", "Oldd meg: (n + 1)! / (n − 1)! = 156. n = ?", 12, sol(lambda n: F(n + 1) // F(n - 1) == 156, 1, 40), "Mi marad?|(n + 1) · n = 156|n² + n − 156 = 0", "n = 12 vagy −13; <b>n = 12</b>.", "n(n − 1)-et írni.", "13 · 12 = 156.", {13: "A két tényező n + 1 = 13 és n = 12."}),
 (2, "Szimmetrikus", "Oldd meg: „n alatt a n − 2” = 66. n = ?", 12, sol(lambda n: C(n, n - 2) == 66, 2), "Szimmetria!|„n alatt a 2” = 66|n² − n − 132 = 0", "n = 12 vagy −11; <b>n = 12</b>.", "", "", {}),
 (2, "Egy és kettő", "Oldd meg: „n alatt a 1” + „n alatt a 2” = 36. n = ?", 8, sol(lambda n: C(n, 1) + C(n, 2) == 36, 2), "„n alatt a 1” = n|n + n(n − 1)/2 = 36|n² + n − 72 = 0", "n = 8 vagy −9; <b>n = 8</b>.", "", "Pascal: ez „n+1 alatt a 2” = 36.", {9: "Ez n + 1 értéke."}),
 (2, "Kettővel nagyobb", "Oldd meg: (n + 2)! / n! = 72. n = ?", 7, sol(lambda n: F(n + 2) // F(n) == 72, 0, 40), "(n + 2)! = (n + 2)(n + 1) n!|(n + 2)(n + 1) = 72|Két szomszédos egész: 9 · 8.", "(n + 2)(n + 1) = 72 → <b>n = 7</b>.", "", "", {9: "A 9 az n + 2."}),
 (2, "Sokszög", "Egy konvex sokszögnek 65 átlója van. Hány oldalú?", 13, sol(lambda n: D(n) == 65, 3, 40), "Átlók száma: n(n − 3) / 2.|n² − 3n − 130 = 0|A diszkrimináns 529.", "n = 13 vagy −10; <b>13 oldalú</b>.", "", "13 · 10 / 2 = 65.", {10: "A −10 negatív gyök ellentettje nem megoldás."}),
 (3, "Háromszorosa", "Oldd meg: „n alatt a 2” = 3n (n ≥ 2). n = ?", 7, sol(lambda n: C(n, 2) == 3 * n, 2), "Írd fel törttel.|n(n − 1) = 6n|n² − 7n = 0", "n(n − 7) = 0; az alaphalmazban <b>n = 7</b>.", "A n = 0 gyök elfogadása.", "21 = 3 · 7.", {0: "n ≥ 2."}),
 (3, "Egyenlet különbséggel", "Oldd meg: n! / (n − 2)! − „n alatt a 2” = 36. n = ?", 9, sol(lambda n: n * (n - 1) - C(n, 2) == 36, 2), "Mindkét tag n(n − 1)-gyel fejezhető ki.|x − x/2 = x/2|n(n − 1) = 72", "n(n − 1)/2 = 36 → <b>n = 9</b>.", "", "", {}),
 (3, "Dupla argumentum", "Oldd meg: „2n alatt a 2” − „n alatt a 2” = 22. n = ?", 4, sol(lambda n: C(2 * n, 2) - C(n, 2) == 22, 2), "„2n alatt a 2” = n(2n − 1)|n(2n − 1) − n(n − 1)/2 = 22|3n² − n − 44 = 0", "n = 4 vagy −11/3; <b>n = 4</b>.", "A 2n-t csak az egyik tényezőbe helyettesíteni.", "28 − 6 = 22.", {}),
 (3, "Kétszerese", "Oldd meg: (n + 1)! / (n − 1)! = 2 · n! / (n − 2)!. n = ?", 3, sol(lambda n: F(n + 1) // F(n - 1) == 2 * F(n) // F(n - 2), 2), "Mindkét oldalon egyszerűsíts.|(n + 1)n = 2n(n − 1)|n ≠ 0, osztható: n + 1 = 2n − 2.", "n + 1 = 2(n − 1) → <b>n = 3</b>.", "", "24/2 = 12 és 2 · 6 = 12.", {0: "Az alaphalmaz: n ≥ 2."}),
 (3, "Páratlan együtthatók", "A {2; 3; …; 15} halmaz hány n elemére páratlan „n alatt a 2”?", 7, cnt(range(2, 16), lambda n: C(n, 2) % 2 == 1), "Írd fel a sorozatot: 1, 3, 6, 10, …|A paritás 4-enként ismétlődik.|Páratlan: n = 2, 3, 6, 7, …", "n = 2, 3, 6, 7, 10, 11, 14, 15? Számold meg: a páratlan értékek 1, 3, 15, 21, 45, 55, 91, 105 – <b>8</b>.", "", "", {}),
 (3, "Összeg-egyenlet", "Melyik n-re igaz: „n alatt a 2” + „n + 1 alatt a 2” = 49?", 7, sol(lambda n: C(n, 2) + C(n + 1, 2) == 49, 2), "n(n − 1)/2 + (n + 1)n/2|Összevonva: n².|n² = 49", "A bal oldal n², tehát <b>n = 7</b>.", "A −7 elfogadása.", "21 + 28 = 49.", {-7: "n ≥ 2."}),
]
# a páratlan együtthatók feladat pontosítása (a megoldás szövege a számolással egyezzen)
_odd = [n for n in range(2, 16) if C(n, 2) % 2 == 1]
i = [p[1] for p in P].index("Páratlan együtthatók")
p = P[i]
P[i] = (p[0], p[1], p[2], len(_odd), len(_odd), p[5], "Páratlan értéket ad: n = %s. Ez <b>%d</b> szám." % (", ".join(map(str, _odd)), len(_odd)), "A 4-es periódus helyett minden második n-et venni.", "", {})

Q = [
 (0, "Mennyi 11! / 9!?", None, 110, "11 · 10 = 110."),
 (0, "(n + 1)! / n! = ?", ["n", "n + 1", "1", "(n + 1)!"], 1, ["Ez (n)!/(n−1)!.", "Igen.", "Nem egyforma a két faktoriális.", "A nevező kiesik a számlálóból."]),
 (0, "Mennyi (5! − 4!) / 4!?", None, 4, "4! · (5 − 1) / 4! = 4."),
 (1, "Mennyi „9 alatt a 7”?", None, 36, "„9 alatt a 2” = 36."),
 (1, "Melyik NEM egyenlő „6 alatt a 2”-vel?", ["15", "„6 alatt a 4”", "6! / (2! · 4!)", "6 · 5"], 3, ["Az 15.", "Szimmetria.", "Ez a definíció.", "Ez 30: még osztani kell 2-vel."]),
 (2, "n(n − 1) = 42. Mennyi n (n ≥ 2)?", None, 7, "7 · 6 = 42."),
 (2, "„n alatt a 2” = 28. n = ?", None, 8, "8 · 7 / 2 = 28."),
 (2, "Mi az alaphalmaz az n!/(n − 3)! kifejezésnél?", ["Minden valós szám", "n ≥ 3 egész", "n > 0 valós", "n ≥ 0 egész"], 1, ["A faktoriális egész számokra értelmezett.", "Igen: (n − 3)! is értelmes kell legyen.", "Csak egészekre.", "n = 2-re (−1)! nem értelmezett."]),
 (3, "Melyik billentyűvel számolod a 8 elemből 3 sorrend nélküli kiválasztását?", ["nPr", "nCr", "x!", "xʸ"], 1, ["Az a sorrendes.", "Igen.", "Ez csak faktoriális.", "Ez hatvány."]),
 (3, "Számold ki: „15 alatt a 5”.", None, 3003, "15 nCr 5 = 3003."),
]

B = [
 ("Faktoriális-hányados", "Számold ki: 6! / 3!.", ["6! / 3! = (6/3)!", "6 / 3 = 2", "Az eredmény 2! = 2."], 0, "A faktoriális jelet nem lehet „kiemelni” a törtből.", "6 · 5 · 4 = 120."),
 ("Összeg egyszerűsítése", "Egyszerűsítsd: (5! + 4!) / 4!.", ["A számlálóban és nevezőben is szerepel 4!.", "A 4!-okat kihúzom: (5! + 4!)/4! = 5!.", "Az eredmény 120."], 1, "Összegből csak kiemelés után lehet egyszerűsíteni.", "4!(5 + 1)/4! = 6."),
 ("Alaphalmaz", "Oldd meg: „n alatt a 2” = 21.", ["n(n − 1)/2 = 21", "n² − n − 42 = 0, n = 7 vagy n = −6.", "Tehát két megoldás van: 7 és −6."], 2, "A binomiális együtthatóban n természetes szám.", "Egy megoldás: n = 7."),
 ("Binomiális", "Mennyi „8 alatt a 2”?", ["8 alatt a 2 egy tört.", "8 / 2 = 4.", "Az eredmény 4."], 1, "Ez nem osztás: „8 alatt a 2” = 8 · 7 / 2.", "28."),
 ("Nulla faktoriális", "Mennyi 3! · 0!?", ["3! = 6", "0! = 0", "6 · 0 = 0"], 1, "Megállapodás szerint 0! = 1.", "6."),
 ("Egyenlet", "Oldd meg: (n+1)!/(n−1)! = 30.", ["(n + 1)!/(n − 1)! = (n + 1)(n − 1)", "n² − 1 = 30", "n = √31, nincs egész megoldás."], 0, "A megmaradó tényezők n + 1 és n: (n − 1)! fölött két tényező áll.", "n(n + 1) = 30 → n = 5."),
]

SK = ["Egyszerűsítés", "Binomiális érték", "Egyenlet", "Számológép"]
CH = [
 lib.chapter("egyszeru", "Egyszerűsítés", "Egyszerűsíteni tudni kell", "Faktoriálisos törtek: mit lehet kihúzni, és mit nem.", c1),
 lib.chapter("gep", "Számológép", "A számológép a szövetségesed", "n!, nCr, nPr – és amit a gép nem tud helyetted.", c2),
 lib.chapter("egyenlet", "Egyenletek", "Egyenletek faktoriálissal és binomiálissal", "Alaphalmaz, egyszerűsítés, másodfokú egyenlet, ellenőrzés.", c3),
 lib.chapter("edzo", "Edzőterem", "Edzőterem", "Korlátlan gyakorlás véletlen számokkal.", c4),
] + lib.std_chapters("m5", E, B, P, Q, SK, ["egyszeru", "egyszeru", "egyenlet", "gep"])

MOD = dict(key="m5", num=5, title="Számolóműhely", short="Számolóműhely",
           tagline="Faktoriális, binomiális együttható, egyenletek: itt az algebra a főszereplő.",
           card="Egyszerűsítés, számológép, egyenletek és korlátlan gyakorlógép.", chapters=CH, js=JS)
