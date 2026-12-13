# -*- coding: utf-8 -*-
"""7. modul: érettségi feladattípusok."""
from itertools import permutations, product, combinations
import lib
from lib import C, F, V, cnt, only, ask, choose, reveal, note, adv, card, ex, table, binom, frac

def paths(a, b, block=(), through=None):
    n = 0
    for up in combinations(range(a + b), b):
        x = y = 0; pts = [(0, 0)]
        for i in range(a + b):
            if i in up: y += 1
            else: x += 1
            pts.append((x, y))
        if any(p in pts for p in block): continue
        if through and through not in pts: continue
        n += 1
    return n

c1 = ("<p>Egy város utcái négyzetrácsot alkotnak. Csak <b>jobbra</b> (J) és <b>felfelé</b> (F) mehetsz. Hányféle legrövidebb út vezet a bal alsó sarokból a jobb felsőbe?</p>"
      + card("Útvonal-labor", '<div class="row"><label for="m7a">Jobbra:</label><input type="range" id="m7a" min="1" max="6" value="4"><output id="m7ao"></output></div><div class="row"><label for="m7b">Fel:</label><input type="range" id="m7b" min="1" max="5" value="3"><output id="m7bo"></output></div>'
             '<svg class="fig lattice" id="m7g" role="img" aria-label="Négyzetrács útvonalakkal"></svg><p class="eq" id="m7w"></p><div class="row"><button type="button" class="btn primary" id="m7j">Jobbra →</button><button type="button" class="btn primary" id="m7f">Fel ↑</button><button type="button" class="btn" id="m7r">Vissza a startra</button></div>'
             '<div class="row"><button type="button" class="btn warm" id="m7n" aria-pressed="false">Mutasd a számokat a rácspontokon</button></div><p class="msg" id="m7m" aria-live="polite"></p><p class="msg">Tipp: koppints egy rácspontra, és lezárod (útépítés). A számok újraszámolódnak.</p>', "Próbáld ki")
      + note("A lényeg", "Minden út egy <b>szó</b> J és F betűkből. Ha a J-k száma a, az F-eké b, akkor " + binom("a + b", "b") + " út van. Csak azt kell eldönteni, hányadik lépés legyen F.")
      + reveal("Miért jelennek meg a Pascal-háromszög számai?", [
          "Egy rácspontba vagy <b>balról</b>, vagy <b>alulról</b> érkezhetsz.",
          "Ezért az odavezető utak száma = a bal szomszéd száma + az alsó szomszéd száma.",
          "A szélső pontokba egyetlen út vezet: ott 1 áll.",
          "Ez pontosan a Pascal-háromszög szabálya. Tiltott pontnál egyszerűen <b>0</b>-t írunk."])
      + ask("5 lépés jobbra és 2 fel: hány legrövidebb út van?", paths(5, 2), "„7 alatt a 2” = 21.")
      )

c2 = ("<p>A színezési feladatoknál haladj sorban a tartományokon, és mindegyiknél számold meg, hány szín <b>jöhet még szóba</b>. A szabály: szomszédos (közös oldalú) tartományok különböző színűek.</p>"
      + card("Színező", '<div class="row" id="m7sb"></div><div class="row"><label for="m7k">Színek száma:</label><input type="range" id="m7k" min="2" max="5" value="3"><output id="m7ko"></output></div><svg class="fig" id="m7s" viewBox="0 0 300 180" style="width:300px" role="img" aria-label="Színezhető ábra"></svg><p class="msg" id="m7sm" aria-live="polite"></p><p class="eq" id="m7se"></p>', "Koppints a mezőkre")
      + note("Vigyázz a körbeérő ábrákkal!", "Ha az utolsó tartomány az <b>elsővel</b> is szomszédos, a sima szorzás nem elég: bontsd esetekre aszerint, hogy az 1. és a 3. mező azonos színű-e.", "warm")
      + reveal("Négy körcikk, három szín", [
          "1. cikk: 3 szín, 2. cikk: 2 szín.",
          "1. eset: a 3. cikk <b>ugyanolyan</b>, mint az 1. (1 lehetőség), ekkor a 4. cikk 2-féle: 3 · 2 · 1 · 2 = 12.",
          "2. eset: a 3. cikk <b>más</b> (1 lehetőség), ekkor a 4. cikk csak 1-féle: 3 · 2 · 1 · 1 = 6.",
          "Összesen 12 + 6 = <b>18</b>."])
      )

c3 = ("<p>Kézfogás, koccintás, mérkőzés, egyenes, szakasz: mind ugyanaz a gondolat – <b>párokat</b> számolunk. Az átló: olyan pár, amely nem oldal.</p>"
      + card("Pontok és szakaszok", '<div class="row"><label for="m7p">Pontok száma:</label><input type="range" id="m7p" min="3" max="10" value="6"><output id="m7po"></output></div><svg class="fig" id="m7c" viewBox="0 0 300 300" style="width:300px" role="img" aria-label="Sokszög oldalai és átlói"></svg><div class="kv"><div><small>Összes szakasz</small><b id="m7c1"></b></div><div><small>Oldal</small><b id="m7c2"></b></div><div><small>Átló</small><b id="m7c3"></b></div></div>', "Csúszka")
      + table(["Helyzet", "Képlet"], [
          ["mindenki mindenkivel egyszer", binom("n", 2) + " = n(n − 1)/2"],
          ["oda-vissza mérkőzés, képeslap", "n(n − 1)"],
          ["konvex sokszög átlói", "n(n − 3)/2"],
          ["háromszögek n pontból (nincs 3 egy egyenesen)", binom("n", 3)]])
      + note("Párosok nélkül", "Ha néhány pár nem fog kezet, az összesből vond le őket.", "lav")
      )

