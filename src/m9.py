# -*- coding: utf-8 -*-
"""9. modul: témazáró, A és B változat."""
from itertools import permutations, product, combinations
import lib
from lib import C, F, V, cnt, only, arr, adj, ndistinct, card, note, table

def it(label, pts, q, ans, chk, sol, guide):
    assert ans == chk, (label, ans, chk)
    assert sum(g[0] for g in guide) == pts, (label, "pontok")
    return dict(label=label, pts=pts, q=q, ans=ans, sol=sol, guide=guide)

def two(model, result="Helyes végeredmény."):
    return [(1, model), (1, result)]

def three(a, b, c="Helyes végeredmény."):
    return [(1, a), (1, b), (1, c)]

pairs = lambda n: cnt(combinations(range(n), 2))
diag = lambda n: cnt(combinations(range(n), 2), lambda p: (p[1] - p[0]) % n not in (1, n - 1))
threes = lambda cond: cnt(range(100, 1000), cond)
PEOPLE = "FFFFFLLLLLL"
digA = list(permutations("123456", 3))
digB = [t for t in permutations("012345", 3) if t[0] != "0"]

A1 = [
 it("1.", 2, "Hányféle sorrendben állhat sorba 6 ember?", 720, cnt(permutations(range(6))), "6! = 720.", two("Felismerte: sorba rendezés, 6!.")),
 it("2.", 2, "Egy 9 fős társaságból elnököt és helyettest választanak. Hányféleképpen?", 72, cnt(permutations(range(9), 2)), "9 · 8 = 72, mert a két tisztség különböző.", two("9 · 8 (a sorrend számít).")),
 it("3.", 2, "12 diákból 3 fős, egyenrangú tagokból álló csapatot választunk. Hányféleképpen?", 220, cnt(combinations(range(12), 3)), "„12 alatt a 3” = 12 · 11 · 10 / 6 = 220.", two("„12 alatt a 3” felírása.")),
 it("4.", 2, "Hány négyjegyű kód készíthető a 0–9 számjegyekből, ha minden jegy legfeljebb egyszer szerepelhet? (A kód 0-val is kezdődhet.)", 5040, cnt(permutations(range(10), 4)), "10 · 9 · 8 · 7 = 5040.", two("10 · 9 · 8 · 7.")),
 it("5.", 2, "Hány „szó” rakható ki a PAPAJA szó betűiből (mindegyiket felhasználva)?", 60, ndistinct("PAPAJA"), "6 betű: 2 P, 3 A, 1 J. 6! / (2! · 3!) = 60.", two("6! / (2! · 3!).")),
 it("6.", 2, "Egy 25 fős osztályban 15-en sportolnak, 12-en zenélnek, 5-en egyik sem. Hányan sportolnak és zenélnek is?", 7, only(x for x in range(13) if 15 + 12 - x == 25 - 5), "Legalább egyet 20-an: 15 + 12 − x = 20, x = 7.", two("Legalább egyet 25 − 5 = 20 tanuló csinál.")),
 it("7.", 3, "Egy sakktornán mindenki mindenkivel egyszer játszott, összesen 78 parti volt. Hányan indultak?", 13, only(n for n in range(2, 60) if pairs(n) == 78), "n(n − 1)/2 = 78 → n² − n − 156 = 0 → n = 13 (vagy −12, ez nem megoldás).", three("Egyenlet: n(n − 1)/2 = 78.", "Másodfokú egyenlet helyes megoldása.", "n = 13, a negatív gyök elvetése.")),
 it("8.", 3, "Hány olyan háromjegyű szám van, amelyben szerepel a 0 számjegy?", 171, threes(lambda v: "0" in str(v)), "Összes: 900; 0 nélkül: 9³ = 729; 900 − 729 = 171.", three("Összes háromjegyű: 900.", "0 nélkül: 9 · 9 · 9.")),
]

