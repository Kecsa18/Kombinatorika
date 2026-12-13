# -*- coding: utf-8 -*-
"""0. modul: belépő – hogyan tanulj, kulcsszavak, diagnosztikus teszt."""
from itertools import permutations, combinations, product
import lib
from lib import C, F, V, cnt, card, note, table, choose, reveal

c1 = ("<p>Ezt az anyagot <b>nem olvasni, hanem csinálni</b> kell. Vegyél elő papírt és ceruzát, és mielőtt bármit kinyitsz, próbáld meg magad.</p>"
      + table(["Egy modul része", "Mire való?"], [
          ["Tananyag fejezetek", "Kísérletek, rajzok, lépésenkénti gondolatmenetek."],
          ["Mintapéldák", "Előbb te, utána a megoldás."],
          ["Hibakereső", "Megtanulod észrevenni a tipikus csapdákat."],
          ["Feladatgyűjtemény", "Azonnali ellenőrzés, három egymásra épülő tipp, részletes megoldás."],
          ["Tudáspróba", "Megmutatja, mit érdemes ismételni."]])
      + note("Segítségkérés okosan", "Elakadtál? Előbb olvasd újra a feladatot. Aztán <b>egy</b> tippet kérj, és próbálkozz tovább. A teljes megoldást csak a végén nyisd ki, majd egy nap múlva oldd meg újra, emlékezetből.")
      + table(["Javasolt ütem", "Tartalom"], [
          ["1. hét", "1–2. modul: számolás rendszerben, sorba rendezés"],
          ["2. hét", "3–4. modul: kiválasztás sorrenddel és anélkül"],
          ["3. hét", "5–6. modul: algebra és stratégiák"],
          ["4. hét", "7–8. modul: érettségi típusok, vegyes feladatok"],
          ["a végén", "9. modul: témazáró (A), néhány nap múlva (B)"]])
      + card("Mit vár el a középszintű vizsga?", "<ul><li>egyszerű sorba rendezési, kiválasztási és más kombinatorikai feladatok megoldása;</li><li>a kedvező esetek megszámolása akár a komplementer segítségével;</li><li>a binomiális együttható kiszámítása.</li></ul><p>A bizonyítások, a binomiális tétel és a Pascal-háromszög tulajdonságai emelt szintű tartalmak: ezeket <b>Emelt szint</b> jelöléssel, lenyitható blokkban találod.</p>", "Követelmény")
      + reveal("Ismétlés az algebrához: n² − n − 72 = 0", [
          "Az együtthatók: a = 1, b = −1, c = −72.",
          "Diszkrimináns: b² − 4ac = 1 + 288 = 289, a gyöke 17.",
          "n = (1 ± 17) / 2, tehát n = 9 vagy n = −8.",
          "Darabszám nem lehet negatív: <b>n = 9</b>."])
      )

c2 = ("<p>A kombinatorika fele szövegértés. Ezek a kifejezések döntik el, melyik modell kell.</p>"
      + table(["A feladat ezt írja", "Ezt jelenti"], [
          ["sorrend, sorban, helyezés, tisztség", "a sorrend <b>számít</b>"],
          ["csapat, küldöttség, csoport, halmaz", "a sorrend <b>nem számít</b>"],
          ["többször is, ismétlődhet, visszatesszük", "ismétlés <b>lehet</b>"],
          ["különböző, legfeljebb egyszer", "ismétlés <b>nincs</b>"],
          ["legalább 2", "2, 3, 4, …"],
          ["legfeljebb 2", "0, 1 vagy 2"],
          ["pontosan 2", "se több, se kevesebb"],
          ["egymás mellett", "ragaszd össze"],
          ["nem mind egyforma", "összes − csupa egyforma"],
          ["ÉS (egymás utáni döntés)", "szorzás"],
          ["VAGY (egymást kizáró esetek)", "összeadás"]])
      + choose("„A négy díjazott egy-egy egyforma könyvet kap.” Számít a négy díjazott sorrendje?", [
          ("Igen, mert díjazás.", False, "A díjak egyformák: csak az számít, ki kap."),
          ("Nem, mert egyforma könyvet kapnak.", True, "Kiválasztás sorrend nélkül.")])
      + choose("„A jelszóban a karakterek ismétlődhetnek.” Mit jelent ez 4 karakternél, 10 jelből?", [
          ("10 · 9 · 8 · 7", False, "Ez ismétlés nélkül volna."),
          ("10⁴", True, "Minden helyre mind a 10 jel jöhet."),
          ("4¹⁰", False, "A helyek száma 4, ez a kitevő.")])
      + choose("„Legfeljebb egy piros golyót húzunk.” Melyik esetek tartoznak ide?", [
          ("Pontosan 1 piros.", False, "A 0 piros is megfelel."),
          ("0 vagy 1 piros.", True, "Igen."),
          ("1, 2, 3, … piros.", False, "Ez a „legalább egy”.")])
      )