c4 = ("<p>Egyforma tárgyakat osztunk szét különböző gyerekek között. Kis számoknál a <b>rendszerezett felsorolás</b> biztos módszer.</p>"
      + card("Cukorosztó", '<div class="row"><label for="m7d">Egyforma cukorka:</label><input type="range" id="m7d" min="2" max="7" value="4"><output id="m7do"></output></div><div class="row"><label for="m7e">Gyerek:</label><input type="range" id="m7e" min="2" max="4" value="3"><output id="m7eo"></output></div><div class="row"><button type="button" class="btn" id="m7min" aria-pressed="false">Mindenki kapjon legalább egyet</button></div><p class="eq" id="m7dn"></p><div class="gridlist" id="m7dl"></div>', "Összes eset")
      + note("Olvasd a jeleket", "A függőleges vonal választja el a gyerekek adagját: ●●|●| azt jelenti, hogy az első 2, a második 1, a harmadik 0 cukorkát kap.")
      + adv("A „csillag–vonal” gondolat", "<p>n egyforma tárgy és k gyerek: n korongot és k − 1 elválasztót rakunk sorba, ezért a szétosztások száma " + binom("n + k − 1", "k − 1") + ". Ha mindenki kap legalább egyet: " + binom("n − 1", "k − 1") + ".</p>")
      )

c5 = ("<p>A középszintű vizsgán a kombinatorika gyakran a <b>valószínűséggel</b> együtt jön: p = kedvező esetek / összes eset. Mindkettőt ugyanazzal a modellel számold!</p>"
      + card("Urna-kísérlet", '<div class="row"><label for="m7u">Piros golyó:</label><input type="range" id="m7u" min="1" max="6" value="3"><output id="m7uo"></output></div><div class="row"><label for="m7v">Kék golyó:</label><input type="range" id="m7v" min="1" max="6" value="2"><output id="m7vo"></output></div><p class="eq" id="m7ue"></p><div class="row"><button type="button" class="btn primary" id="m7u1">Húzz 1 párt</button><button type="button" class="btn warm" id="m7u100">Húzz 500-at</button></div><p class="msg" id="m7um" aria-live="polite"></p><div class="kv"><div><small>Húzások</small><b id="m7ut">0</b></div><div><small>Azonos szín (mért)</small><b id="m7uf">–</b></div><div><small>Azonos szín (számolt)</small><b id="m7up">–</b></div></div>', "Szimuláció")
      + note("Ne keverd!", "Ha a számlálóban a sorrend nem számít (kombináció), a nevezőben se számítson. Az egyforma színű golyókat is tekintsd <b>megkülönböztethetőnek</b>: így lesz minden húzás egyformán valószínű.", "warm")
      + ask("3 piros és 2 kék golyóból kettőt húzunk. Az összes 10 húzásból hányban lesz a két szín különböző?", 6, "3 · 2 = 6, tehát p = 6/10 = 0,6.")
      )