A2 = [
 ("9. feladat", "Egy vetélkedőre 5 fiú és 6 lány jelentkezett.", [
  it("a)", 2, "Hányféleképpen választható ki közülük egy 4 fős csapat?", 330, cnt(combinations(range(11), 4)), "„11 alatt a 4” = 330.", two("„11 alatt a 4”.")),
  it("b)", 3, "Hány olyan 4 fős csapat van, amelyben pontosan 2 fiú és 2 lány van?", 150, cnt(combinations(range(11), 4), lambda t: sum(PEOPLE[i] == "F" for i in t) == 2), "„5 alatt a 2” · „6 alatt a 2” = 10 · 15 = 150.", three("Fiúk: „5 alatt a 2” = 10, lányok: „6 alatt a 2” = 15.", "Szorzás.")),
  it("c)", 3, "Hány olyan 4 fős csapat van, amelyben legalább egy fiú van?", 315, cnt(combinations(range(11), 4), lambda t: any(PEOPLE[i] == "F" for i in t)), "Komplementer: 330 − „6 alatt a 4” = 330 − 15 = 315.", three("Komplementer (vagy 4 eset) felismerése.", "Csupa lány: „6 alatt a 4” = 15.")),
  it("d)", 3, "Egy 2 fiúból és 2 lányból álló csapat tagjai sorba állnak úgy, hogy a két fiú nem áll egymás mellett. Hányféle sorrend lehet?", 12, arr(4, lambda t: not adj(t, 0, 1)), "Összes: 4! = 24; a két fiú egymás mellett: 3! · 2 = 12; 24 − 12 = 12.", three("Összes sorrend: 24.", "Szomszédos fiúk: 3! · 2 = 12.")),
 ]),
 ("10. feladat", "Az 1, 2, 3, 4, 5, 6 számjegyekből háromjegyű számokat képezünk, mindegyik jegyet legfeljebb egyszer használva.", [
  it("a)", 2, "Hány ilyen szám van?", 120, len(digA), "6 · 5 · 4 = 120.", two("6 · 5 · 4.")),
  it("b)", 3, "Hány páros közülük?", 60, cnt(digA, lambda t: int(t[2]) % 2 == 0), "Utolsó jegy 3-féle, a többi 5 · 4: 3 · 20 = 60.", three("Az utolsó jegy páros: 3 lehetőség.", "A többi hely: 5 · 4.")),
  it("c)", 3, "Hány nagyobb 400-nál?", 60, cnt(digA, lambda t: int("".join(t)) > 400), "Első jegy 4, 5 vagy 6: 3 · 5 · 4 = 60.", three("Az első jegy 4, 5 vagy 6.", "A többi hely: 5 · 4.")),
  it("d)", 3, "Hány olyan van, amely páros ÉS nagyobb 400-nál?", 28, cnt(digA, lambda t: int("".join(t)) > 400 and int(t[2]) % 2 == 0), "Első 4 vagy 6: az utolsó 2 páros közül, középen 4 jegy → 8 + 8; első 5: az utolsó 3 páros közül → 12. Összesen 28.", three("Esetszétválasztás az első jegy szerint.", "Az esetek helyes számolása (8, 12, 8).")),
 ]),
]

B1 = [
 it("1.", 2, "Hányféle sorrendben rakható 5 különböző könyv egy polcra?", 120, cnt(permutations(range(5))), "5! = 120.", two("Felismerte: 5!.")),
 it("2.", 2, "10 versenyző között hányféleképpen oszolhat meg az arany-, ezüst- és bronzérem (holtverseny nincs)?", 720, cnt(permutations(range(10), 3)), "10 · 9 · 8 = 720.", two("10 · 9 · 8.")),
 it("3.", 2, "Egy 11 tagú társaságban mindenki mindenkivel egyszer kezet fog. Hány kézfogás történik?", 55, pairs(11), "„11 alatt a 2” = 55.", two("11 · 10 / 2.")),
 it("4.", 2, "Az A, B, C, D, E betűkből hány 3 betűs „szó” készíthető, ha a betűk ismétlődhetnek?", 125, cnt(product(range(5), repeat=3)), "5³ = 125.", two("5³.")),
 it("5.", 2, "Hány „szó” rakható ki a KOKOSZ betűiből (K, O, K, O, S, Z – hat külön kártya, az SZ itt két betű)?", 180, ndistinct("KOKOSZ"), "6! / (2! · 2!) = 180.", two("6! / (2! · 2!).")),
 it("6.", 2, "Egy 30 fős csoportban 18-an tanulnak angolul, 14-en németül, 6-an mindkét nyelvet. Hányan egyik nyelvet sem?", 4, 30 - len(set(range(18)) | set(range(12, 26))), "Legalább egyet: 18 + 14 − 6 = 26; 30 − 26 = 4.", two("Legalább egy nyelvet 26-an tanulnak.")),
 it("7.", 3, "Egy konvex sokszögnek 35 átlója van. Hány oldalú?", 10, only(n for n in range(3, 60) if diag(n) == 35), "n(n − 3)/2 = 35 → n² − 3n − 70 = 0 → n = 10 (vagy −7, ez nem megoldás).", three("Egyenlet: n(n − 3)/2 = 35.", "Másodfokú egyenlet helyes megoldása.", "n = 10, a negatív gyök elvetése.")),
 it("8.", 3, "Hány olyan háromjegyű szám van, amelyben szerepel az 5 számjegy?", 252, threes(lambda v: "5" in str(v)), "Összes: 900; 5 nélkül: 8 · 9 · 9 = 648; 900 − 648 = 252.", three("Összes háromjegyű: 900.", "5 nélkül: 8 · 9 · 9.")),
]

