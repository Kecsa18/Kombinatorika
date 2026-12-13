# -*- coding: utf-8 -*-
"""8. modul: vegyes gyűjtemény és összetett feladatok."""
from itertools import permutations, product, combinations
import lib
from lib import C, F, V, cnt, only, words, ndistinct, arr, adj, ask, card, note

assert C(16, 2) == 120

def seq(vals, n):
    return product(vals, repeat=n)

P = [
 (0, "Filmmaraton", "5 különböző filmet nézünk meg egymás után. Hányféle sorrendben?", 120, cnt(permutations(range(5))), "Minden film sorra kerül.|5 · 4 · 3 · 2 · 1|5!", "5! = <b>120</b>.", "", "", {25: "Sorba rendezésnél a lehetőségek száma egyesével csökken."}),
 (0, "Számkártyák ismétléssel", "Hány háromjegyű szám írható fel az 1–6 számjegyekből, ha egy jegy többször is szerepelhet?", 216, cnt(seq(range(6), 3)), "Három hely.|Mindegyikre 6 jegy.|6³", "6³ = <b>216</b>.", "", "", {18: "Nem 3 · 6: a helyek lehetőségeit szorozni kell.", 120: "Ez ismétlés nélkül lenne."}),
 (0, "Számkártyák ismétlés nélkül", "Hány háromjegyű szám írható fel az 1–6 számjegyekből, ha minden jegy legfeljebb egyszer szerepel?", 120, V(6, 3), "Három hely.|6, majd 5, majd 4.|szorzás", "6 · 5 · 4 = <b>120</b>.", "", "", {216: "A jegyek nem ismétlődhetnek.", 20: "A sorrend más számot ad."}),
 (0, "Két felelős", "9 tanulóból 2 hetest választunk (egyenrangúak). Hányféleképpen?", 36, C(9, 2), "Sorrend nem számít.|„9 alatt a 2”|9 · 8 / 2", "<b>36</b>.", "", "", {72: "A két hetes egyenrangú."}),
 (0, "Fagyi kehelyben", "8 ízből 2 különbözőt kérünk kehelybe. Hányféle kelyhet kaphatunk?", 28, C(8, 2), "A kehelyben nincs sorrend.|„8 alatt a 2”|8 · 7 / 2", "<b>28</b>.", "", "", {56: "A kehelyben mindegy, melyik került be előbb."}),
 (0, "Fagyi tölcsérben", "8 ízből 2 különbözőt kérünk tölcsérbe: az is számít, melyik van alul. Hányféle tölcsér lehet?", 56, V(8, 2), "Alsó és felső gombóc.|8 · 7|A sorrend számít.", "8 · 7 = <b>56</b>.", "", "", {28: "Itt számít a sorrend.", 64: "A két íz különböző."}),
 (0, "Jelzések", "Pontból és vonásból hány 3 jel hosszú jelzés készíthető?", 8, cnt(seq(".-", 3)), "Minden helyre 2 jel.|2 · 2 · 2|2³", "2³ = <b>8</b>.", "", "", {6: "2 · 3 helyett 2³."}),
 (0, "Azonosító", "Egy azonosító 2 betűből (A, B, C vagy D, ismétlődhet) és 1 számjegyből áll, ebben a sorrendben. Hányféle lehet?", 160, cnt(product("ABCD", "ABCD", range(10))), "Három hely.|4 · 4 · 10|A számjegy lehet 0 is.", "4 · 4 · 10 = <b>160</b>.", "", "", {120: "A betűk ismétlődhetnek.", 144: "A számjegyek száma 10."}),
 (0, "Családi fotó", "6 ember áll egy sorban a fényképhez. Hányféleképpen?", 720, F(6), "Sorba rendezés.|6!|6 · 120", "6! = <b>720</b>.", "", "", {36: "Nem 6 · 6."}),
 (0, "Ötszöri dobás", "Egy érmét 5-ször dobunk fel. Hányféle fej–írás sorozat jöhet ki?", 32, cnt(seq("FI", 5)), "Minden dobás 2-féle.|5 dobás.|2⁵", "2⁵ = <b>32</b>.", "", "", {25: "2⁵, nem 5².", 10: "2⁵, nem 2 · 5."}),
 (1, "Fiúk, lányok együtt", "5 fiú és 4 lány úgy áll sorba, hogy a fiúk egymás mellett vannak, és a lányok is. Hány sorrend?", 5760, 2 * F(5) * F(4), "Két blokk.|A blokkok sorrendje: 2.|A blokkokon belül 5! és 4!.", "2 · 5! · 4! = <b>5760</b>.", "A blokkok sorrendjének elhagyása (2880).", "", {2880: "A két blokk kétféle sorrendben állhat.", 362880: "Ez a feltétel nélküli 9!."}),
 (1, "Váltakozva", "4 fiú és 4 lány váltakozva ül egy 8 fős padon. Hányféleképpen?", 1152, arr(8, lambda t: all((t[i] < 4) != (t[i + 1] < 4) for i in range(7))), "Fiú vagy lány kezd: 2.|A fiúk 4!, a lányok 4!.|2 · 24 · 24", "2 · 4! · 4! = <b>1152</b>.", "Csak a fiúval kezdődő eset (576).", "", {576: "Lány is kezdheti a sort."}),
 (1, "PARIPA", "Hány „szó” rakható ki a PARIPA betűiből?", 180, ndistinct("PARIPA"), "6 betű: 2 P, 2 A, R, I.|6! / (2! · 2!)|720 / 4", "720 / 4 = <b>180</b>.", "", "", {720: "Az egyforma betűk cseréje nem ad új szót.", 360: "Két pár egyforma betű van."}),
 (1, "Pontosan egy hetes", "Hány négyjegyű számban szerepel pontosan egy 7-es?", 2673, cnt(range(1000, 10000), lambda v: str(v).count("7") == 1), "Esetek: az első jegy 7, vagy nem az.|Első 7: 9³ = 729.|Különben: 8 · 3 · 9².", "729 + 1944 = <b>2673</b>.", "A 0-val kezdődő számok beszámítása.", "", {2916: "A 4 · 9³ a 0-val kezdődőket is számolja."}),
 (1, "Két piros lap", "A 32 lapos magyar kártyából (8 piros) 2 lapot húzunk. Hány húzásban lesz mindkettő piros?", 28, C(8, 2), "A 8 piros közül 2.|„8 alatt a 2”|Sorrend nem számít.", "<b>28</b>.", "", "", {56: "A sorrend nem számít."}),
 (1, "Pontosan egy ász", "A 32 lapos kártyából (4 ász) 3 lapot húzunk. Hány húzásban van pontosan egy ász?", 1512, 4 * C(28, 2), "1 ász ÉS 2 nem ász.|4 · „28 alatt a 2”|4 · 378", "4 · 378 = <b>1512</b>.", "A másik két lapot 31 közül választani.", "", {1860: "A másik két lap nem lehet ász."}),
 (1, "Anna biztosan", "10 diákból 4 fős csapatot választunk, Anna biztosan tagja. Hányféle csapat?", 84, cnt(combinations(range(10), 4), lambda t: 0 in t), "Anna helye adott.|9 diákból még 3.|„9 alatt a 3”", "<b>84</b>.", "", "", {210: "Ez Anna nélkül is számol.", 120: "Már csak 3 helyet kell betölteni 9 diákból."}),
 (1, "Nem együtt", "10 diákból 4 fős csapatot választunk úgy, hogy Anna és Bea nem lehet egyszerre benne. Hányféle?", 182, cnt(combinations(range(10), 4), lambda t: not (0 in t and 1 in t)), "Komplementer.|Mindketten benne: „8 alatt a 2”.|210 − 28", "210 − 28 = <b>182</b>.", "Mindkettőt kizárni (70).", "0, 1 vagy 2 közülük: 70 + 56 + 56 = 182.", {70: "Az egyikük még benne lehet."}),
 (1, "Könyvespolc nyelvenként", "4 magyar és 3 angol könyvet (mind különböző) rakunk polcra úgy, hogy az azonos nyelvűek egymás mellett legyenek. Hányféleképpen?", 288, 2 * F(4) * F(3), "Két blokk.|2 · 4! · 3!|2 · 24 · 6", "<b>288</b>.", "", "", {144: "A blokkok is felcserélhetők."}),
 (1, "Páros az öt jegyből", "Az 1, 2, 3, 4, 5 jegyekből (mindegyik legfeljebb egyszer) hány négyjegyű páros szám írható fel?", 48, cnt(permutations("12345", 4), lambda t: t[3] in "24"), "Előbb az utolsó jegy.|2 lehetőség.|2 · 4 · 3 · 2", "<b>48</b>.", "", "", {120: "Csak a párosak kellenek."}),
 (1, "Öttel osztható", "Hány háromjegyű szám osztható 5-tel?", 180, cnt(range(100, 1000), lambda v: v % 5 == 0), "Utolsó jegy 0 vagy 5.|Első: 9, középső: 10.|9 · 10 · 2", "<b>180</b>.", "", "", {200: "Az első jegy nem lehet 0.", 90: "Az utolsó jegy kétféle."}),
 (1, "Jegyösszeg három", "Hány olyan háromjegyű szám van, amelyben a jegyek összege 3?", 6, cnt(range(100, 1000), lambda v: sum(map(int, str(v))) == 3), "Sorold fel az első jegy szerint.|1: 102, 111, 120.|2: 201, 210; 3: 300.", "3 + 2 + 1 = <b>6</b>.", "A 0 jegyet tartalmazó számok kihagyása.", "", {10: "A 0-val kezdődők nem háromjegyűek."}),
 (1, "Két jelölés", "Egy 3×3-as táblázat két mezőjébe egy-egy egyforma korongot teszünk. Hányféleképpen?", 36, C(9, 2), "9 mező közül 2.|Egyforma korongok.|„9 alatt a 2”", "<b>36</b>.", "", "", {72: "Egyforma korongoknál nincs sorrend.", 81: "Egy mezőbe egy korong kerül."}),
 (1, "Szállás", "4 barát 3 házba költözik be, bármelyik ház üresen is maradhat, és egy házban többen is lakhatnak. Hányféleképpen?", 81, cnt(seq(range(3), 4)), "Ki választ? A barátok!|Mindegyik 3-féleképpen.|3⁴", "3⁴ = <b>81</b>.", "4³ = 64: fordítva gondolkodni.", "", {64: "Minden barát választ házat, nem a ház barátot.", 12: "Szorzat, nem 4 · 3."}),
 (2, "Faktoriális visszafelé", "Néhány ember 5040-féleképpen állhat sorba. Hányan vannak?", 7, only(n for n in range(1, 20) if F(n) == 5040), "n! = 5040|Szorozd össze sorban: 1, 2, 6, …|5040 = 7 · 720", "7! = 5040, tehát <b>7</b>.", "", "", {}),
 (2, "Kettő hatványa", "Egy érmesorozatnak 512 lehetséges kimenetele van. Hány dobásból áll?", 9, only(n for n in range(1, 30) if 2 ** n == 512), "2ⁿ = 512|2⁵ = 32, 2⁸ = 256|2⁹", "2⁹ = 512: <b>9</b> dobás.", "", "", {256: "A dobások számát kérdezzük."}),
 (2, "Egy új ember", "Ha egy sorban állókhoz még egy ember csatlakozik, a lehetséges sorrendek száma a 6-szorosára nő. Hányan voltak eredetileg?", 5, only(n for n in range(1, 30) if F(n + 1) == 6 * F(n)), "(n + 1)! = 6 · n!|Egyszerűsíts n!-sal.|n + 1 = 6", "n + 1 = 6 → <b>n = 5</b>.", "", "", {6: "Ennyien lettek."}),
 (2, "Egy és kettő együtt", "Oldd meg: „n alatt a 2” + n = 55. n = ?", 10, only(n for n in range(2, 60) if C(n, 2) + n == 55), "n(n − 1)/2 + n = 55|n(n + 1) = 110|10 · 11", "<b>n = 10</b>.", "", "", {11: "Ez n + 1."}),
 (2, "Kétjegyű kódok", "n különböző jelből (ismétlődhetnek) 144 darab 2 jel hosszú kód készíthető. Mennyi n?", 12, only(n for n in range(1, 50) if n * n == 144), "n² = 144|n pozitív egész|√144", "<b>n = 12</b>.", "A −12 elfogadása.", "", {-12: "A jelek száma nem lehet negatív.", 72: "n², nem 2n."}),
 (2, "Tisztségek", "Egy klubban az elnököt és a helyettest 380-féleképpen lehet megválasztani. Hány tagú a klub?", 20, only(n for n in range(2, 60) if n * (n - 1) == 380), "n(n − 1) = 380|n² − n − 380 = 0|20 · 19", "<b>n = 20</b>.", "A 2-vel osztás téves alkalmazása.", "", {19: "Ő a kisebbik tényező."}),
 (2, "Még egy vendég", "Egy társaságban mindenki mindenkivel koccint. Ha eggyel többen lennének, 9-cel több koccintás lenne. Hányan vannak?", 9, only(n for n in range(1, 60) if C(n + 1, 2) - C(n, 2) == 9), "Az új vendég mindenkivel koccint.|„n+1 alatt a 2” − „n alatt a 2” = n|n = ?", "Az új vendég pontosan n koccintást ad hozzá: <b>n = 9</b>.", "", "(10 · 9)/2 − (9 · 8)/2 = 45 − 36 = 9.", {10: "Ennyien lennének."}),
 (2, "Hány elemet?", "10 könyvből néhányat viszünk el (sorrend nem számít), és ez 45-féleképpen tehető meg. 5-nél kevesebbet viszünk. Hányat?", 2, only(k for k in range(0, 5) if C(10, k) == 45), "„10 alatt a k” = 45|Próbáld k = 1, 2, …|10 · 9 / 2", "„10 alatt a 2” = 45: <b>2</b> könyvet.", "A 8-at is elfogadni, pedig k &lt; 5.", "", {8: "A feltétel: 5-nél kevesebb."}),
 (3, "Növekvő jegyek", "Hány háromjegyű szám jegyei állnak balról jobbra szigorúan növekvő sorrendben?", 84, cnt(range(100, 1000), lambda v: str(v)[0] < str(v)[1] < str(v)[2]), "A 0 nem szerepelhet.|3 különböző jegy 1–9-ből.|Egy halmazt csak egyféleképpen írhatsz növekvőn.", "„9 alatt a 3” = <b>84</b>.", "A 0-t is választani (120).", "", {120: "A 0 csak elöl állhatna.", 504: "A sorrendet a feltétel rögzíti."}),
 (3, "Csökkenő jegyek", "Hány háromjegyű szám jegyei állnak szigorúan csökkenő sorrendben?", 120, cnt(range(100, 1000), lambda v: str(v)[0] > str(v)[1] > str(v)[2]), "Itt a 0 is szerepelhet (a végén).|10 jegyből 3.|„10 alatt a 3”", "„10 alatt a 3” = <b>120</b>.", "A 0 kihagyása.", "", {84: "A 0 az utolsó helyen megengedett."}),
 (3, "Három pár", "6 teniszező három párba rendeződik (a párok sorrendje nem számít). Hányféleképpen?", 15, len({frozenset(frozenset(p[i:i + 2]) for i in (0, 2, 4)) for p in permutations(range(6))}), "Az első játékos 5 párt választhat.|A következő szabad játékos 3-at.|5 · 3 · 1", "5 · 3 = <b>15</b>.", "„6 alatt a 2” · „4 alatt a 2” = 90: a párok sorrendje is számítana.", "90 / 3! = 15.", {90: "A párok nincsenek megszámozva: osztani kell 3!-sal."}),
 (3, "Két csapat", "6 gyereket két 3 fős csapatba osztunk; a csapatoknak nincs nevük. Hányféleképpen?", 10, C(6, 3) // 2, "Válaszd ki az egyik csapatot.|A másik adódik.|Minden felosztást kétszer számoltál.", "20 / 2 = <b>10</b>.", "20: a két csapat felcserélése nem új felosztás.", "Anna csapattársai: „5 alatt a 2” = 10.", {20: "A csapatoknak nincs nevük."}),
 (3, "Összekevert levelek", "4 levelet 4 címzett borítékjába teszünk. Hányféleképpen lehet, hogy egyik sem kerül a helyére?", 9, cnt(permutations(range(4)), lambda t: all(t[i] != i for i in range(4))), "Összes: 24; sorold fel rendszerezve.|Az 1. levél 3 rossz helyre mehet.|Mindegyik esetben 3 jó folytatás van.", "3 · 3 = <b>9</b>.", "24 − 1 = 23: ez a „nem mind jó helyen”.", "", {23: "„Egyik sem” nem ugyanaz, mint „nem mindegyik”.", 81: "A borítékokba egy-egy levél kerül."}),
 (3, "Sem kettő, sem három", "Az 1–99 egész számok közül hány nem osztható sem 2-vel, sem 3-mal?", 33, cnt(range(1, 100), lambda v: v % 2 and v % 3), "Komplementer és szita.|2-vel 49, 3-mal 33, 6-tal 16 osztható.|99 − (49 + 33 − 16)", "99 − 66 = <b>33</b>.", "A közös részt kétszer levonni (17).", "", {17: "A 6 többszöröseit egyszer vissza kell adni."}),
 (3, "Békés bástyák", "Egy 4×4-es táblára 2 egyforma bástyát teszünk úgy, hogy ne üssék egymást (se sorban, se oszlopban ne legyenek együtt). Hányféleképpen?", 72, cnt(combinations(product(range(4), repeat=2), 2), lambda p: p[0][0] != p[1][0] and p[0][1] != p[1][1]), "Az első 16 helyre.|A második 9 helyre.|Egyforma bástyák: oszd 2-vel.", "16 · 9 / 2 = <b>72</b>.", "144: az egyforma bástyák felcserélése.", "120 − 4 · 6 − 4 · 6 = 72.", {144: "A két bástya egyforma."}),
 (3, "Lámpasor", "5 lámpa mindegyike égve vagy kikapcsolva lehet. Hány állapotban ég legalább kettő?", 26, cnt(seq((0, 1), 5), lambda t: sum(t) >= 2), "Összes: 2⁵.|Rossz: 0 vagy 1 ég.|32 − 1 − 5", "32 − 6 = <b>26</b>.", "Csak a csupa sötét levonása.", "10 + 10 + 5 + 1 = 26.", {31: "Az egy lámpás állapotok sem jók."}),
]

# ---------- összetett, érettségi II. részes jellegű ----------
def task(title, intro, parts):
    body = "<p>%s</p>" % intro
    for q, ans, why in parts:
        body += ask(q, ans, why)
    return card(title, body, "Több részes")

def A(n):
    return len(list(permutations(range(n))))

T = [
 ("Futóverseny", "Egy döntőben 8 futó indul, holtverseny nincs. Kati az egyikük.", [
    ("a) Hányféle befutási sorrend lehetséges?", F(8), "8! = 40 320."),
    ("b) Hányféle lehet a dobogó (arany, ezüst, bronz)?", cnt(permutations(range(8), 3)), "8 · 7 · 6 = 336."),
    ("c) Az első három továbbjut. Hányféle lehet a továbbjutók csoportja?", cnt(combinations(range(8), 3)), "Sorrend nélkül: „8 alatt a 3” = 56."),
    ("d) Hány dobogósorrendben szerepel Kati?", cnt(permutations(range(8), 3), lambda t: 0 in t), "3 helyre kerülhet, a többi két helyre 7 · 6: 3 · 42 = 126. A 126/336 = 3/8 a valószínűség.")]),
 ("Pizzéria", "Egy pizzériában 6 különböző feltét közül lehet választani; egy feltét legfeljebb egyszer kérhető.", [
    ("a) Hányféle pontosan 2 feltétes pizza kérhető?", C(6, 2), "„6 alatt a 2” = 15."),
    ("b) Hányféle pizza kérhető, ha akárhány feltét (0 is) lehet?", 2 ** 6, "Minden feltétről igen/nem: 2⁶ = 64."),
    ("c) Hány pizzán van legalább 4 feltét?", sum(C(6, k) for k in (4, 5, 6)), "15 + 6 + 1 = 22."),
    ("d) 3 méret és 2 tésztafajta is van. Hányféle rendelés lehetséges?", 3 * 2 * 2 ** 6, "3 · 2 · 64 = 384.")]),
 ("Jelszó", "Egy 4 jelből álló jelszó az A, B, C, D, E betűkből és a 0–9 számjegyekből állhat (összesen 15 jel).", [
    ("a) Hányféle jelszó lehetséges?", 15 ** 4, "15⁴ = 50 625."),
    ("b) Hányban nincs ismétlődő jel?", V(15, 4), "15 · 14 · 13 · 12 = 32 760."),
    ("c) Hányban van ismétlődő jel?", 15 ** 4 - V(15, 4), "Komplementer: 50 625 − 32 760 = 17 865."),
    ("d) Hány jelszó áll pontosan 2 betűből és 2 számjegyből (tetszőleges sorrendben, ismétlődhetnek)?", C(4, 2) * 5 ** 2 * 10 ** 2, "A betűk helye: „4 alatt a 2” = 6; betűk 5², számok 10²: 6 · 25 · 100 = 15 000.")]),
 ("Moziban", "4 fiú és 5 lány egy 9 székes sorban foglal helyet.", [
    ("a) Hányféleképpen ülhetnek le?", F(9), "9! = 362 880."),
    ("b) Hányféleképpen, ha a lányok mind egymás mellett ülnek?", F(5) * F(5), "A lányblokk és a 4 fiú: 5! sorrend, a blokkon belül 5!: 120 · 120 = 14 400."),
    ("c) Hányféleképpen, ha fiúk és lányok váltakozva ülnek?", F(4) * F(5), "Csak lánnyal kezdődhet (5 lány, 4 fiú): 5! · 4! = 2880."),
    ("d) Hányféleképpen, ha a sor mindkét szélén lány ül?", 5 * 4 * F(7), "Bal szél 5, jobb szél 4, a többi 7!: 20 · 5040 = 100 800.")]),
]
assert arr(9, lambda t: t[0] >= 4 and t[8] >= 4) == 5 * 4 * F(7)
assert cnt(product(range(15), repeat=4), lambda t: sum(x < 5 for x in t) == 2) == 15000

B = [
 ("Fagyi", "6 ízből 3 különbözőt kérünk kehelybe.", ["Az első gombóc 6-, a második 5-, a harmadik 4-féle.", "6 · 5 · 4 = 120.", "Tehát 120 féle kehely van."], 2, "A kehelyben nincs sorrend: minden hármast 6-szor számoltunk.", "120 / 6 = 20."),
 ("Szállás", "3 diák 5 szobába jelentkezik (egy szobába többen is mehetnek).", ["Az 5 szoba mindegyike választ a 3 diák közül.", "Ez 3⁵ lehetőség.", "Tehát 243."], 0, "A diákok választanak szobát: mindegyik diáknak 5 lehetősége van.", "5³ = 125."),
 ("Számjegyek", "Hány kétjegyű szám képezhető a 0, 1, 2, 3 jegyekből (ismétlődhet)?", ["Mindkét helyre 4 jegy.", "4 · 4 = 16.", "16 kétjegyű szám."], 0, "Az első helyen nem állhat 0.", "3 · 4 = 12."),
 ("Legalább egy", "3 kockadobásban hány sorozatban van legalább egy 6-os?", ["Kiválasztom, melyik dobás a 6-os: 3 lehetőség.", "A másik két dobás tetszőleges: 36.", "3 · 36 = 108."], 1, "A több 6-ost tartalmazó sorozatokat többször számoltuk.", "216 − 125 = 91."),
 ("Körmérkőzés", "12 csapat mindegyik mindegyikkel egyszer játszik.", ["Minden csapat 11 meccset játszik.", "12 · 11 = 132.", "132 mérkőzés lesz."], 1, "Minden mérkőzés két csapatnál is szerepel.", "66."),
 ("Ragasztás", "5 könyv, ebből 2 kötet egymás mellett, a megadott (1., 2.) sorrendben.", ["A két kötetet egy blokknak veszem: 4 elem.", "4! = 24.", "A blokkon belül 2 sorrend: 48."], 2, "A sorrend rögzített, a blokkon belül csak 1 lehetőség van.", "24."),
 ("Ismétlés nélkül?", "Hány 3 betűs szó rakható ki az A, A, B kártyákból?", ["3 kártya van.", "3! = 6.", "Tehát 6 szó."], 1, "A két A egyforma.", "3 (AAB, ABA, BAA)."),
 ("Valószínűség", "2 kockával dobunk. p(az összeg 11)?", ["Az összeg 2-től 12-ig lehet: 11 érték.", "A 11 ezek egyike.", "p = 1/11."], 2, "Az összegek nem egyformán valószínűek.", "(5;6), (6;5): 2/36."),
 ("Egyenlet", "„n alatt a 2” = 15.", ["n(n − 1) = 15", "Nincs egész megoldás.", "A feladatnak nincs megoldása."], 0, "A nevező (2) lemaradt.", "n(n − 1) = 30 → n = 6."),
 ("Kizárás", "8 emberből 3 fős bizottság, A és B nem lehet együtt.", ["Összes: „8 alatt a 3” = 56.", "Rossz: ha A vagy B benne van.", "56 − 36 = 20."], 1, "Csak az a rossz, amikor MINDKETTEN benne vannak.", "56 − 6 = 50."),
]
assert cnt(product(range(6), repeat=3), lambda t: 5 in t) == 91 and cnt(combinations(range(8), 3), lambda t: not (0 in t and 1 in t)) == 50

Q = [
 (0, "Melyik adja 7 ember sorba állásainak számát?", ["7²", "7!", "2⁷", "„7 alatt a 2”"], 1, ["Nem.", "Igen.", "Ez a részhalmazok száma.", "Ez a párok száma."]),
 (0, "Hány 4 jegyű PIN-kód van?", None, 10000, "10⁴."),
 (0, "7 emberből 2 fős küldöttség?", None, 21, "„7 alatt a 2”."),
 (0, "7 emberből elnök és titkár?", None, 42, "7 · 6."),
 (1, "ALMA betűiből hány szó?", None, 12, "4! / 2!."),
 (1, "4 ember sorban, A az elején: hány sorrend?", None, 6, "3!."),
 (1, "4 ember sorban, A és B egymás mellett: hány sorrend?", None, 12, "3! · 2."),
 (1, "Egy 5 elemű halmaz részhalmazai?", None, 32, "2⁵."),
 (2, "n(n − 1) = 56, n ≥ 2. n = ?", None, 8, "8 · 7."),
 (2, "Mennyi 9! / 7!?", None, 72, "9 · 8."),
 (2, "Mennyi „11 alatt a 9”?", None, 55, "„11 alatt a 2”."),
 (3, "Hány kétjegyű szám nem osztható 10-zel?", None, 81, "90 − 9."),
 (3, "Mikor vonunk ki a szitában?", ["A közös részt, mert kétszer számoltuk.", "Mindig az egyik halmazt.", "A nagyobb halmazt.", "Sosem."], 0, ["Igen.", "Nem.", "Nem.", "Nem."]),
 (3, "3 kockadobásban legalább egy 1-es: hány sorozat?", None, 91, "216 − 125."),
 (1, "3 házaspár ül egy padon, a párok egymás mellett: hány sorrend?", None, 48, "3! · 2³."),
]

intro = ("<p>Itt már nem tudod előre, melyik fejezet módszere kell. Pont ez a vizsgahelyzet: <b>először a modellt ismerd fel</b>, csak utána számolj.</p>"
         + card("Sorsolj egy feladatot!", '<p>A teljes anyag gyakorlófeladatai közül kapsz egyet véletlenszerűen, olyat, amelyet még nem oldottál meg.</p><div class="row"><button type="button" class="btn primary randomTask">Véletlen feladat</button></div>', "Keverő")
         + note("Vizsgarutin 4 lépésben", "1. Mit választunk, és hányat? 2. Számít-e a sorrend? 3. Lehet-e ismétlés, van-e feltétel? 4. Józan ész: nem nagyobb-e a válasz, mint az összes eset?"))

SK = ["Modell", "Feltételek", "Algebra", "Stratégia"]
CH = [
 lib.chapter("keverek", "Indulás", "Vegyes gyakorlás", "Minden módszer egy helyen, címkék nélkül.", intro),
 lib.chapter("gyakorlas", "Feladatok", "Vegyes feladatgyűjtemény", "%d új feladat, összekeverve a témákat." % len(P), lib.practice("m8", P)),
 lib.chapter("osszetett", "Összetett", "Több részes feladatok", "Az érettségi II. részének stílusában: egy helyzet, több kérdés.", "".join(task(*t) for t in T)),
 lib.chapter("hibak", "Hibakereső", "Vegyes hibakereső", "Tíz „diákmegoldás”. Melyik sorban romlik el?", lib.bughunt(B)),
 lib.chapter("proba", "Tudáspróba", "Vegyes tudáspróba", "%d kérdés, kérdésenként 1 pont, nagyjából 18 perc." % len(Q), lib.quiz("m8", Q, SK, ["m8-keverek", "m8-keverek", "m8-gyakorlas", "m8-hibak"], praise="Hibátlan! Jöhet a témazáró.")),
]

MOD = dict(key="m8", num=8, title="Vegyes gyűjtemény", short="Vegyes feladatok",
           tagline="Címkék nélkül: ismerd fel a modellt, és oldd meg.",
           card="Vegyes feladatok, több részes példák, hibakereső.", chapters=CH, js="")