JS = r"""
const {$,$$,el,msg,fmt}=K;
const fact=n=>{let r=1;for(let i=2;i<=n;i++)r*=i;return r};
const C=(n,k)=>k<0||k>n?0:Math.round(fact(n)/(fact(k)*fact(n-k)));
/* rácsutak */
let A=4,B=3,word='',show=false,blocked=new Set(),found=new Set();
function counts(){const d=[];for(let x=0;x<=A;x++){d[x]=[];for(let y=0;y<=B;y++){if(blocked.has(x+','+y))d[x][y]=0;else if(!x&&!y)d[x][y]=1;else d[x][y]=(x?d[x-1][y]:0)+(y?d[x][y-1]:0)}}return d}
const pos=()=>{let x=0,y=0;const p=[[0,0]];for(const c of word){c==='J'?x++:y++;p.push([x,y])}return p};
function lat(){
  const s=46,m=24,W=A*s+2*m,H=B*s+2*m,X=x=>m+x*s,Y=y=>H-m-y*s,d=counts(),P=pos();let h='';
  for(let x=0;x<=A;x++)h+='<path d="M'+X(x)+' '+Y(0)+'V'+Y(B)+'" stroke="#c6d3c1" stroke-width="2"/>';
  for(let y=0;y<=B;y++)h+='<path d="M'+X(0)+' '+Y(y)+'H'+X(A)+'" stroke="#c6d3c1" stroke-width="2"/>';
  if(word)h+='<path d="M'+P.map(p=>X(p[0])+' '+Y(p[1])).join(' L')+'" fill="none" stroke="#d98a52" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>';
  for(let x=0;x<=A;x++)for(let y=0;y<=B;y++){
    const bl=blocked.has(x+','+y),end=(x===0&&y===0)||(x===A&&y===B);
    h+='<g data-p="'+x+','+y+'" style="cursor:pointer"><circle cx="'+X(x)+'" cy="'+Y(y)+'" r="21" fill="transparent"/>';
    if(bl)h+='<path d="M'+(X(x)-9)+' '+(Y(y)-9)+'l18 18m0 -18l-18 18" stroke="#b4442f" stroke-width="4"/>';
    else if(show)h+='<circle cx="'+X(x)+'" cy="'+Y(y)+'" r="13" fill="'+(end?'#245844':'#fffef9')+'" stroke="#245844" stroke-width="1.5"/><text x="'+X(x)+'" y="'+(Y(y)+4.5)+'" text-anchor="middle" font-size="12.5" font-weight="700" fill="'+(end?'#fff':'#203b34')+'">'+d[x][y]+'</text>';
    else h+='<circle cx="'+X(x)+'" cy="'+Y(y)+'" r="'+(end?8:5)+'" fill="'+(end?'#245844':'#86a28f')+'"/>';
    h+='</g>';
  }
  const g=$('m7g');g.setAttribute('viewBox','0 0 '+W+' '+H);g.style.width=W+'px';g.innerHTML=h;
  $('m7w').textContent=word?word.split('').join(' '):'Start: bal alsó sarok';
  msg($('m7m'),(blocked.size?'Lezárásokkal: ':'Összesen ')+fmt(d[A][B])+' legrövidebb út. Eddig bejárt: '+found.size+'.');
}
function step(c){
  const x=word.split('J').length-1,y=word.length-x;
  if(word.length===A+B)word='';
  else{const nx=c==='J'?x+1:x,ny=c==='F'?y+1:y;if(nx>A||ny>B||blocked.has(nx+','+ny)){msg($('m7m'),'Arra nem mehetsz.','bad');return}}
  word+=c;lat();
  if(word.length===A+B){const isNew=!found.has(word);found.add(word);lat();msg($('m7m'),(isNew?'Új út! ':'Ezt már bejártad. ')+'Eddig bejárt: '+found.size+' a(z) '+counts()[A][B]+' útból.',isNew?'good':'')}
}
function reset(){A=+$('m7a').value;B=+$('m7b').value;$('m7ao').textContent=A;$('m7bo').textContent=B;word='';blocked=new Set();found=new Set();lat()}
$('m7a').addEventListener('input',reset);$('m7b').addEventListener('input',reset);
$('m7j').onclick=()=>step('J');$('m7f').onclick=()=>step('F');$('m7r').onclick=()=>{word='';lat()};
$('m7n').onclick=()=>{show=!show;$('m7n').setAttribute('aria-pressed',show);lat()};
$('m7g').addEventListener('click',e=>{const g=e.target.closest('[data-p]');if(!g)return;const p=g.dataset.p;if(p==='0,0'||p===A+','+B)return;blocked.has(p)?blocked.delete(p):blocked.add(p);word='';found=new Set();lat()});
reset();
/* színező */
const COL=['#e8896a','#6fae91','#e3c04f','#7d9fd1','#a98cc9'],NAME=['piros','zöld','sárga','kék','lila'];
const SH=[
 {n:'4 sáv',r:[0,1,2,3].map(i=>'M'+(20+i*65)+' 30h65v120h-65z'),c:[[0,1],[1,2],[2,3]],t:[0,1,2,3].map(i=>[52+i*65,95])},
 {n:'4 cikk',r:['M150 90V10A80 80 0 0 1 230 90z','M150 90H230A80 80 0 0 1 150 170z','M150 90V170A80 80 0 0 1 70 90z','M150 90H70A80 80 0 0 1 150 10z'],c:[[0,1],[1,2],[2,3],[3,0]],t:[[182,62],[182,126],[118,126],[118,62]]},
 {n:'térkép',r:['M20 20h130v70H20z','M150 20h130v70H150z','M20 90h80v70H20z','M100 90h100v70H100z','M200 90h80v70h-80z'],c:[[0,1],[0,2],[0,3],[1,3],[1,4],[2,3],[3,4]],t:[[85,60],[215,60],[60,130],[150,130],[240,130]]}];
let sh=0,col=[];
function total(k){const n=SH[sh].r.length;let c=0;const a=[];(function go(i){if(i===n){c++;return}for(let v=0;v<k;v++){if(SH[sh].c.some(([p,q])=>Math.max(p,q)===i&&a[Math.min(p,q)]===v))continue;a[i]=v;go(i+1)}})(0);return c}
function paint(){
  const k=+$('m7k').value,S=SH[sh];$('m7ko').textContent=k;col=col.map(v=>v<k?v:-1);
  $('m7s').innerHTML=S.r.map((d,i)=>'<g data-i="'+i+'" style="cursor:pointer"><path d="'+d+'" fill="'+(col[i]<0?'#fffef9':COL[col[i]])+'" stroke="#203b34" stroke-width="2"/><text x="'+S.t[i][0]+'" y="'+S.t[i][1]+'" text-anchor="middle" font-size="14" font-weight="700" fill="#203b34">'+(col[i]<0?i+1:NAME[col[i]])+'</text></g>').join('');
  const bad=S.c.filter(([p,q])=>col[p]>=0&&col[p]===col[q]);
  if(bad.length)msg($('m7sm'),'A(z) '+(bad[0][0]+1)+'. és '+(bad[0][1]+1)+'. mező szomszédos és egyforma színű.','bad');
  else if(col.every(v=>v>=0))msg($('m7sm'),'✓ Ez egy jó színezés.','good');
  else msg($('m7sm'),'Koppintásra váltakoznak a színek.');
  $('m7se').textContent='Jó színezések száma '+k+' színnel: '+total(k);
}
function shape(i){sh=i;col=SH[i].r.map(()=>-1);$$('#m7sb button').forEach((b,j)=>b.setAttribute('aria-pressed',j===i));paint()}
SH.forEach((s,i)=>{const b=el('button',{type:'button',class:'btn'},s.n);b.onclick=()=>shape(i);$('m7sb').appendChild(b)});
$('m7s').addEventListener('click',e=>{const g=e.target.closest('[data-i]');if(!g)return;const i=+g.dataset.i,k=+$('m7k').value;col[i]=col[i]+1>=k?-1:col[i]+1;paint()});
$('m7k').addEventListener('input',paint);shape(0);
/* szakaszok */
function seg(){const n=+$('m7p').value;$('m7po').textContent=n;const P=Array.from({length:n},(_,i)=>[150+125*Math.sin(2*Math.PI*i/n),150-125*Math.cos(2*Math.PI*i/n)]);let h='';
  for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){const side=j-i===1||j-i===n-1;h+='<path d="M'+P[i].join(' ')+'L'+P[j].join(' ')+'" stroke="'+(side?'#245844':'#d98a52')+'" stroke-width="'+(side?4:1.6)+'"/>'}
  P.forEach(p=>h+='<circle cx="'+p[0]+'" cy="'+p[1]+'" r="8" fill="#fffef9" stroke="#245844" stroke-width="3"/>');
  $('m7c').innerHTML=h;$('m7c1').textContent=C(n,2);$('m7c2').textContent=n;$('m7c3').textContent=C(n,2)-n}
$('m7p').addEventListener('input',seg);seg();
/* cukorosztó */
let min=false;
function dist(){const n=+$('m7d').value,k=+$('m7e').value,out=[];$('m7do').textContent=n;$('m7eo').textContent=k;
  (function go(a,left){if(a.length===k-1){if(!min||left>0)out.push([...a,left]);return}for(let v=left;v>=(min?1:0);v--)go([...a,v],left-v)})([],n);
  $('m7dn').textContent=out.length+' szétosztás';$('m7dl').innerHTML=out.map(a=>'<span>'+a.map(v=>'●'.repeat(v)).join('<b>|</b>')+'</span>').join('')}
$('m7d').addEventListener('input',dist);$('m7e').addEventListener('input',dist);
$('m7min').onclick=()=>{min=!min;$('m7min').setAttribute('aria-pressed',min);dist()};dist();
/* urna */
let trials=0,same=0;
function urn(){const r=+$('m7u').value,b=+$('m7v').value;$('m7uo').textContent=r;$('m7vo').textContent=b;trials=same=0;
  const all=C(r+b,2),good=C(r,2)+C(b,2);$('m7ue').textContent='p(azonos) = '+good+' / '+all;$('m7up').textContent=(good/all).toFixed(3).replace('.',',');$('m7ut').textContent=0;$('m7uf').textContent='–';msg($('m7um'),'')}
function draw(){const r=+$('m7u').value,n=r+ +$('m7v').value,i=Math.floor(Math.random()*n);let j=Math.floor(Math.random()*(n-1));if(j>=i)j++;const a=i<r,c=j<r;trials++;if(a===c)same++;return [a,c]}
function showu(){$('m7ut').textContent=trials;$('m7uf').textContent=(same/trials).toFixed(3).replace('.',',')}
$('m7u1').onclick=()=>{const [a,b]=draw();showu();msg($('m7um'),'Húzás: '+(a?'piros':'kék')+' és '+(b?'piros':'kék')+(a===b?' – azonos szín.':' – különböző szín.'))};
$('m7u100').onclick=()=>{for(let i=0;i<500;i++)draw();showu();msg($('m7um'),'Minél többet húzol, a mért arány annál közelebb szokott kerülni a számolthoz.')};
$('m7u').addEventListener('input',urn);$('m7v').addEventListener('input',urn);urn();
"""