TEN = "MMMMHHHHHH"
B2 = [
 ("9. feladat", "Egy 10 fős szakkörbe 4 matematikát és 6 magyart kedvelő diák jár (mindenki pontosan az egyiket).", [
  it("a)", 2, "Hányféleképpen választható ki közülük 3 diák?", 120, cnt(combinations(range(10), 3)), "„10 alatt a 3” = 120.", two("„10 alatt a 3”.")),
  it("b)", 3, "Hány olyan 3 fős csoport van, amelyben pontosan 1 matekos és 2 magyaros van?", 60, cnt(combinations(range(10), 3), lambda t: sum(TEN[i] == "M" for i in t) == 1), "4 · „6 alatt a 2” = 4 · 15 = 60.", three("Matekos: 4; magyarosok: „6 alatt a 2” = 15.", "Szorzás.")),
  it("c)", 3, "Hány olyan 3 fős csoport van, amelyben legalább egy matekos van?", 100, cnt(combinations(range(10), 3), lambda t: any(TEN[i] == "M" for i in t)), "120 − „6 alatt a 3” = 120 − 20 = 100.", three("Komplementer (vagy 3 eset) felismerése.", "Csupa magyaros: „6 alatt a 3” = 20.")),
  it("d)", 3, "A 10 diákból kapitányt és mellé 2 egyenrangú segítőt választunk. Hányféleképpen?", 360, len({(c, frozenset(h)) for c in range(10) for h in combinations([i for i in range(10) if i != c], 2)}), "10 · „9 alatt a 2” = 10 · 36 = 360.", three("Kapitány: 10 lehetőség.", "Segítők: „9 alatt a 2” = 36.")),
 ]),
 ("10. feladat", "A 0, 1, 2, 3, 4, 5 számjegyekből háromjegyű számokat képezünk, mindegyik jegyet legfeljebb egyszer használva.", [
  it("a)", 2, "Hány ilyen szám van?", 100, len(digB), "Az első jegy nem 0: 5 · 5 · 4 = 100.", two("5 · 5 · 4 (az első jegy nem 0).")),
  it("b)", 3, "Hány páros közülük?", 52, cnt(digB, lambda t: int(t[2]) % 2 == 0), "0 végű: 5 · 4 = 20; 2 vagy 4 végű: 2 · 4 · 4 = 32; összesen 52.", three("Két eset: 0 végű (20).", "2 vagy 4 végű (32).")),
  it("c)", 3, "Hány osztható 5-tel?", 36, cnt(digB, lambda t: int("".join(t)) % 5 == 0), "0 végű: 20; 5 végű: 4 · 4 = 16; összesen 36.", three("0 végű: 20.", "5 végű: 4 · 4 = 16.")),
  it("d)", 3, "Hány nagyobb 300-nál?", 60, cnt(digB, lambda t: int("".join(t)) > 300), "Az első jegy 3, 4 vagy 5: 3 · 5 · 4 = 60.", three("Az első jegy 3, 4 vagy 5.", "A többi hely: 5 · 4.")),
 ]),
]

def item(v, x):
    gid = "m9%s-%s" % (v, x["label"].strip(".)"))
    guide = "".join('<label><input type="checkbox" data-p="%d"><span>%s (%d pont)</span></label>' % (p, t, p) for p, t in x["guide"][:-1])
    return guide, x