SK = ["Rendszerezett számolás", "Sorba rendezés", "Kiválasztás sorrenddel", "Kiválasztás sorrend nélkül", "Számolás, algebra", "Stratégiák", "Érettségi típusok"]
Q = [
 (0, "3 póló és 4 nadrág: hány öltözet?", None, 12, "3 · 4."),
 (0, "Hány kétjegyű szám írható az 1, 2, 3 jegyekből (ismétlődhet)?", None, 9, "3 · 3."),
 (1, "4 könyv hányféle sorrendben rakható a polcra?", None, 24, "4!."),
 (1, "A SOS betűiből hány „szó” rakható ki?", None, 3, "3! / 2!."),
 (2, "7 futó, a dobogó három foka: hányféle?", None, 210, "7 · 6 · 5."),
 (2, "Egy 3 jegyű kód a 0–9 jegyekből: hányféle?", None, 1000, "10³."),
 (3, "6 emberből 2 fős pár (sorrend nélkül)?", None, 15, "„6 alatt a 2”."),
 (3, "Egy 3 elemű halmaz részhalmazainak száma?", None, 8, "2³."),
 (4, "Mennyi 7! / 5!?", None, 42, "7 · 6."),
 (4, "n(n − 1) = 30, n pozitív. n = ?", None, 6, "6 · 5 = 30."),
 (5, "Hány kétkockás dobásban van legalább egy 6-os?", None, 11, "36 − 25."),
 (5, "10-ből 6-an úsznak, 7-en futnak, mindenki sportol. Hányan mindkettőt?", None, 3, "6 + 7 − 10."),
 (6, "5 ember mindegyike kezet fog mindenkivel: hány kézfogás?", None, 10, "5 · 4 / 2."),
 (6, "2 sarkot jobbra, 2-t fel: hány legrövidebb út?", None, 6, "„4 alatt a 2”."),
]
assert cnt(product(range(1, 7), repeat=2), lambda t: 6 in t) == 11

CH = [
 lib.chapter("utmutato", "Útmutató", "Hogyan tanulj ebből?", "Kis lépések, sok saját próbálkozás.", c1),
 lib.chapter("szotar", "Kulcsszavak", "A feladatok nyelve", "Melyik szó mit árul el?", c2),
 lib.chapter("belepo", "Belépő teszt", "Belépő teszt", "14 rövid kérdés, nagyjából 15 perc. Nem osztályzat: azt mutatja meg, hol kezdd. Ha valamit még nem tanultál, hagyd üresen.",
             lib.quiz("m0", Q, SK, ["m1", "m2", "m3", "m4", "m5", "m6", "m7"], praise="Erős alapok! Menj a vegyes gyűjteményre és a témazáróra.")),
]

MOD = dict(key="m0", num=0, title="Belépő", short="Belépő",
           tagline="Mielőtt elindulsz: hogyan tanulj, mit jelentenek a kulcsszavak, és hol tartasz most.",
           card="Útmutató, kulcsszavak és belépő teszt.", chapters=CH, js="")