PATH_CH = [(0, 1), (1, 2), (2, 3)]
def colorings(n, edges, k):
    return cnt(product(range(k), repeat=n), lambda t: all(t[a] != t[b] for a, b in edges))
MAP = [(0, 1), (0, 2), (1, 2), (1, 3), (2, 3)]
CYC4 = [(0, 1), (1, 2), (2, 3), (3, 0)]
assert colorings(4, CYC4, 3) == 18

E = [
 ex("Rácsút pihenővel", "útvonalak", "Egy futár 4 sarkot megy keletre és 3-at északra, a legrövidebb úton. Útközben be kell ugrania a raktárba, amely a kiindulástól 2 sarokra keletre és 1-re északra van. Hány útvonalat választhat?",
    ["Start → raktár: J, J, F sorrendje: " + binom(3, 1) + " = 3.", "Raktár → cél: 2 J és 2 F: " + binom(4, 2) + " = 6.", "Egymás után mindkét szakaszt meg kell tenni: szorzás."], "3 · 6 = 18", "A két szakaszt összeadni (9)."),
 ex("Körmérkőzés visszafelé", "párok", "Egy bajnokságban mindenki mindenkivel egyszer játszott, összesen 66 mérkőzés volt. Hány versenyző indult?",
    ["n(n − 1)/2 = 66.", "n² − n − 132 = 0.", "n = 12 vagy n = −11."], "n = 12", "A 2-vel osztás elhagyása: n(n − 1) = 66-nak nincs egész megoldása."),
 ex("Térkép színezése", "színezés", "Négy ország közül A szomszédos B-vel és C-vel, B szomszédos C-vel és D-vel, C szomszédos D-vel. 4 színből hányféleképpen színezhető ki a térkép?",
    ["A: 4, B: 3, C: 2 (mindkettőtől különböző).", "D a B-től és C-től különbözik (ezek két különböző szín): 2.", "Egymás utáni döntések."], "4 · 3 · 2 · 2 = 48", "D-nek csak 1 színt adni – D az A-val nem szomszédos."),
 ex("Pénzváltás rendszerrel", "felsorolás", "Hányféleképpen fizethető ki 50 Ft 5, 10 és 20 forintosokkal (bármelyikből lehet 0 db is)?",
    ["Rendezd a 20-asok száma szerint: 0, 1, 2.", "0 db 20-as: 50 Ft 10-esekből és 5-ösökből: a 10-esek száma 0–5 → 6 mód.", "1 db: maradék 30 Ft → 4 mód. 2 db: maradék 10 Ft → 2 mód."], "6 + 4 + 2 = 12", "Rendszer nélkül próbálgatni: könnyű kihagyni vagy kétszer számolni."),
 ex("Kerek asztal", "körben", "5 barát ül le egy kerek asztal köré. Hány különböző ülésrend van, ha a körbeforgatással egymásba vihetők azonosak?",
    ["Sorban 5! = 120 ülésrend lenne.", "Egy körülést 5 forgatás ad, ezért 5-tel osztunk.", "Másképp: az egyik barátot rögzítjük, a többi 4!."], "120 / 5 = 24", "A tükrözést is azonosnak venni, pedig a feladat csak a forgatást engedte meg."),
 ex("Valószínűség kiválasztással", "urna", "Egy dobozban 6 jó és 2 hibás izzó van. Találomra kiveszünk 2-t. Mekkora a valószínűsége, hogy mindkettő jó?",
    ["Összes: " + binom(8, 2) + " = 28.", "Kedvező: " + binom(6, 2) + " = 15."], "p = 15 / 28 ≈ 0,536", "A 6/8 · 6/8 számítás: visszatevés nélkül a második húzásnál 5/7 az esély."),
]
assert cnt(product(range(11), range(6), range(3)), lambda t: 5 * t[0] + 10 * t[1] + 20 * t[2] == 50) == 12 and colorings(4, MAP, 4) == 48