def render(v, I, II):
    out, n = [], 0
    def one(x, key):
        steps = "".join('<label><input type="checkbox" data-p="%d"><span>%s <b>(%d pont)</b></span></label>' % (p, t, p) for p, t in x["guide"][:-1])
        return ('<div class="item" data-key="%s" data-pts="%d" data-ans="%d"><p><b>%s</b> %s <span class="pts">%d pont</span></p>'
                '<div class="row"><label for="%s">Válasz:</label><input type="text" id="%s" inputmode="numeric" placeholder="szám" autocomplete="off"></div>'
                '<div class="guidebox" hidden><p class="msg"></p><p><b>Megoldás:</b> %s</p><div class="partial"><p>Ha a végeredmény nem jó, jelöld be, ami a füzetedben helyesen szerepel:</p>%s</div></div></div>'
                % (key, x["pts"], x["ans"], x["label"], x["q"], x["pts"], key, key, x["sol"], steps))
    out.append('<div class="task"><h3>I. rész – rövid feladatok <span class="pts">%d pont</span></h3>%s</div>'
               % (sum(x["pts"] for x in I), "".join(one(x, "m9%s-%d" % (v, i)) for i, x in enumerate(I))))
    out.append('<h3>II. rész – összetett feladatok <span class="pts">%d pont</span></h3>' % sum(x["pts"] for g in II for x in g[2]))
    for gi, (title, intro, items) in enumerate(II):
        out.append('<div class="task"><h4>%s</h4><p>%s</p>%s</div>' % (title, intro, "".join(one(x, "m9%s-%d-%d" % (v, gi, i)) for i, x in enumerate(items))))
    total = sum(x["pts"] for x in I) + sum(x["pts"] for g in II for x in g[2])
    assert total == 40 and sum(x["pts"] for x in I) == 18, total
    bar = ('<div class="examtimer"><span class="timer" aria-live="off">45:00</span><button type="button" class="btn primary tstart">Indítás</button></div><div class="floatclock" hidden aria-hidden="true">45:00</div>')
    end = ('<div class="row"><button type="button" class="btn primary submit">Beadás és javítás</button><button type="button" class="btn again">Elölről kezdem</button></div>'
           '<p class="msg xstatus" aria-live="polite"></p><div class="note result" hidden></div>')
    return '<div class="zexam" data-v="%s">%s%s%s</div>' % (v.upper(), bar, "".join(out), end)

info = ('<p>Két azonos felépítésű és nehézségű változat. Írd meg az egyiket az anyag végén, a másikat néhány nap múlva.</p>'
        + table(["Rész", "Feladatok", "Pont"], [["I.", "8 rövid feladat", "18"], ["II.", "2 összetett feladat, 4–4 kérdéssel", "22"], ["Összesen", "45 perc", "40"]])
        + table(["Pont", "Jegy"], [["32–40", "5 (jeles)"], ["24–31", "4 (jó)"], ["16–23", "3 (közepes)"], ["10–15", "2 (elégséges)"], ["0–9", "1 (elégtelen)"]])
        + note("Így dolgozz", "Számológépet használhatsz. A megoldás menetét <b>írd le a füzetedbe</b>: a vizsgán a gondolatmenetért is jár pont. Beadás után a gép a végeredményeket ellenőrzi; a részpontokat te jelölöd be a javítási útmutató alapján, őszintén.")
        + note("Megjegyzés", "Ez gyakorló témazáró: a pontozás és a jegyhatárok tájékoztató jellegűek, nem hivatalos érettségi útmutató.", "lav"))

CH = [
 lib.chapter("tudnivalok", "Tudnivalók", "Mielőtt elkezded", "45 perc, 40 pont, két változat.", info),
 lib.chapter("a", "A változat", "Témazáró – A változat", "Indítsd el az órát, ha készen állsz.", render("a", A1, A2)),
 lib.chapter("b", "B változat", "Témazáró – B változat", "Ugyanaz a felépítés, új feladatok.", render("b", B1, B2)),
]

