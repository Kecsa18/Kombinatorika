# -*- coding: utf-8 -*-
"""Feladatok, tudáspróba, hibakereső. Minden számszerű választ teljes felsorolás ellenőriz."""
from itertools import product, permutations, combinations

def cnt(it, cond=lambda t: True):
    return sum(1 for t in it if cond(t))

def steps(n, sizes):
    """Lépéssorozatok száma, ha a sorrend számít."""
    if n == 0:
        return 1
    return sum(steps(n - s, sizes) for s in sizes if s <= n)

def pays(total, coins):
    """Kifizetések száma, ha a sorrend nem számít."""
    return cnt(product(*[range(total // c + 1) for c in coins]),
               lambda t: sum(a * c for a, c in zip(t, coins)) == total)

def diagonals(n):
    return cnt(combinations(range(n), 2), lambda p: (p[1] - p[0]) % n not in (1, n - 1))

def nums(digits, length, repeat=False, cond=lambda v: True):
    it = product(digits, repeat=length) if repeat else permutations(digits, length)
    return cnt(it, lambda t: t[0] != 0 and cond(int("".join(map(str, t)))))

def match(need):
    def go(a, b):
        if a == need or b == need:
            return 1
        return go(a + 1, b) + go(a, b + 1)
    return go(0, 0)

def only(values):
    """Az egyetlen megoldás a pozitív egészek között."""
    v = list(values)
    assert len(v) == 1, v
    return v[0]

# szint: 0 alapozás, 1 alkalmazás, 2 visszafelé és alaphalmaz, 3 kihívás
# (szint, cím, szöveg, válasz, ellenőrzés, [3 tipp], megoldás, tipikus hiba, más úton, {rossz válasz: visszajelzés})
P = [
(0, "Póló és nadrág", "Andrisnak 5 különböző pólója és 3 különböző nadrágja van. Hányféleképpen öltözhet fel, ha egy pólót és egy nadrágot vesz fel?",
 15, cnt(product(range(5), range(3))),
 ["Két döntést hozol: pólót is, nadrágot is választasz.", "Egy rögzített pólóhoz hány nadrág tartozhat?", "Mind az 5 pólóhoz 3 nadrág tartozik."],
 "Képzelj el egy táblázatot 5 sorral (pólók) és 3 oszloppal (nadrágok). Minden mező egy öltözék: <b>5 · 3 = 15</b>.",
 "Az 5 + 3 = 8 a ruhadarabok száma, nem az öltözékeké.", "Sorold fel nadrágonként: 5 + 5 + 5 = 15.",
 {8: "Összeadtál. Itt pólót ÉS nadrágot is választasz, tehát minden pólóhoz jár mindhárom nadrág."}),
(0, "Leves és főétel", "Az étlapon 4 leves és 6 főétel szerepel. Hányféle kétfogásos menü (egy leves, egy főétel) állítható össze?",
 24, cnt(product(range(4), range(6))),
 ["Egy menü egy (leves, főétel) pár.", "Az első döntés eredménye nem szűkíti a másodikat.", "4 csoport, mindegyikben 6 menü."],
 "Levesenként 6 menü, 4 leves: <b>4 · 6 = 24</b>.", "A 10 azt számolná meg, hány ételből választhatsz egyetlen fogást.", "Főételenként 4 menü, 6 főétel: 6 · 4 = 24.",
 {10: "A 4 + 6 akkor lenne jó, ha csak EGY fogást kérnél: levest vagy főételt."}),
(0, "Két érme és egy kocka", "Egyszerre feldobunk egy 5 forintost, egy 10 forintost és egy dobókockát. Hányféle eredmény lehetséges?",
 24, cnt(product("FI", "FI", range(6))),
 ["A két érme különböző, tehát a „fej–írás” és az „írás–fej” két külön eredmény.", "Három egymástól független „eszközöd” van.", "Az egyik érmének 2, a másiknak 2, a kockának 6 kimenetele van."],
 "2 · 2 · 6 = <b>24</b>. A fadiagramnak három szintje van, és minden elágazás egyforma.", "Ha a két érmét nem különbözteted meg, a FI és az IF egybeolvad, és 18 jön ki.", "A két érme 4 eredménye (FF, FI, IF, II) mindegyikéhez 6 dobás: 4 · 6 = 24.",
 {10: "Összeadtál (2 + 2 + 6). Egy eredmény mindhárom eszközről egyszerre mond valamit.", 18: "A két érme különböző címletű, ezért a fej–írás és az írás–fej nem ugyanaz."}),
(0, "Kétbetűs jelsorok", "Az A, B és C betűkből kétbetűs jelsorokat írunk. Egy betű többször is szerepelhet. Hány jelsor készíthető?",
 9, cnt(product("ABC", repeat=2)),
 ["Két üres helyet tölts ki.", "Az első helyre hány betű kerülhet? És a másodikra?", "Az ismétlés megengedett: a második helyre is mind a 3 betű jöhet."],
 "AA, AB, AC, BA, BB, BC, CA, CB, CC: <b>3 · 3 = 9</b>.", "A 6 azt jelenti, hogy kimaradt az AA, BB, CC.", "Rajzolj 3×3-as táblázatot: sor az első, oszlop a második betű.",
 {6: "Kimaradtak az AA, BB, CC jelsorok. A feladat megengedi az ismétlést."}),
(0, "Egy golyót húzunk", "Egy dobozban 4 piros és 5 kék golyó van, mindegyiken más szám áll. Egyetlen golyót veszünk ki. Hányféle golyó kerülhet a kezünkbe?",
 9, len(["p%d" % i for i in range(4)] + ["k%d" % i for i in range(5)]),
 ["Hány döntés történik: egy vagy kettő?", "A golyó VAGY piros, VAGY kék.", "Két egymást kizáró eset: add össze őket."],
 "Egy golyót húzunk, amely vagy piros (4 lehetőség), vagy kék (5 lehetőség): <b>4 + 5 = 9</b>.", "A reflexszerű szorzás: 4 · 5 = 20 két golyót írna le (egy pirosat és egy kéket).", "Számozd meg a golyókat 1-től 9-ig.",
 {20: "A 4 · 5 egy piros ÉS egy kék golyó együttes kiválasztása. Itt csak egy golyót veszünk ki."}),
(0, "Nyolc a két kockán", "Egy piros és egy kék dobókockát dobunk fel. Hányféle dobás esetén lesz a két szám összege 8?",
 5, cnt(product(range(1, 7), repeat=2), lambda t: sum(t) == 8),
 ["Írd fel (piros, kék) párokként.", "Kezdd a legkisebb lehetséges piros számmal, és haladj sorban.", "A piros legalább 2, mert a kék legfeljebb 6."],
 "(2;6), (3;5), (4;4), (5;3), (6;2): <b>5</b> dobás.", "A (2;6) és a (6;2) két külön dobás, mert a kockák különböző színűek. A (4;4) viszont csak egy.", "A 6×6-os táblázatban a 8-as összegek egy átlót alkotnak, 5 mezővel.",
 {3: "Csak a számpárokat számoltad meg. A piros 2 – kék 6 és a piros 6 – kék 2 két külön dobás.", 6: "A (4;4) csak egyszer fordul elő: a két kocka felcserélése itt nem ad új dobást."}),
(0, "Koccintás", "Hat barát mindegyike mindegyikkel pontosan egyszer koccint. Hány koccintás történik?",
 15, cnt(combinations(range(6), 2)),
 ["Egy koccintás két embert érint.", "Ha mindenkit megkérdezel, hányszor koccintott, 6 · 5 lesz a válaszok összege.", "Így minden koccintást kétszer számoltál."],
 "Mind a 6 ember 5-ször koccint, ez 30. Minden koccintást két ember is bemondott: <b>30 : 2 = 15</b>.", "A 30 minden koccintást kétszer tartalmaz.", "Az első 5 új emberrel koccint, a második már csak 4-gyel, és így tovább: 5 + 4 + 3 + 2 + 1 = 15.",
 {30: "Az Anna–Béla és a Béla–Anna ugyanaz a koccintás. Felezz!", 36: "Senki sem koccint saját magával, és egy koccintás két emberé."}),
(0, "Három számjegy, három hely", "Hány háromjegyű szám írható fel az 5, 6, 7 számjegyekből, ha mindegyiket pontosan egyszer használjuk?",
 6, nums([5, 6, 7], 3),
 ["Sorold fel növekvő sorrendben.", "Hány szám kezdődik 5-tel?", "Az első helyre 3, a másodikra 2, a harmadikra 1 jegy marad."],
 "567, 576, 657, 675, 756, 765: <b>3 · 2 · 1 = 6</b>.", "A 27 azt jelentené, hogy egy jegyet többször is felhasználhatsz.", "Mindhárom kezdőjegyhez 2 szám tartozik: 2 + 2 + 2.",
 {27: "Minden jegy pontosan egyszer szerepelhet, ezért helyről helyre eggyel fogy a választék."}),

(1, "Páros számok", "Hány háromjegyű páros szám írható az 1, 2, 3, 4, 5 számjegyekből, ha a számjegyek nem ismétlődhetnek?",
 24, nums([1, 2, 3, 4, 5], 3, cond=lambda v: v % 2 == 0),
 ["Melyik helyre vonatkozik a feltétel? Azt töltsd ki először.", "Az utolsó jegy 2 vagy 4.", "Utána a százasok helyére 4, a tízesekére 3 jegy marad."],
 "Egyesek: 2 lehetőség. Százasok: a maradék 4 jegy. Tízesek: a maradék 3 jegy. <b>2 · 4 · 3 = 24</b>.", "Ha a feltételes helyet utoljára hagyod, nem tudod, hány páros jegyed maradt.", "Az 5 · 4 · 3 = 60 ilyen szám közül az 5 jegy közül 2 páros, tehát a számok 2/5 része páros: 24.",
 {60: "Ez az összes háromjegyű szám. A párosság még nincs figyelembe véve.", 30: "Nem a számok fele páros: az öt jegyből csak kettő páros."}),
(1, "Nulla is van a jegyek között", "Hány háromjegyű szám írható a 0, 1, 2, 3, 4 számjegyekből, ha egy jegy többször is szerepelhet?",
 100, nums([0, 1, 2, 3, 4], 3, repeat=True),
 ["Melyik helyen nem állhat akármelyik jegy?", "Háromjegyű szám nem kezdődhet 0-val.", "Az első helyre 4, a többire 5-5 lehetőség van."],
 "Százasok: 1, 2, 3 vagy 4. Tízesek és egyesek: bármelyik az 5 jegyből. <b>4 · 5 · 5 = 100</b>.", "Az 5³ = 125 a 0-val kezdődő „számokat” is tartalmazza.", "Komplementer módon: 125 jelsorból 25 kezdődik 0-val, 125 − 25 = 100.",
 {125: "A 012 nem háromjegyű szám. A 0 nem állhat az első helyen."}),
(1, "Kétszáz forint", "Hányféleképpen lehet kifizetni 200 Ft-ot 100, 50 és 20 forintos érmékkel, ha csak az számít, melyik érméből hány darabot adunk? (Nem kötelező mindegyik fajtát használni.)",
 6, pays(200, [100, 50, 20]),
 ["Rögzítsd először a legnagyobb érme darabszámát: 0, 1 vagy 2.", "A maradékot 50-esekkel és 20-asokkal kell kirakni.", "Figyelj: a maradék 20-asokkal csak akkor rakható ki, ha osztható 20-szal."],
 "<div class='tablewrap'><table><tr><th>100-as</th><th>50-es</th><th>20-as</th></tr><tr><td>2</td><td>0</td><td>0</td></tr><tr><td>1</td><td>2</td><td>0</td></tr><tr><td>1</td><td>0</td><td>5</td></tr><tr><td>0</td><td>4</td><td>0</td></tr><tr><td>0</td><td>2</td><td>5</td></tr><tr><td>0</td><td>0</td><td>10</td></tr></table></div><b>6</b> kifizetés.",
 "Próbálgatás közben a 0 darab 100-ast használó esetek maradnak ki a leggyakrabban.", "Csoportosíts az 50-esek száma szerint (0, 2 vagy 4, mert páratlan darab 50-es után nem fizethető ki a maradék): 3 + 2 + 1 = 6.",
 {}),
(1, "Lépcsőn felfelé", "Egy 5 fokos lépcsőn úgy megyünk fel, hogy minden lépéssel 1 vagy 2 fokot haladunk. Hányféle lépéssorozat lehetséges?",
 8, steps(5, [1, 2]),
 ["A sorrend számít: a 2-1-2 és a 2-2-1 más.", "Bontsd esetekre a 2 fokos lépések száma szerint.", "0, 1 vagy 2 darab kettes lépés lehet."],
 "Nincs kettes: 11111 (1 db). Egy kettes: 2111, 1211, 1121, 1112 (4 db). Két kettes: 221, 212, 122 (3 db). Összesen <b>1 + 4 + 3 = 8</b>.", "Ha csak a lépések darabszámát nézed (3 eset), a sorrendet elveszíted.", "Az utolsó lépés 1 vagy 2 fokos: a 4 fokos (5) és a 3 fokos (3) lépcső sorozatait adod össze.",
 {3: "Ez a lehetséges „összetételek” száma. A lépések sorrendje is számít."}),
(1, "Osztható 2-vel vagy 5-tel", "Az 1-től 30-ig terjedő egész számok között hány olyan van, amely osztható 2-vel vagy 5-tel?",
 18, cnt(range(1, 31), lambda v: v % 2 == 0 or v % 5 == 0),
 ["Számold meg külön a két fajtát.", "Van olyan szám, amelyet mindkétszer megszámoltál?", "A 10-zel osztható számokat egyszer le kell vonni."],
 "2-vel osztható: 15. 5-tel osztható: 6. Mindkettővel (10-zel): 3. <b>15 + 6 − 3 = 18</b>.", "Az átfedés kétszeri megszámolása: 15 + 6 = 21.", "A 15 páros számhoz vedd hozzá az 5-tel osztható páratlanokat: 5, 15, 25. Ez 15 + 3 = 18.",
 {21: "A 10, 20 és 30 mindkét csoportban benne van. Egyszer vond le őket."}),
(1, "Átlók", "Hány átlója van egy konvex 12-szögnek?",
 54, diagonals(12),
 ["Egy csúcsból hova NEM húzható átló?", "Saját magába és a két szomszédjába nem: 12 − 3 átló indul.", "Minden átlót két végpontjából is megszámoltál."],
 "Egy csúcsból 9 átló indul, ez 12 · 9 = 108. Minden átlónak két vége van: <b>108 : 2 = 54</b>.", "A felezés elmaradása (108), vagy az oldalak benne hagyása (66).", "Összes csúcspár: 12 · 11 : 2 = 66. Ebből 12 oldal: 66 − 12 = 54.",
 {108: "Minden átlót kétszer számoltál, mindkét végpontjából egyszer.", 66: "Ebben az oldalak is benne vannak. Vond le a 12 oldalt."}),
(1, "Oda-visszavágó", "Egy bajnokságban 8 csapat mindegyike mindegyikkel kétszer játszik: egyszer otthon, egyszer idegenben. Hány mérkőzés van összesen?",
 56, cnt(permutations(range(8), 2)),
 ["Az „A otthon, B vendég” és a „B otthon, A vendég” két külön meccs.", "Válaszd ki a hazai csapatot, utána a vendéget.", "8-féle hazai, mindegyikhez 7-féle vendég."],
 "Hazai csapat: 8, vendég: 7. <b>8 · 7 = 56</b>.", "Felezés ott, ahol nem kell: a két mérkőzés itt tényleg különböző.", "Egy kör 28 mérkőzés, két kör 56.",
 {28: "Ez egyetlen kör. Itt minden pár kétszer játszik.", 64: "Egy csapat nem játszhat önmagával: a vendég csak 7-féle lehet."}),
(1, "Elhagyható fogások", "Egy étteremben 3 leves, 5 főétel és 2 desszert közül lehet választani. A főétel kötelező, a leves és a desszert elhagyható. Hányféle ebéd rendelhető?",
 60, cnt(product(range(4), range(5), range(3))),
 ["A „nem kérek levest” is egy döntés.", "A levesnél hány lehetőség van valójában?", "3 + 1 lehetőség a levesre, 2 + 1 a desszertre."],
 "Leves: 3 + 1 = 4. Főétel: 5. Desszert: 2 + 1 = 3. <b>4 · 5 · 3 = 60</b>.", "Elfelejteni, hogy a „semmi” is választás.", "Négy eset összege: 5 + 3·5 + 5·2 + 3·5·2 = 5 + 15 + 10 + 30 = 60.",
 {30: "Ez a háromfogásos ebédek száma. A leves és a desszert el is maradhat.", 10: "Összeadtad a fogásokat."}),
(1, "Legalább egy ötös", "Egy piros és egy kék kockát dobunk fel. Hány olyan dobás van, amelyben legalább az egyik kockán 5-ös látható?",
 11, cnt(product(range(1, 7), repeat=2), lambda t: 5 in t),
 ["Nézd a 6×6-os táblázat egy sorát és egy oszlopát.", "A sorban 6, az oszlopban 6 mező van.", "A közös sarkot, az (5;5)-öt csak egyszer számold."],
 "Piros 5-ös: 6 dobás. Kék 5-ös: 6 dobás. Közös: (5;5). <b>6 + 6 − 1 = 11</b>.", "Az (5;5) kétszeri számolása.", "Egyetlen 5-ös sincs 5 · 5 = 25 dobásban, így 36 − 25 = 11.",
 {12: "Az (5;5) dobást kétszer számoltad.", 10: "Ez a PONTOSAN egy 5-ös esete. A „legalább egy” az (5;5)-öt is tartalmazza."}),
(1, "Szomszédok eltérnek", "Egy háromjegyű zárkód minden helyére a 0–9 számjegyek bármelyike kerülhet, de két szomszédos jegy nem lehet egyforma. Hány ilyen kód van?",
 810, cnt(product(range(10), repeat=3), lambda t: t[0] != t[1] and t[1] != t[2]),
 ["Töltsd ki a helyeket balról jobbra.", "A második helyen mit nem írhatsz?", "A harmadik helyen csak a KÖZVETLEN szomszéd tiltott."],
 "<b>10 · 9 · 9 = 810</b>. A harmadik jegy lehet ugyanaz, mint az első.", "10 · 9 · 8 = 720 minden jegyet különbözőnek követel meg.", "Az 1000 kódból hagyd el a rosszakat: első két jegy egyforma (100), utolsó kettő egyforma (100), mindhárom egyforma (10, kétszer levontuk). 1000 − 190 = 810.",
 {720: "A harmadik jegy egyezhet az elsővel, mert nem szomszédosak.", 1000: "Ez az összes kód, a tiltás nélkül."}),

(2, "Hány pólója van?", "Borinak néhány pólója és 4 nadrágja van, és éppen 28-féleképpen tud felöltözni (egy póló, egy nadrág). Hány pólója van?",
 7, only(x for x in range(1, 100) if x * 4 == 28),
 ["Jelöld a pólók számát x-szel.", "Írd fel az öltözékek számát x segítségével.", "x · 4 = 28."],
 "x · 4 = 28, tehát <b>x = 7</b>.", "A 28 − 4 = 24 összeadási modellre vallana.", "Ellenőrzés: 7 póló × 4 nadrág = 28.", {24: "Az öltözékek száma szorzat, ezért a visszafelé vezető művelet az osztás."}),
(2, "Hány csapat indult?", "Egy körmérkőzéses tornán minden csapat minden másikkal pontosan egyszer játszott, összesen 45 mérkőzést. Hány csapat indult?",
 10, only(n for n in range(1, 100) if n * (n - 1) // 2 == 45),
 ["n csapat esetén hány ellenfele van egy csapatnak?", "A mérkőzések száma n(n − 1) / 2.", "n(n − 1) = 90: két szomszédos egész szorzata."],
 "n(n − 1) / 2 = 45 &rarr; n² − n − 90 = 0 &rarr; n = 10 vagy n = −9. A csapatok száma pozitív egész, ezért <b>n = 10</b>.", "A 2-vel osztás elhagyása: n(n − 1) = 45-nek nincs egész megoldása.", "10 · 9 : 2 = 45.", {9: "9 csapatnál 36 mérkőzés lenne. Ellenőrizd az egyenletet.", -9: "A −9 megoldja az egyenletet, de a csapatok száma nem lehet negatív."}),
(2, "Két kevesebb nadrág", "Valakinek n pólója és (n − 2) nadrágja van. Összesen 48-féle öltözéket állíthat össze. Mennyi n?",
 8, only(n for n in range(3, 100) if n * (n - 2) == 48),
 ["A szorzási elv most egyenletet ad.", "n(n − 2) = 48.", "Rendezd nullára: n² − 2n − 48 = 0."],
 "n² − 2n − 48 = 0 &rarr; n = 8 vagy n = −6. Az alaphalmaz a 2-nél nagyobb egészek, ezért <b>n = 8</b>.", "A negatív gyök elfogadása.", "8 póló, 6 nadrág: 48.", {-6: "A ruhadarabok száma nem lehet negatív."}),
(2, "Melyik sokszög?", "Egy konvex sokszögnek 35 átlója van. Hány oldalú?",
 10, only(n for n in range(3, 100) if diagonals(n) == 35),
 ["Egy csúcsból n − 3 átló indul.", "Az átlók száma n(n − 3) / 2.", "n² − 3n − 70 = 0."],
 "n(n − 3) / 2 = 35 &rarr; n² − 3n − 70 = 0 &rarr; n = 10 vagy n = −7. <b>A sokszög 10 oldalú.</b>", "Az átlók és az összes csúcspár képletének keverése.", "10 · 7 : 2 = 35.", {7: "A −7 gyök abszolút értéke nem megoldás. A 7-szögnek 14 átlója van."}),
(2, "Kevés menü", "Egy büfében n-féle leves és (n + 3)-féle főétel van (n pozitív egész). Hány különböző n érték esetén lesz a leves–főétel menük száma 40-nél kevesebb?",
 4, cnt(range(1, 100), lambda n: n * (n + 3) < 40),
 ["A menük száma n(n + 3).", "Próbáld ki sorban: n = 1, 2, 3, …", "A kérdés nem az, hogy melyik a legnagyobb n, hanem hogy hány ilyen n van."],
 "n = 1: 4; n = 2: 10; n = 3: 18; n = 4: 28; n = 5: 40. A 40 már nem kisebb 40-nél. A megfelelő értékek 1, 2, 3, 4: <b>4 darab</b>.", "A határeset (n = 5) beszámítása.", "n(n + 3) növekvő, ezért elég az első rossz értéket megtalálni.", {5: "n = 5 esetén pontosan 40 menü van, ez nem kevesebb 40-nél.", 0: "Olvasd újra: az n értékek számát kérdezzük."}),
(2, "Páros sok koccintás", "Egy társaság létszáma n, ahol n ∈ {2; 3; …; 12}. Mindenki mindenkivel egyszer koccint. Hány ilyen n esetén lesz a koccintások száma páros?",
 5, cnt(range(2, 13), lambda n: (n * (n - 1) // 2) % 2 == 0),
 ["A koccintások száma n(n − 1) / 2.", "Írd fel a sorozatot n = 2-től: 1, 3, 6, …", "Minden lépésben az addigi létszámmal nő."],
 "n = 2…12 esetén: 1, 3, <b>6</b>, <b>10</b>, 15, 21, <b>28</b>, <b>36</b>, 45, 55, <b>66</b>. Páros: n = 4, 5, 8, 9, 12, azaz <b>5</b> érték.", "Azt gondolni, hogy páros létszámnál a koccintások száma is páros.", "n(n − 1) / 2 pontosan akkor páros, ha n vagy n − 1 osztható 4-gyel.", {}),

(3, "Körbe festett négy mező", "Egy kör alakú táblát 4 cikkre osztottunk. Mindegyik cikket 4 szín egyikével festjük úgy, hogy a szomszédos cikkek színe eltérjen. A tábla rögzített (nem forgatható). Hányféle festés van?",
 84, cnt(product(range(4), repeat=4), lambda t: all(t[i] != t[(i + 1) % 4] for i in range(4))),
 ["A 4. cikk az 1. cikkel is szomszédos, ezért az egyszerű szorzás elakad.", "Két eset: az 1. és a 3. cikk azonos színű, vagy különböző.", "Azonos esetben a 2. és 4. cikk 3-3, különböző esetben 2-2 színt kaphat."],
 "1. és 3. azonos: 4 (közös szín) · 3 · 3 = 36. 1. és 3. különböző: 4 · 3 (a két szín) · 2 · 2 = 48. Összesen <b>36 + 48 = 84</b>.", "4 · 3 · 3 · 3 = 108: a 4. és az 1. cikk szomszédsága kimaradt.", "A 108 „sávos” festésből vond le azokat, ahol a 4. és az 1. egyforma: ezek száma a 3 cikkes körfestés, 24. 108 − 24 = 84.",
 {108: "A 4. cikk az 1. cikkel is szomszédos. Ezt a feltételt kihagytad."}),
(3, "Hármasával is léphetsz", "Egy 5 fokos lépcsőn minden lépéssel 1, 2 vagy 3 fokot haladunk. Hányféle lépéssorozat lehetséges?",
 13, steps(5, [1, 2, 3]),
 ["Gondolkodj az utolsó lépésen.", "Az 5. fokra a 4., a 3. vagy a 2. fokról érkezhetsz.", "Számold ki sorban: 1, 2, 3, 4, 5 fok."],
 "1 fok: 1; 2 fok: 2; 3 fok: 4; 4 fok: 1 + 2 + 4 = 7; 5 fok: 2 + 4 + 7 = <b>13</b>.", "Csak a lépéshosszak összetételét számolni, a sorrendet nem.", "Összetételek szerint: 11111 (1), 2111 (4), 221 (3), 311 (3), 32 (2): 13.", {}),
(3, "Tíz gombóc", "Háromféle fagylaltból 10 gombócot kérünk egy tálba úgy, hogy mindegyik ízből legalább 2 legyen. Csak az számít, melyik ízből hány gombóc van. Hányféle tál lehetséges?",
 15, cnt(product(range(2, 11), repeat=3), lambda t: sum(t) == 10),
 ["Először tedd a tálba a kötelező 2-2 gombócot.", "4 gombóc sorsa maradt nyitva.", "Rögzítsd, hány kerül a 4-ből az első ízre, és számold a maradék elosztásait."],
 "A kötelező 6 után 4 gombóc marad 3 ízre. Az első íz 4, 3, 2, 1 vagy 0 darabot kap, a maradék 1, 2, 3, 4, 5-féleképpen oszlik meg: <b>1 + 2 + 3 + 4 + 5 = 15</b>.", "3⁴ = 81: a gombócok sorrendjét is megkülönbözteti.", "Típusok szerint: (4;0;0) 3 db, (3;1;0) 6 db, (2;2;0) 3 db, (2;1;1) 3 db.", {81: "A gombócok a tálban nincsenek sorba rakva, csak az ízek darabszáma számít."}),
(3, "A jegyek összege 5", "Hány olyan háromjegyű szám van, amelyben a számjegyek összege 5?",
 15, cnt(range(100, 1000), lambda v: sum(map(int, str(v))) == 5),
 ["Rögzítsd a százasok helyén álló jegyet.", "Ha az első jegy a, a másik kettő összege 5 − a.", "Két jegy összege s: s + 1 lehetőség."],
 "Az első jegy 1, 2, 3, 4, 5; a másik kettő összege 4, 3, 2, 1, 0, ami 5, 4, 3, 2, 1-féle: <b>5 + 4 + 3 + 2 + 1 = 15</b>.", "A 0-val kezdődő hármasok (pl. 014) beszámítása: 21.", "Sorold fel az első néhányat: 104, 113, 122, 131, 140, majd 203, 212, …", {21: "A 0 nem állhat a százasok helyén."}),
(3, "Van benne hetes", "Az 1-től 99-ig terjedő egész számok közül hányban szerepel legalább egy 7-es számjegy?",
 19, cnt(range(1, 100), lambda v: "7" in str(v)),
 ["Számold külön az egyesek és a tízesek helyén álló 7-est.", "Egyesek: 7, 17, …, 97. Tízesek: 70, 71, …, 79.", "Van egy szám, amely mindkét listán rajta van."],
 "Egyesek helyén 7: 10 szám. Tízesek helyén 7: 10 szám. A 77 közös: <b>10 + 10 − 1 = 19</b>.", "A 77 kétszeri számolása.", "7-es nélkül két helyre 9 · 9 = 81 jelsor, ebből a 00 nem 1 és 99 közötti, marad 80. 99 − 80 = 19.", {20: "A 77 mindkét csoportban benne van."}),
(3, "Három nyert szettig", "Egy teniszmérkőzés addig tart, amíg az egyik játékos 3 szettet meg nem nyer. Hányféle lehet a szettgyőztesek sorozata?",
 20, match(3),
 ["A fa ágai nem egyforma hosszúak, ezért nem lehet egyszerűen szorozni.", "A mérkőzés 3, 4 vagy 5 szettes lehet.", "Az utolsó szettet mindig a győztes nyeri."],
 "Ha A nyer: 3 szett: AAA (1). 4 szett: az első háromból egyet B nyer (3). 5 szett: az első négyből kettőt B nyer (6). Ez 10, B győzelmével együtt <b>20</b>.", "2⁵ = 32: a már eldőlt mérkőzést is tovább játszatja.", "Rajzold meg a fát, és számold meg a leveleit.", {32: "A mérkőzés véget ér, amint valaki 3 szettet nyert.", 10: "Ez csak az egyik játékos győzelmeit tartalmazza."}),
]
for p in P:
    assert p[3] == p[4], (p[1], p[3], p[4])
    assert len(p[5]) == 3
    assert p[3] not in p[9], (p[1], "a jó válasz a hibás válaszok között")

# Tudáspróba: (készség, kérdés, [válaszok] vagy None, jó index / szám, [visszajelzés válaszonként] vagy magyarázat)
SKILLS = ["Felsorolás", "Táblázat, felezés", "Fadiagram", "Szorzási elv", "Összeadási elv"]
Q = [
(3, "Mikor szorozhatjuk össze két egymás utáni döntés lehetőségeit?",
 ["Mindig, ha két döntés van.", "Ha az első döntés minden kimenetele után ugyanannyi folytatás van.", "Ha a két döntésnek ugyanannyi kimenetele van.", "Ha a két eset kizárja egymást."], 1,
 ["Nem mindig: a fadiagram ágai eltérő számú folytatást is adhatnak.", "Pontosan ez a feltétel. A folytatások személye eltérhet, a számuk nem.", "Nem kell, hogy egyforma sokan legyenek: 3 póló és 5 nadrág is szorozható.", "Az egymást kizáró esetek darabszámát összeadjuk, nem szorozzuk."]),
(3, "4 sapka és 3 sál közül egyet-egyet választunk. Hányféle összeállítás van?", None, 12, "4 · 3 = 12: minden sapkához mindhárom sál társítható."),
(1, "Egy piros és egy kék kockával dobva hányféleképpen lehet 5 az összeg?",
 ["2", "4", "5", "1"], 1,
 ["Csak a számpárokat számoltad: (1;4) és (2;3). A színek felcserélése új dobás.", "(1;4), (2;3), (3;2), (4;1).", "Nézd meg a táblázatban: a (0;5) dobás nem létezik.", "Négy különböző dobás is 5-öt ad."]),
(1, "Heten vannak, mindenki mindenkivel egyszer kezet fog. Hány kézfogás történik?", None, 21, "Mindenki 6 kezet fog meg, 7 · 6 = 42, és minden kézfogás két emberé: 21."),
(4, "A 0, 1, 2 jegyek mindegyikét egyszer használva hány háromjegyű szám írható fel?",
 ["6", "4", "3", "27"], 1,
 ["A 012 és a 021 nem háromjegyű szám.", "102, 120, 201, 210.", "Kimaradt valamelyik: írd fel mindkét kezdőjegy számait.", "A jegyek itt nem ismétlődhetnek."]),
(4, "1-től 20-ig hány egész szám osztható 2-vel vagy 3-mal?",
 ["16", "13", "10", "3"], 1,
 ["10 + 6 = 16, de a 6, 12, 18 kétszer szerepel.", "10 + 6 − 3 = 13.", "Ez csak a páros számok száma.", "Ez a mindkettővel (6-tal) osztható számok száma."]),
(2, "Egy mérkőzést két nyert játékig játszanak. Hányféle lehet a győztesek sorozata?",
 ["8", "6", "4", "3"], 1,
 ["2 · 2 · 2 = 8 a már eldőlt mérkőzést is folytatja.", "AA, ABA, ABB, BAA, BAB, BB.", "Kimaradtak ágak: rajzold végig a fát.", "A játékok sorrendje is számít."]),
(3, "2-féle leves (el is hagyható) és 4-féle főétel (kötelező) közül hányféle ebéd állítható össze?", None, 12, "A levesre 2 + 1 = 3 döntés van: 3 · 4 = 12."),
(0, "Pénzt fizetünk ki, és csak az érmék darabszáma számít. Melyik két felsorolás jelenti ugyanazt az esetet?",
 ["50 + 20 + 20 + 10 és 20 + 50 + 10 + 20", "50 + 50 és 50 + 20 + 20 + 10", "20 + 20 + 10 és 20 + 10 + 10 + 10", "Egyik sem: minden leírás külön eset."], 0,
 ["Ugyanazokból az érmékből ugyanannyi van bennük.", "Más érmékből állnak, ezért két külön eset.", "Az összegük egyezik, az érmék darabszáma nem.", "Ha a sorrend nem számít, az átrendezés nem ad új esetet."]),
(1, "Hány átlója van egy konvex 9-szögnek?", None, 27, "9 · 6 : 2 = 27."),
(1, "Néhány diák mindegyike küld egy-egy képeslapot az összes többinek. Összesen 72 lap megy el. Hány diák van?", None, 9, "n(n − 1) = 72, tehát n = 9. Itt nem kell felezni: A lapja B-nek és B lapja A-nak két külön lap."),
(2, "200 Ft-ot dobunk egy automatába 100 és 50 forintosokkal. Hányféle bedobási sorrend lehetséges?", None, 5, "100-100; 100-50-50; 50-100-50; 50-50-100; 50-50-50-50. Ez 5."),
]
assert Q[1][3] == cnt(product(range(4), range(3)))
assert Q[3][3] == cnt(combinations(range(7), 2))
assert Q[7][3] == cnt(product(range(3), range(4)))
assert Q[9][3] == diagonals(9)
assert cnt(permutations(range(9), 2)) == 72 and Q[10][3] == 9
assert Q[11][3] == steps(4, [1, 2])
assert cnt(product(range(1, 7), repeat=2), lambda t: sum(t) == 5) == 4
assert nums([0, 1, 2], 3) == 4 and match(2) == 6
assert cnt(range(1, 21), lambda v: v % 2 == 0 or v % 3 == 0) == 13

# Hibakereső: (cím, feladat, [sorok], hibás sor indexe, magyarázat, helyes megoldás)
B = [
("A menü", "3 leves és 4 főétel közül egy-egy. Hány menü van?",
 ["Először levest választok, erre 3 lehetőségem van.", "Utána főételt, erre 4 lehetőségem van.", "A két döntést együtt 3 + 4 = 7-féleképpen hozhatom meg."], 2,
 "A két döntés egymás után történik, és mindkettő megvalósul: minden leveshez mind a 4 főétel tartozhat.", "3 · 4 = 12 menü."),
("A két kocka", "Egy piros és egy kék kockánál hányféle dobás ad 7-et?",
 ["A 7 így bontható fel: 1 + 6, 2 + 5, 3 + 4.", "A kockák sorrendje mindegy, mert az összeg ugyanaz.", "Tehát 3 ilyen dobás van."], 1,
 "Az összeg valóban ugyanaz, a DOBÁS viszont más: a piros 1 – kék 6 és a piros 6 – kék 1 két különböző eredmény.", "6 dobás: a 36 egyformán valószínű eset közül 6."),
("Vagy az egyik, vagy a másik", "1-től 49-ig hány szám osztható 2-vel vagy 3-mal?",
 ["2-vel osztható 24 szám.", "3-mal osztható 16 szám.", "„Vagy” van a kérdésben, ezért összeadok: 24 + 16 = 40."], 2,
 "Összeadni csak egymást kizáró eseteket szabad. A 6-tal osztható 8 számot kétszer számoltuk.", "24 + 16 − 8 = 32."),
("A körbe festett tábla", "Egy 4 cikkre osztott kört 3 színnel festünk úgy, hogy a szomszédok eltérjenek.",
 ["Az 1. cikk 3-féle lehet.", "A 2. cikk nem lehet olyan, mint az 1.: 2 lehetőség.", "A 3. cikk nem lehet olyan, mint a 2.: 2 lehetőség.", "A 4. cikk nem lehet olyan, mint a 3.: 2 lehetőség, összesen 3 · 2 · 2 · 2 = 24."], 3,
 "A 4. cikk az 1. cikkel is szomszédos. Hogy hány színe marad, az attól függ, egyforma-e az 1. és a 3. cikk, ezért esetekre kell bontani.", "1. = 3.: 3 · 2 · 2 = 12; 1. ≠ 3.: 3 · 2 · 1 · 1 = 6; összesen 18."),
("Háromjegyű számok", "A 0, 1, 2, 3 jegyekből ismétlés nélkül hány háromjegyű szám írható?",
 ["Az első helyre a 4 jegy bármelyike kerülhet.", "A második helyre 3 jegy marad.", "A harmadik helyre 2, így 4 · 3 · 2 = 24."], 0,
 "Háromjegyű szám nem kezdődhet 0-val, az első helyre csak 3 jegy jó.", "3 · 3 · 2 = 18."),
("A mérkőzés", "Két nyert játékig tart. Hányféle lehet a lefolyása?",
 ["Minden játékot A vagy B nyer.", "Legfeljebb 3 játék lehet.", "Ezért a lefolyások száma 2 · 2 · 2 = 8."], 2,
 "Ha valaki már kétszer nyert, nincs harmadik játék. A fa ágai nem egyforma hosszúak.", "AA, ABA, ABB, BAA, BAB, BB: 6 lefolyás."),
("A kézfogások", "10 ember mindegyike mindegyikkel egyszer kezet fog.",
 ["Egy ember 9 másikkal fog kezet.", "Ez 10 emberre 10 · 9 = 90.", "Tehát 90 kézfogás történik."], 2,
 "A 90 a „kézfogás-részvételek” száma. Minden kézfogásban két ember vesz részt.", "90 : 2 = 45."),
]
assert cnt(product(range(1, 7), repeat=2), lambda t: sum(t) == 7) == 6
assert cnt(range(1, 50), lambda v: v % 2 == 0 or v % 3 == 0) == 32
assert cnt(product(range(3), repeat=4), lambda t: all(t[i] != t[(i + 1) % 4] for i in range(4))) == 18
assert nums([0, 1, 2, 3], 3) == 18 and cnt(combinations(range(10), 2)) == 45

# A mintapéldák és laborok számai
assert pays(100, [50, 20, 10]) == 10
assert cnt(product(range(3), range(4), range(3))) == 36
assert 3 * 4 + 2 * 5 == 22 and cnt(permutations(range(22), 2)) == 462
assert nums([1, 2, 3, 4], 3, cond=lambda v: v % 2 == 1) == 12
assert nums([0, 1, 2, 3], 3, cond=lambda v: v % 2 == 0) == 10
assert steps(6, [1, 2]) == 13
assert cnt(product(range(3, 16), repeat=4), lambda t: sum(t) == 15) == 20
assert cnt(product("PSZ", repeat=3), lambda t: len(set(t)) >= 2) == 24
assert cnt(product(range(1, 7), repeat=2), lambda t: abs(t[0] - t[1]) >= 4) == 6
assert cnt(range(1, 50), lambda v: v % 2 == 0 and v % 3 != 0) == 16
assert diagonals(11) == 44 and match(2) == 6
assert cnt(product(range(1, 10), repeat=3), lambda t: t[1] != t[2]) == 648
assert cnt(range(1, 61), lambda v: v % 2 == 0 or v % 3 == 0 or v % 5 == 0) == 44