pairs = lambda n: cnt(combinations(range(n), 2))
diag = lambda n: cnt(combinations(range(n), 2), lambda p: (p[1] - p[0]) % n not in (1, n - 1))
def comps(n, k, m=0):
    return cnt(product(range(m, n + 1), repeat=k), lambda t: sum(t) == n)

def stairs(n):
    return cnt((t for L in range(1, n + 1) for t in product((1, 2), repeat=L)), lambda t: sum(t) == n)

P = [
 (0, "Koccintás", "7 barát mindegyike mindegyikkel egyszer koccint. Hány koccanás hallható?", 21, pairs(7), "Két ember egy koccintás.|„7 alatt a 2”|7 · 6 / 2", "7 · 6 / 2 = <b>21</b>.", "42: minden koccintást kétszer számolni.", "6 + 5 + 4 + 3 + 2 + 1 = 21.", {42: "Egy koccintás két emberé: osztani kell 2-vel.", 49: "Saját magával senki sem koccint."}),
 (0, "Oda-vissza", "8 csapat oda-visszavágós bajnokságot játszik. Hány mérkőzés lesz?", 56, cnt(permutations(range(8), 2)), "Számít, ki a hazai.|8 · 7|Minden pár kétszer.", "8 · 7 = <b>56</b>.", "28: a visszavágók kimaradnak.", "", {28: "Ez csak az odavágók száma."}),
 (0, "Nyolcszög", "Hány átlója van egy konvex nyolcszögnek?", 20, diag(8), "Egy csúcsból 5 átló indul.|8 · 5 / 2|40 / 2", "8 · 5 / 2 = <b>20</b>.", "40: minden átlónak két vége van.", "„8 alatt a 2” − 8 = 28 − 8.", {28: "Az oldalak nem átlók.", 40: "Minden átlót kétszer számoltál."}),
 (0, "Rövid séta", "3 sarkot jobbra, 2-t felfelé: hány legrövidebb út van?", 10, paths(3, 2), "5 lépés.|Melyik 2 legyen „fel”?|„5 alatt a 2”", binom(5, 2) + " = <b>10</b>.", "3 · 2 = 6.", "", {6: "Nem a két irány lépésszámát kell szorozni."}),
 (0, "Trikolór", "3 vízszintes sávot 3 színnel festünk, mindhárom sáv más színű. Hány zászló lehet?", 6, cnt(permutations(range(3))), "Felülről lefelé.|3, majd 2, majd 1.|3!", "3! = <b>6</b>.", "27: a színek ismétlődnének.", "", {27: "Minden sáv más színű."}),
 (0, "Csíkos sál", "4 csíkot 3 színnel kötünk meg úgy, hogy a szomszédos csíkok különbözzenek. Hányféle sál lehet?", 24, colorings(4, PATH_CH, 3), "Balról jobbra.|Az első 3-féle.|Minden további 2-féle.", "3 · 2³ = <b>24</b>.", "81: a szomszédsági szabály nélkül.", "", {81: "A szomszédos csíkok nem lehetnek egyformák."}),
 (0, "Két testvér", "3 egyforma csokit osztunk szét 2 testvér között (valamelyik akár semmit se kaphat). Hányféleképpen?", 4, comps(3, 2), "Elég megmondani, az első hányat kap.|0, 1, …|0-tól 3-ig.", "Az első 0, 1, 2 vagy 3 csokit kap: <b>4</b>.", "A 0 kihagyása (2).", "", {3: "A 0 is lehetőség.", 8: "Az egyforma csokik nem különböztethetők meg."}),
 (0, "Képeslapok", "6 barát mindegyike küld egy képeslapot mindegyik másiknak. Hány képeslap ez?", 30, cnt(permutations(range(6), 2)), "Mindenki 5-öt küld.|Most számít az irány.|6 · 5", "6 · 5 = <b>30</b>.", "15: a küldő és a címzett nem cserélhető fel.", "", {15: "A lapnak iránya van."}),
 (1, "Hosszabb séta", "5 sarkot keletre, 3-at északra: hány legrövidebb út vezet a célig?", 56, paths(5, 3), "8 lépés.|3 északi lépés helyét választjuk.|„8 alatt a 3”", binom(8, 3) + " = <b>56</b>.", "", "", {15: "Nem szorzat."}),
 (1, "Útépítés", "4 jobbra, 3 fel a cél. A starttól 2-re jobbra és 1-re fel lévő kereszteződés le van zárva. Hány legrövidebb út marad?", 17, paths(4, 3, block=[(2, 1)]), "Komplementer.|Összes: 35.|A lezárt ponton át: 3 · 6.", "35 − 18 = <b>17</b>.", "35 − 9: a két szakasz összeadása.", "Rácspontos összegzéssel is 17.", {18: "Ez a lezárt ponton átmenő utak száma.", 26: "A két szakasz útjait szorozni kell."}),
 (1, "Körforgó", "Egy kör 4 egyforma méretű cikkét 3 színnel festjük úgy, hogy a szomszédosak különbözzenek (a kör nem forgatható el). Hányféleképpen?", 18, colorings(4, CYC4, 3), "Az 1. és 4. cikk is szomszédos.|Bontsd esetekre: a 3. olyan-e, mint az 1.|12 + 6", "12 + 6 = <b>18</b>.", "24: a kör bezárulását figyelmen kívül hagyni.", "", {24: "Az utolsó cikk az elsővel is szomszédos."}),
 (1, "Van benne piros", "4 egymás melletti mezőt pirosra vagy kékre festünk úgy, hogy legalább egy piros legyen. Hányféleképpen?", 15, cnt(product("PK", repeat=4), lambda t: "P" in t), "Összes festés: 2⁴.|Rossz: mind kék.|16 − 1", "16 − 1 = <b>15</b>.", "", "", {16: "A csupa kék nem jó."}),
 (1, "Automata", "100 Ft-ot fizetünk ki 50, 20 és 10 forintosokkal (bármelyik lehet 0 db). Hányféleképpen?", 10, cnt(product(range(3), range(6), range(11)), lambda t: 50 * t[0] + 20 * t[1] + 10 * t[2] == 100), "Az 50-esek száma szerint: 0, 1, 2.|0 db: a 20-asok száma 0–5.|6 + 3 + 1", "6 + 3 + 1 = <b>10</b>.", "A „csak 10-esekkel” eset kihagyása.", "", {}),
 (1, "Mindenkinek jut", "6 egyforma almát 3 gyerek között osztunk el úgy, hogy mindenki kapjon legalább egyet. Hányféleképpen?", 10, comps(6, 3, 1), "Sorolj fel rendszerezve az első gyerek szerint.|1: 4 mód, 2: 3 mód…|4 + 3 + 2 + 1", "4 + 3 + 2 + 1 = <b>10</b>.", "28: ebben van olyan, aki semmit sem kap.", "", {28: "Mindenki kapjon legalább egyet.", 3: "Nem csak a számhármasok halmaza: az is számít, ki mennyit kap."}),
 (1, "Vegyes pár", "Egy dobozban 5 piros és 3 kék golyó van (megszámozva). 2-t kihúzunk. Hány húzásban lesz egy piros és egy kék?", 15, cnt(combinations("PPPPPKKK", 2), lambda t: set(t) == {"P", "K"}), "Egy pirosat ÉS egy kéket.|5 · 3|szorzás", "5 · 3 = <b>15</b>.", "8 = 5 + 3.", "28 − 10 − 3 = 15.", {8: "Itt szorzunk: mindkét golyót választjuk.", 30: "A sorrend nem számít."}),
 (1, "Egyszínű pár", "Az előző dobozból hány húzásban lesz a két golyó azonos színű?", 13, C(5, 2) + C(3, 2), "Két piros VAGY két kék.|„5 alatt a 2” + „3 alatt a 2”|10 + 3", "10 + 3 = <b>13</b>.", "A két esetet szorozni (30).", "", {30: "Vagy-vagy: összeadunk."}),
 (1, "Hetes dobás", "Két dobókockával dobunk. Hány rendezett dobáspárnál lesz az összeg 7?", 6, cnt(product(range(1, 7), repeat=2), lambda t: sum(t) == 7), "A két kocka megkülönböztethető.|1+6, 2+5, …|6+1 is külön eset.", "(1;6), (2;5), (3;4), (4;3), (5;2), (6;1): <b>6</b>.", "3: a két kockát egyformának venni.", "", {3: "A (1;6) és a (6;1) két külön eset."}),
 (1, "Házaspárok", "4 házaspár találkozik. Mindenki kezet fog mindenkivel, kivéve a saját házastársát. Hány kézfogás?", 24, cnt(combinations(range(8), 2), lambda p: p[0] // 2 != p[1] // 2), "Összes pár: „8 alatt a 2”.|A házaspárok nem fognak kezet.|28 − 4", "28 − 4 = <b>24</b>.", "28 − 8: egy házaspár egy kihagyott kézfogás.", "8 · 6 / 2 = 24.", {20: "4 házaspár = 4 elmaradt kézfogás.", 28: "Vond le a házaspárokat."}),
 (1, "Egyenesek", "8 pont közül semelyik 3 nincs egy egyenesen. Hány egyenest határoznak meg?", 28, pairs(8), "Egy egyenest 2 pont határoz meg.|„8 alatt a 2”|8 · 7 / 2", binom(8, 2) + " = <b>28</b>.", "", "", {56: "AB és BA ugyanaz az egyenes."}),
 (1, "Háromszögek", "Ugyanebből a 8 pontból hány háromszög rajzolható?", 56, C(8, 3), "3 pont, sorrend nélkül.|„8 alatt a 3”|8 · 7 · 6 / 6", binom(8, 3) + " = <b>56</b>.", "", "", {336: "A csúcsok sorrendje nem számít."}),
 (2, "Sakktorna", "Egy sakktornán mindenki mindenkivel egyszer játszott: 45 parti volt. Hány résztvevő volt?", 10, only(n for n in range(2, 50) if pairs(n) == 45), "n(n − 1)/2 = 45|n² − n − 90 = 0|A pozitív gyök.", "n = <b>10</b> (a −9 nem megoldás).", "A 2-vel osztás elhagyása.", "10 · 9 / 2 = 45.", {9: "9 résztvevőnél 36 parti lenne."}),
 (2, "Visszavágók", "Egy oda-visszavágós bajnokságban 132 mérkőzést játszottak. Hány csapat indult?", 12, only(n for n in range(2, 50) if n * (n - 1) == 132), "n(n − 1) = 132|n² − n − 132 = 0|Két szomszédos szám szorzata.", "12 · 11 = 132, <b>n = 12</b>.", "n(n − 1)/2-t írni.", "", {17: "Itt nem kell 2-vel osztani."}),
 (2, "Melyik sokszög?", "Egy konvex sokszögnek 27 átlója van. Hány csúcsa van?", 9, only(n for n in range(3, 40) if diag(n) == 27), "n(n − 3)/2 = 27|n² − 3n − 54 = 0|A pozitív gyök.", "<b>n = 9</b> (a −6 nem megoldás).", "", "9 · 6 / 2 = 27.", {6: "A −6 ellentettje nem megoldás."}),
 (2, "Hány sarok?", "Egy rácson 2 lépést kell felfelé és valahányat jobbra menni. Pontosan 21 legrövidebb út van. Hány a jobbra lépés?", 5, only(a for a in range(1, 30) if paths(a, 2) == 21), "„a + 2 alatt a 2” = 21|(a + 2)(a + 1) = 42|Két szomszédos szám: 7 · 6.", "(a + 2)(a + 1) = 42 → <b>a = 5</b>.", "", "", {7: "A 7 az összes lépés száma."}),
 (2, "Kétsávos", "Egy kétsávos zászló sávjai különböző színűek. A rendelkezésre álló színekből 30 ilyen zászló készíthető. Hány szín van?", 6, only(n for n in range(2, 30) if cnt(permutations(range(n), 2)) == 30), "Felső sáv n, alsó n − 1.|n(n − 1) = 30|6 · 5", "n(n − 1) = 30 → <b>n = 6</b>.", "A sávok sorrendjének figyelmen kívül hagyása.", "", {5: "5 színnel 20 zászló lenne."}),
 (2, "Pontok", "Néhány pont közül semelyik 3 nem esik egy egyenesre, és pontosan 36 egyenest határoznak meg. Hány pont ez?", 9, only(n for n in range(2, 40) if pairs(n) == 36), "n(n − 1)/2 = 36|n(n − 1) = 72|9 · 8", "<b>n = 9</b>.", "", "", {8: "8 pont 28 egyenest ad."}),
 (3, "Egy egyenesen öt", "8 pontból 5 egy egyenesen van, a többi 3 „általános helyzetű”. Hány háromszög alkotható?", 46, C(8, 3) - C(5, 3), "Összes ponthármas: 56.|Az egy egyenesen lévő hármasok nem háromszögek.|56 − 10", "56 − 10 = <b>46</b>.", "A levonás elmaradása.", "", {56: "Az egy egyenesre eső 3 pont nem alkot háromszöget."}),
 (3, "Négy egy vonalban", "7 pontból 4 egy egyenesen van (más kollineáris hármas nincs). Hány különböző egyenest határoznak meg?", 16, C(7, 2) - C(4, 2) + 1, "Összes pár: 21.|A 4 pont 6 párja ugyanazt az egyenest adja.|21 − 6 + 1", "21 − 6 + 1 = <b>16</b>.", "A +1 elhagyása: a közös egyenes is egyenes.", "", {15: "A közös egyenest egyszer számolni kell.", 21: "A 4 pont párjai egyetlen egyenest adnak."}),
 (3, "Paralelogrammák", "4 párhuzamos egyenest 5 másik párhuzamos egyenes metsz. Hány paralelogramma látható?", 60, C(4, 2) * C(5, 2), "Egy paralelogrammához 2 + 2 egyenes kell.|„4 alatt a 2” · „5 alatt a 2”|6 · 10", "6 · 10 = <b>60</b>.", "4 · 5 = 20 (ezek a metszéspontok).", "", {20: "Ennyi a metszéspontok száma.", 12: "Csak a kis mezőket számoltad."}),
 (3, "Lépcső", "Egy 6 fokú lépcsőn egyszerre 1 vagy 2 fokot lépünk. Hányféleképpen juthatunk fel?", 13, stairs(6), "Az utolsó lépés 1 vagy 2.|Az n. fokra: f(n−1) + f(n−2).|1, 2, 3, 5, 8, …", "1, 2, 3, 5, 8, <b>13</b>.", "Csak a lépésösszetételeket számolni sorrend nélkül (4).", "Esetek a 2-es lépések száma szerint: 1 + 5 + 6 + 1.", {4: "A lépések sorrendje is számít."}),
 (3, "Körjáték", "6 gyerek körbe áll egy körjátékhoz. Anna és Bea egymás mellé szeretne kerülni. A forgatással egymásba vihető elrendezések azonosak. Hány megfelelő kör van?", 48, cnt(permutations(range(1, 6)), lambda t: 1 in (t[0], t[-1])), "Ragaszd össze Annát és Beát.|5 „elem” körben: (5 − 1)!|A blokkon belül 2 sorrend.", "4! · 2 = <b>48</b>.", "5! · 2 = 240: körben a forgatás nem ad újat.", "", {240: "Körben (n − 1)! a sorrendek száma.", 24: "A blokkon belül Anna lehet balra vagy jobbra."}),
]

Q = [
 (0, "4 jobbra, 2 fel: hány legrövidebb út?", None, 15, "„6 alatt a 2” = 15."),
 (0, "Mit kódol egy rácsút?", ["Egy J/F betűsorozatot", "Egy halmaz részhalmazait sorrenddel", "Csak a végpontot", "A rács területét"], 0, ["Igen.", "Nem.", "A végpont mindig ugyanaz.", "Nem."]),
 (1, "3 sáv, 4 szín, szomszédosak különbözők: hány?", None, 36, "4 · 3 · 3."),
 (1, "Körben 3 cikk, 3 szín, szomszédosak különbözők: hány?", None, 6, "3! = 6."),
 (2, "Hány mérkőzés: 6 csapat, mindenki mindenkivel egyszer?", None, 15, "„6 alatt a 2”."),
 (2, "Hatszög átlóinak száma?", None, 9, "6 · 3 / 2."),
 (2, "Melyik képlet a konvex n-szög átlóié?", ["n(n − 1)/2", "n(n − 3)/2", "n(n − 1)", "n − 3"], 1, ["Ez az összes szakasz.", "Igen.", "Ez az irányított párok száma.", "Ez egy csúcsból induló átlók száma."]),
 (3, "2 egyforma cukorka 3 gyerek között (0 is lehet): hányféle?", None, 6, "200, 020, 002, 110, 101, 011."),
 (4, "4 piros, 1 kék golyóból kettőt húzunk. Az 10 húzásból hányban van kék?", None, 4, "1 · 4."),
 (4, "Mi a valószínűség két képlete mögötti feltétel?", ["Az elemi események egyformán valószínűek.", "Legfeljebb 36 eset van.", "A sorrend mindig számít.", "Visszatevéssel húzunk."], 0, ["Igen.", "Nincs ilyen korlát.", "Nem kötelező.", "Nem kötelező."]),
 (4, "Két kockadobás: az összeg 4 valószínűsége?", ["3/36", "2/36", "1/11", "4/36"], 0, ["(1;3), (2;2), (3;1).", "A (2;2) is eset.", "Az összegek nem egyformán valószínűek.", "Csak három eset."]),
 (3, "100 Ft 50-esekkel és 20-asokkal: hány mód?", None, 2, "2 × 50, vagy 5 × 20."),
]

B = [
 ("Átlók", "Hány átlója van a tízszögnek?", ["Egy csúcsból 9 szakasz indul a többi csúcshoz.", "Ebből 7 átló.", "10 · 7 = 70 átló."], 2, "Minden átlót mindkét végpontjánál megszámoltunk.", "70 / 2 = 35."),
 ("Rácsút", "4 jobbra, 3 fel: hány legrövidebb út?", ["Minden út 4 J-ből és 3 F-ből áll.", "Ezek sorrendje: 7!.", "Tehát 5040 út."], 1, "Az egyforma betűk felcserélése nem ad új utat.", "7! / (4! · 3!) = 35."),
 ("Körszínezés", "4 cikkes kör, 3 szín.", ["Az 1. cikk 3-féle.", "Minden következő cikk 2-féle, mert a megelőzőtől különbözik.", "3 · 2 · 2 · 2 = 24 jó színezés."], 1, "Az utolsó cikk az elsőtől is különbözzön!", "18."),
 ("Valószínűség", "Két érmét dobunk fel. p(egy fej és egy írás)?", ["A lehetséges kimenetek: két fej, két írás, vegyes.", "Ez 3 egyformán valószínű eset.", "p = 1/3."], 1, "A „vegyes” kétféleképpen jön ki (FI, IF).", "p = 2/4 = 1/2."),
 ("Szétosztás", "5 különböző könyvet osztunk 2 diáknak.", ["A könyvek különbözők.", "Elég megmondani, az első hány könyvet kap: 0–5.", "6 lehetőség."], 1, "Különböző tárgyaknál az is számít, MELYIKET kapja.", "2⁵ = 32."),
 ("Lezárt pont", "4 × 3-as rács, a (2;1) pont zárva.", ["Összes út: 35.", "A zárt pontig 3 út, onnan a célig 6 út.", "A zárt ponton 3 + 6 = 9 út megy át, marad 26."], 2, "A két útszakasz egymás után következik: szorozni kell.", "35 − 18 = 17."),
]

SK = ["Rácsutak", "Színezés", "Párok és átlók", "Szétosztás", "Valószínűség"]
CH = [
 lib.chapter("utak", "Útvonalak", "Útvonalak a rácson", "Minden út egy betűsorozat.", c1),
 lib.chapter("szinezes", "Színezés", "Színezési feladatok", "Tartományonként haladva, a szomszédokra figyelve.", c2),
 lib.chapter("parok", "Párok, átlók", "Kézfogás, mérkőzés, átló", "Egy gondolat sok ruhában.", c3),
 lib.chapter("szetosztas", "Szétosztás", "Szétosztás és felsorolás", "Egyforma tárgyak, különböző gyerekek.", c4),
 lib.chapter("valsz", "Valószínűség", "Kombinatorika a valószínűségben", "Kedvező per összes – ugyanazzal a modellel.", c5),
] + lib.std_chapters("m7", E, B, P, Q, SK, ["utak", "szinezes", "parok", "szetosztas", "valsz"])

MOD = dict(key="m7", num=7, title="Érettségi feladattípusok", short="Érettségi típusok",
           tagline="Útvonalak, színezés, kézfogás, átlók, szétosztás és valószínűség.",
           card="Rácsutak, színezés, mérkőzések, szétosztás, valószínűség.", chapters=CH, js=JS)