JS = r"""
const {$,$$,el,msg,parse,store,save}=K;
if(!store.test||typeof store.test!=='object')store.test={};
const grade=p=>p>=32?'5 (jeles)':p>=24?'4 (jó)':p>=16?'3 (közepes)':p>=10?'2 (elégséges)':'1 (elégtelen)';
$$('.zexam').forEach(ex=>{
  const v=ex.dataset.v,S=store.test[v]||(store.test[v]={vals:{},done:false,ticks:{},end:0}),items=$$('.item',ex),clock=ex.querySelector('.timer'),start=ex.querySelector('.tstart'),em=ex.querySelector('.xstatus'),res=ex.querySelector('.result'),fc=ex.querySelector('.floatclock'),stop=()=>{if(iv){clearInterval(iv);iv=null}fc.hidden=true};
  let iv=null,armed=false;
  function tick(){const left=Math.max(0,Math.round((S.end-Date.now())/1000));clock.textContent=String(Math.floor(left/60)).padStart(2,'0')+':'+String(left%60).padStart(2,'0');fc.textContent=clock.textContent;fc.hidden=!left;
    if(!left&&iv){clearInterval(iv);iv=null;start.textContent='Lejárt az idő';msg(em,'Lejárt a 45 perc. Fejezd be a megkezdett gondolatot, és add be.','bad')}}
  function run(){if(iv)clearInterval(iv);start.disabled=true;start.textContent='Fut az idő';iv=setInterval(tick,1000);tick()}
  start.onclick=()=>{S.end=Date.now()+45*60*1000;save();run()};
  function score(){let sum=0,part=[0,0];items.forEach((d,i)=>{const pts=+d.dataset.pts,val=parse(d.querySelector('input[type=text]').value),ok=val===+d.dataset.ans,boxes=$$('input[type=checkbox]',d);
      let p=ok?pts:boxes.reduce((a,b)=>a+(b.checked?+b.dataset.p:0),0);sum+=p;part[d.closest('.task').querySelector('h4')?1:0]+=p;
      msg(d.querySelector('.msg'),(ok?'✓ Helyes végeredmény: ':val===null?'Nem adtál választ. A helyes: ':'✗ A helyes végeredmény: ')+d.dataset.ans+' · '+p+' / '+pts+' pont',ok?'good':'bad');
      d.querySelector('.partial').hidden=ok});
    res.hidden=false;res.innerHTML='<p class="big">'+sum+' / 40 pont · jegy: '+grade(sum)+'</p><p>I. rész: '+part[0]+' / 18 · II. rész: '+part[1]+' / 22</p><p>A nem teljes pontos feladatok típusát keresd meg az 1–8. modulban, és oldj meg belőle még hármat.</p>';
    store.quiz.m9=sum+'/40 ('+v+')';save();K.progress&&K.progress()}
  function lock(on){items.forEach(d=>{d.querySelector('input[type=text]').readOnly=on;d.querySelector('.guidebox').hidden=!on});ex.querySelector('.submit').hidden=on;start.disabled=on||!!iv}
  items.forEach(d=>{const k=d.dataset.key,inp=d.querySelector('input[type=text]');inp.value=S.vals[k]||'';inp.addEventListener('input',()=>{S.vals[k]=inp.value;save()});
    $$('input[type=checkbox]',d).forEach((b,j)=>{b.checked=!!S.ticks[k+':'+j];b.onchange=()=>{S.ticks[k+':'+j]=b.checked;save();score()}})});
  ex.querySelector('.submit').onclick=()=>{const empty=items.filter(d=>parse(d.querySelector('input[type=text]').value)===null).length;
    if(empty&&!armed){armed=true;msg(em,empty+' kérdés még üres. Ha így is beadod, koppints újra a gombra.','bad');return}
    armed=false;msg(em,'');S.done=true;save();if(iv){stop();start.textContent='Beadva'}lock(true);score();res.scrollIntoView({block:'center'})};
  let reset=false;const ab=ex.querySelector('.again');
  ab.onclick=()=>{if(!reset){reset=true;ab.textContent='Biztosan törlöd? Koppints újra';setTimeout(()=>{reset=false;ab.textContent='Elölről kezdem'},4000);return}
    reset=false;ab.textContent='Elölről kezdem';stop();S.vals={};S.ticks={};S.done=false;S.end=0;save();items.forEach(d=>{d.querySelector('input[type=text]').value='';$$('input[type=checkbox]',d).forEach(b=>b.checked=false)});res.hidden=true;msg(em,'');clock.textContent='45:00';start.textContent='Indítás';lock(false);ex.closest('.lesson').scrollIntoView()};
  if(S.done){lock(true);score()}else if(S.end>Date.now())run();else if(S.end){clock.textContent='00:00';start.textContent='Újraindítás'}
});
"""

CSS = ".floatclock{position:fixed;right:12px;bottom:calc(12px + env(safe-area-inset-bottom));z-index:6;background:var(--deep);color:#fff;border-radius:30px;padding:6px 16px;font:700 1.15rem var(--serif);font-variant-numeric:tabular-nums;box-shadow:0 4px 14px #0003}.floatclock[hidden]{display:none}.examtimer{display:flex;gap:12px;align-items:center;justify-content:center;padding:8px 0;border-bottom:1px solid var(--rule)}.examtimer .timer{font-size:1.5rem;min-width:4.6em;text-align:center}.item{padding:12px 0;border-top:1px dashed var(--rule)}.item>p{margin:0 0 8px}.task h3{margin-top:6px}@media print{.mast,.side,.hero,.examtimer,.zexam .row .btn,.guidebox,.zexam .result,.lesson>.end,.floatclock{display:none!important}.layout{display:block}.item input{border:0;border-bottom:1px solid #000}}"

MOD = dict(key="m9", num=9, title="Témazáró", short="Témazáró",
           tagline="Mérd fel a tudásod: két teljes dolgozat javítási útmutatóval.",
           card="A és B változat, 45 perc, 40 pont, javítási útmutatóval.", chapters=CH, js=JS, css=CSS)
