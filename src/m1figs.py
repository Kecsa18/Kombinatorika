# -*- coding: utf-8 -*-
import math, html
from itertools import product, combinations
from data import P, Q, B, SKILLS

def read(n):
    return open(n, encoding="utf-8").read()

# ---------- SVG segédek ----------
def svg(w, h, inner, label, cls="fig", maxw=None):
    return ('<svg class="%s" viewBox="0 0 %d %d" style="width:%dpx" role="img" aria-label="%s">%s</svg>'
            % (cls, w, h, maxw or w, html.escape(label), inner))

def text(x, y, s, size=13, fill="#21412f", weight=700, anchor="middle"):
    return '<text x="%s" y="%s" font-size="%s" font-weight="%s" fill="%s" text-anchor="%s">%s</text>' % (x, y, size, weight, fill, anchor, s)

def rect(x, y, w, h, fill, stroke="#86a28f", r=8):
    return '<rect x="%s" y="%s" width="%s" height="%s" rx="%s" fill="%s" stroke="%s" stroke-width="1.5"/>' % (x, y, w, h, r, fill, stroke)

def slots(items, total, label):
    """Helyek módszere: [(lehetőségek, felirat)]"""
    fills = ["#fde2c8", "#dcebd7", "#e6e0f3", "#d8e6f2"]
    s, x = "", 8
    for i, (n, cap) in enumerate(items):
        s += rect(x, 10, 96, 62, fills[i % 4]) + text(x + 48, 52, n, 30, weight=700) + text(x + 48, 92, cap, 12, "#4f6658", 400)
        x += 96
        if i < len(items) - 1:
            s += text(x + 17, 49, "·", 30)
            x += 34
    s += text(x + 18, 49, "=", 26) + text(x + 68, 52, total, 30, "#8a4b1f")
    return svg(x + 108, 104, s, label)

def tree_svg(node, label, w=420):
    """node = (felirat, [gyerekek])"""
    leaves = []
    def layout(n, d):
        lab, kids = n
        if not kids:
            y = 20 + len(leaves) * 30
            leaves.append(y)
            return (lab, d, y, [])
        ch = [layout(k, d + 1) for k in kids]
        return (lab, d, (ch[0][2] + ch[-1][2]) / 2, ch)
    root = layout(node, 0)
    def depth(n):
        return max([n[1]] + [depth(c) for c in n[3]])
    D = depth(root)
    step = (w - 80) / D
    edges, nodes = [], []
    def draw(n):
        x = 34 + n[1] * step
        for c in n[3]:
            cx = 34 + c[1] * step
            edges.append('<path d="M%.0f %.0f C%.0f %.0f %.0f %.0f %.0f %.0f" fill="none" stroke="#8ea797" stroke-width="1.8"/>'
                         % (x, n[2], (x + cx) / 2, n[2], (x + cx) / 2, c[2], cx, c[2]))
            draw(c)
        wid = max(28, 10 + 8.5 * len(n[0]))
        nodes.append(rect(x - wid / 2, n[2] - 11, wid, 22, "#fffef9", r=6) + text(x, n[2] + 4.5, n[0]))
    draw(root)
    return svg(w, int(20 + len(leaves) * 30), "".join(edges) + "".join(nodes), label)

def coin(x, y, v):
    r, f, s = {100: (17, "#e9d27a", "#8a6d2b"), 50: (16, "#f0c75e", "#8a6d2b"), 20: (14, "#cfd4cc", "#6d746b"), 10: (12, "#e3a878", "#8a5230")}[v]
    return '<circle cx="%s" cy="%s" r="%s" fill="%s" stroke="%s" stroke-width="2"/>%s' % (x, y, r, f, s, text(x, y + 4, v, 11, "#3b3012"))

def card(cap, body, tag="", cls="", attrs=""):
    t = "<em>%s</em>" % tag if tag else ""
    return '<div class="card %s" %s><div class="cap"><span>%s</span>%s</div><div class="body">%s</div></div>' % (cls, attrs, cap, t, body)

def fold(title, body, adv=False):
    return '<details%s><summary><span>%s</span></summary><div>%s</div></details>' % (' class="adv"' if adv else "", title, body)

# ---------- mintapéldák ----------
def ex(num, title, tag, task, solution, result, mistake, fig="", exam=""):
    e = '<span class="tag exam">%s</span>' % exam if exam else ""
    return ('<article class="card ex"><div class="body"><span class="tag">Mintapélda %d · %s</span>%s<h3>%s</h3><p>%s</p>%s'
            % (num, tag, e, title, task, "")
            + fold("Először te! Utána nyisd ki a megoldást", fig + "<ol class='steps'>%s</ol><p class='eq'>%s</p>" % ("".join("<li>%s</li>" % s for s in solution), result)
                   + "<div class='note warm'><h4>Itt szoktak hibázni</h4><p>%s</p></div>" % mistake)
            + "</div></article>")

def examples():
    out = []
    # 1
    out.append(ex(1, "Menü elhagyható desszerttel", "szorzási elv",
        "Egy menzán 3 leves és 4 főétel közül kötelező egyet-egyet választani. A 2 desszert valamelyike kérhető, de el is hagyható. Hányféle ebéd állítható össze?",
        ["Egy ebéd három döntés: leves, főétel, desszert.", "A levesre 3, a főételre 4 lehetőség van.", "A desszertnél a „nem kérek” is lehetőség, ezért 2 + 1 = 3."],
        "3 · 4 · 3 = 36", "Ha 3 · 4 · 2 = 24-et írsz, a desszert nélküli 12 ebéd kimarad.",
        slots([("3", "leves"), ("4", "főétel"), ("2+1", "desszert vagy semmi")], "36", "Három döntés: 3 szor 4 szer 3 egyenlő 36")))
    # 2
    m = ""
    def road(a, b, bend, col):
        return '<path d="M%d %d Q%d %d %d %d" fill="none" stroke="%s" stroke-width="3"/>' % (a[0], a[1], (a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + bend, b[0], b[1], col)
    A, Bp, C, D = (40, 110), (220, 40), (400, 110), (220, 190)
    for k in (-36, 0, 36): m += road(A, Bp, k, "#3b8567")
    for k in (-42, -14, 14, 42): m += road(Bp, C, k, "#3b8567")
    for k in (-20, 20): m += road(A, D, k, "#c47a47")
    for k in (-48, -24, 0, 24, 48): m += road(D, C, k, "#c47a47")
    for p, l in ((A, "A"), (Bp, "B"), (C, "C"), (D, "D")):
        m += '<circle cx="%d" cy="%d" r="19" fill="#fffef9" stroke="#203b34" stroke-width="2.5"/>' % p + text(p[0], p[1] + 6, l, 18)
    out.append(ex(2, "Két útvonal a hegyen át", "szorzás és összeadás együtt",
        "A-ból C-be B-n vagy D-n keresztül lehet eljutni. A és B között 3, B és C között 4, A és D között 2, D és C között 5 út vezet. a) Hányféle út van A-ból C-be? b) Hányféle oda-vissza kirándulás tervezhető, ha visszafelé nem ugyanazon a teljes útvonalon jövünk?",
        ["B-n át: előbb A→B, UTÁNA B→C: szorzunk, 3 · 4 = 12.", "D-n át: 2 · 5 = 10.", "B-n át VAGY D-n át, a két eset kizárja egymást: 12 + 10 = 22.", "Odafelé 22 útvonal, visszafelé a már bejárt egy kivételével 21."],
        "a) 3 · 4 + 2 · 5 = 22 &nbsp;&nbsp; b) 22 · 21 = 462", "Az összes szám összeszorzása (3 · 4 · 2 · 5) azt jelentené, hogy egyetlen úton B-n is, D-n is átmész.",
        svg(440, 230, m, "Térkép: A és B között 3, B és C között 4, A és D között 2, D és C között 5 út")))
    # 3
    def t3():
        kids = []
        for u in "13":
            rest = [d for d in "1234" if d != u]
            kids.append((u, [(t, [(h + t + u, []) for h in rest if h != t]) for t in rest]))
        return ("•", kids)
    out.append(ex(3, "Páratlan számok négy jegyből", "a kötött hely az első",
        "Hány háromjegyű, páratlan szám képezhető az 1, 2, 3, 4 számjegyekből, ha a számban nincs ismétlődő jegy?",
        ["A feltétel az utolsó jegyre vonatkozik, ezért ott kezdünk: 1 vagy 3.", "A tízesek helyére a maradék 3 jegy valamelyike kerül.", "A százasokéra a maradék 2.", "Az ábrán a fa az egyesektől indul, így minden elágazás egyforma."],
        "2 · 3 · 2 = 12", "Ha a százasokkal kezdesz, az utolsó helyre hol 2, hol 1, hol 0 jó jegy marad, és a szorzás elakad.",
        tree_svg(t3(), "Fadiagram: egyesek, tízesek, majd a kész szám, 12 levél"), exam="Típus: 2026. májusi érettségi"))
    # 4
    out.append(ex(4, "Páros számok nullával", "esetszétválasztás",
        "A 0, 1, 2, 3 számjegyekből ismétlés nélkül hány háromjegyű <b>páros</b> szám írható fel?",
        ["Két kötött hely van: az utolsó (páros) és az első (nem 0).", "<b>1. eset:</b> a végződés 0. Az első helyre 3, a középsőre 2 jegy: 3 · 2 = 6 (120, 130, 210, 230, 310, 320).", "<b>2. eset:</b> a végződés 2. Az első helyre 1 vagy 3 (a 0 nem lehet), középre a maradék 2: 2 · 2 = 4 (102, 132, 302, 312).", "A két eset kizárja egymást: összeadunk."],
        "6 + 4 = 10", "Egyetlen szorzattal (2 · 3 · 2) nem megy: a 0 végződésnél 3, a 2 végződésnél csak 2 kezdőjegy van.",
        ('<div class="two"><div>%s</div><div>%s</div></div>' % (
            tree_svg(("…0", [(h, [(h + t + "0", []) for t in "123" if t != h]) for h in "123"]), "Nullára végződő esetek: 6 szám", 300),
            tree_svg(("…2", [(h, [(h + t + "2", []) for t in "013" if t != h]) for h in "13"]), "Kettesre végződő esetek: 4 szám", 300)))))
    # 5
    def seqs(n):
        if n == 0: return [[]]
        r = []
        for s in (1, 2):
            if s <= n: r += [[s] + t for t in seqs(n - s)]
        return r
    groups = {}
    for s in seqs(6):
        groups.setdefault(s.count(2), []).append(s)
    g, y = "", 20
    for k in sorted(groups):
        g += text(4, y + 4, "%d db százas: %d sorrend" % (k, len(groups[k])), 12, "#4f6658", anchor="start")
        y += 26
        x = 20
        for s in groups[k]:
            need = len(s) * 30 + 14
            if x + need > 430: x, y = 20, y + 40
            g += rect(x - 17, y - 19, need - 10, 38, "#f4f6ee", "#c9d6c4", 18)
            for i, c in enumerate(s):
                g += coin(x + i * 30, y, 100 if c == 2 else 50)
            x += need
        y += 44
    out.append(ex(5, "Érmék az automatába", "számít a sorrend",
        "Egy automatába 300 Ft-ot dobunk be 100 és 50 forintos érmékkel, egyesével. Hányféleképpen tehetjük meg, ha a bedobás sorrendje is számít?",
        ["Előbb rendezzük el, melyik érméből hány van: 0, 1, 2 vagy 3 darab százas.", "0 százas: hat ötvenes, 1 sorrend.", "1 százas és 4 ötvenes: a százas 5 helyen állhat.", "2 százas és 2 ötvenes: a két százas helye 4 helyből 6-féle: (1,2), (1,3), (1,4), (2,3), (2,4), (3,4).", "3 százas: 1 sorrend."],
        "1 + 5 + 6 + 1 = 13", "Csak a 4 „összetételt” számolni. A sorrend itt számít, ezért egy összetételhez több eset tartozik.",
        svg(440, y - 10, g, "A 13 bedobási sorrend a százasok száma szerint csoportosítva"), exam="Típus: 2025. májusi érettségi")
        + fold("Egy másik út: az utolsó érme", "<p>Jelölje a<sub>n</sub> azt, hányféleképpen dobható be n darab „ötvenesnyi” összeg. Az utolsó érme vagy ötvenes (előtte a<sub>n−1</sub> sorrend), vagy százas (előtte a<sub>n−2</sub> sorrend). A két eset kizárja egymást, ezért a<sub>n</sub> = a<sub>n−1</sub> + a<sub>n−2</sub>.</p><p class='eq'>1, 2, 3, 5, 8, 13</p><p>A sorozat hatodik tagja 13. Ez a Fibonacci-sorozat egy szakasza.</p>", adv=True))
    # 6
    dist = [t for t in product(range(4), repeat=4) if sum(t) == 3]
    types = [("Egy ízbe megy mind a 3", lambda t: max(t) == 3), ("2 + 1 elosztás", lambda t: max(t) == 2), ("1 + 1 + 1 elosztás", lambda t: max(t) == 1)]
    cols = ["#e8a0a8", "#f2d58a", "#a9c99a", "#b59a86"]
    g, y = "", 0
    for name, f in types:
        lst = [t for t in dist if f(t)][::-1]
        g += text(4, y + 16, "%s: %d eset" % (name, len(lst)), 12, "#4f6658", anchor="start")
        y += 24
        for i, t in enumerate(lst):
            x = 6 + (i % 4) * 110
            yy = y + (i // 4) * 62
            g += rect(x, yy, 98, 54, "#fffef9", "#c9d6c4")
            for j, v in enumerate(t):
                for k in range(3 + v):
                    g += '<circle cx="%d" cy="%d" r="3.6" fill="%s" stroke="#4b3b30" stroke-width="%s"/>' % (x + 16 + j * 22, yy + 46 - k * 8, cols[j], 1.6 if k >= 3 else .4)
        y += ((len(lst) + 3) // 4) * 62 + 6
    out.append(ex(6, "Tizenöt gombóc négy ízből", "rendszerezett esetek",
        "Egy cukrászdából 15 gombóc fagylaltot viszünk haza egy dobozban. Négyféle íz van, és mindegyikből legalább 3 gombócot kérünk. Hányféle lehet a doboz tartalma?",
        ["Először tegyük be a kötelezőt: 4 · 3 = 12 gombóc.", "Már csak azt kell eldönteni, hova kerül a maradék 3.", "Három típus van: mind a 3 egy ízbe (4 eset), 2 + 1 (4 · 3 = 12 eset), 1 + 1 + 1 (4 eset: melyik íz marad ki)."],
        "4 + 12 + 4 = 20", "Sorrendet képzelni a dobozba. Itt csak az számít, melyik ízből hány gombóc van.",
        svg(440, y, g, "A 20 lehetséges doboz, oszloponként egy íz, vastag körvonallal a szabadon elosztott gombócok"), exam="Típus: 2026. októberi érettségi"))
    # 7
    out.append(ex(7, "Háromrészes címer", "összes mínusz rossz",
        "Egy címer három rögzített mezőjét piros, sárga és zöld színnel festhetjük ki. Legalább két színt használunk, és a szomszédos mezők lehetnek azonos színűek. Hányféle címer készülhet?",
        ["Feltétel nélkül mindhárom mező 3-féle: 3 · 3 · 3 = 27.", "Rossz az, ami egyszínű: ebből 3 van.", "Ami megmarad, az legalább kétszínű."],
        "27 − 3 = 24", "Külön számolni a két- és háromszínű eseteket is lehet (18 + 6), de ott könnyű elveszíteni néhányat.",
        slots([("3", "1. mező"), ("3", "2. mező"), ("3", "3. mező")], "27", "3 szor 3 szor 3 egyenlő 27"), exam="Típus: 2025. őszi érettségi"))
    # 8
    cells = ""
    for i in range(6):
        cells += text(48 + i * 36, 18, i + 1, 13, "#2f5f8f") + text(14, 46 + i * 34, i + 1, 13, "#b4462f")
        for j in range(6):
            lit = abs(i - j) >= 4
            cells += rect(32 + j * 36, 26 + i * 34, 32, 30, "#2f6d54" if lit else "#eef0e6", "none", 6)
            if lit: cells += text(48 + j * 36, 46 + i * 34, "%d;%d" % (i + 1, j + 1), 11, "#fff")
    out.append(ex(8, "Legalább 4 a különbség", "táblázat és valószínűség",
        "Két szabályos dobókockát egyszerre dobunk fel. Mekkora a valószínűsége, hogy a dobott számok különbsége legalább 4?",
        ["Gondolatban színezzük ki a kockákat: így 36 egyformán valószínű eset van.", "A különbség legalább 4: (1;5), (1;6), (2;6) és a fordítottjaik.", "A kedvező esetek száma 6."],
        "p = 6 / 36 = 1/6", "Ha a számpárokat sorrend nélkül számolod (21 eset), azok nem egyformán valószínűek.",
        svg(250, 236, cells, "6 szor 6-os táblázat, a 6 kedvező mező kiemelve"), exam="Típus: 2026. májusi érettségi"))
    return "".join(out)

# ---------- gyakorló ----------
LEVELS = ["Alapozás", "Alkalmazás", "Visszafelé", "Kihívás"]

def practice():
    out = []
    for i, p in enumerate(P):
        lvl, title, task, ans, _, hints, sol, mist, other, wrong = p
        w = html.escape(__import__("json").dumps({str(k): v for k, v in wrong.items()}, ensure_ascii=False), quote=True)
        body = ('<span class="tag">%s · %d. feladat</span><h4>%s</h4><p>%s</p>'
                '<form class="row" autocomplete="off"><label for="p%d">Válaszom:</label><input type="text" id="p%d" inputmode="numeric" placeholder="szám"><button class="btn primary">Ellenőrzés</button>'
                '<button type="button" class="btn warm hintbtn">Segítséget kérek (0/3)</button></form><p class="msg" aria-live="polite"></p><ol class="hints"></ol>'
                % (LEVELS[lvl], i + 1, title, task, i, i))
        body += '<template>%s</template>' % "".join("<li>%s</li>" % h for h in hints)
        body += fold("Részletes megoldás", "<p>Eredmény: <b>%d</b></p><p>%s</p><div class='note warm'><h4>Tipikus hiba</h4><p>%s</p></div><div class='note'><h4>Ellenőrzés más úton</h4><p>%s</p></div>" % (ans, sol, mist, other))
        out.append('<article class="card prac" data-level="%d" data-id="%d" data-answer="%d" data-wrong="%s"><div class="body">%s</div></article>' % (lvl, i, ans, w, body))
    return "".join(out)

# ---------- tudáspróba ----------
def quiz():
    out = []
    for i, (skill, q, opts, ans, expl) in enumerate(Q):
        head = '<fieldset data-skill="%d" data-i="%d"' % (skill, i)
        if opts is None:
            out.append(head + ' data-answer="%d"><legend>%d. kérdés</legend><p>%s</p><div class="row"><input type="text" inputmode="numeric" id="q%d" aria-label="Válasz a(z) %d. kérdésre" placeholder="szám" autocomplete="off"></div><template>%s</template><div class="fb" hidden></div></fieldset>' % (ans, i + 1, q, i, i + 1, expl))
        else:
            n = len(opts)
            order = [(k + (i * 3 + i // 3 + 2)) % n for k in range(n)]
            labs = "".join('<label class="opt"><input type="radio" name="q%d" value="%d" data-fb="%s"><span>%s</span></label>' % (i, k, html.escape(expl[k], quote=True), opts[k]) for k in order)
            out.append(head + ' data-answer="%d"><legend>%d. kérdés</legend><p>%s</p>%s<div class="fb" hidden></div></fieldset>' % (ans, i + 1, q, labs))
    return "".join(out)

def bughunt():
    out = []
    for i, (title, task, lines, bad, why, fix) in enumerate(B):
        ls = "".join('<li><button type="button" class="btn" data-k="%d"><b>%d.</b><span>%s</span></button></li>' % (k, k + 1, s) for k, s in enumerate(lines))
        out.append('<div class="card bug" data-bad="%d"><div class="cap"><span>%d. eset · %s</span><em>Hol a hiba?</em></div><div class="body"><p>%s</p><ol>%s</ol><p class="msg" aria-live="polite">Kattints arra a sorra, ahol a gondolatmenet először elromlik.</p><div class="note" hidden><h4>Mi történt?</h4><p>%s</p><p><b>Helyesen:</b> %s</p></div></div></div>' % (bad, i + 1, title, task, ls, why, fix))
    return "".join(out)

# ---------- borító ----------
def hero():
    s = ""
    root = (30, 130)
    mids = [(150, 55), (150, 130), (150, 205)]
    n = 0
    cols = ["#f4b184", "#a9d0bd", "#c9bbe4"]
    for i, m in enumerate(mids):
        s += '<path d="M30 130 C90 130 90 %d 150 %d" fill="none" stroke="#8fb8a0" stroke-width="2.5"/>' % (m[1], m[1])
        for j in (-1, 1):
            y = m[1] + j * 24
            s += '<path d="M150 %d C210 %d 210 %d 270 %d" fill="none" stroke="#8fb8a0" stroke-width="2.5"/>' % (m[1], m[1], y, y)
            s += '<circle cx="270" cy="%d" r="11" fill="%s"/>' % (y, cols[i]) + '<circle cx="296" cy="%d" r="11" fill="%s"/>' % (y, cols[(i + (1 if j < 0 else 2)) % 3])
        s += '<circle cx="150" cy="%d" r="16" fill="%s"/>' % (m[1], cols[i])
    s += '<circle cx="30" cy="130" r="13" fill="#fff8e8"/>'
    s += '<g transform="translate(335 45) rotate(9)"><rect width="66" height="66" rx="13" fill="#fff8e8"/>' + "".join('<circle cx="%d" cy="%d" r="6" fill="#c8553d"/>' % p for p in ((17, 17), (49, 17), (33, 33), (17, 49), (49, 49))) + "</g>"
    s += '<g transform="translate(350 185)">' + coin(0, 0, 50) + coin(36, 12, 20) + coin(16, 34, 10) + "</g>"
    return svg(420, 260, s, "Elágazó fadiagram, dobókocka és érmék", cls="", maxw=420)

def build():
    body = read("body.html")
    for k, v in {"{{HERO}}": hero(), "{{EXAMPLES}}": examples(), "{{PRACTICE}}": practice(), "{{QUIZ}}": quiz(), "{{BUGS}}": bughunt(),
                 "{{MENU_SLOTS}}": slots([("9", "1. hely (1–9)"), ("9", "2. hely"), ("8", "3. hely")], "648", "9 szer 9 szer 8 egyenlő 648")}.items():
        assert k in body, k
        body = body.replace(k, v)
    assert "{{" not in body
    lic = html.escape(read("fontlicense.txt"))
    out = ('<!DOCTYPE html>\n<html lang="hu"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
           '<title>Rendszerezett számolás</title>'
           '<meta name="claude:search" content="Kombinatorika 1. modul: interaktív magyar nyelvű matematika tananyag a felsorolásról, táblázatról, fadiagramról, a szorzási és az összeadási elvről, érettségire készülőknek. Kísérletek, mintapéldák, hibakereső, gyakorló feladatok és tudáspróba.">'
           '<style>' + read("fonts.css") + read("style.css") + '</style></head><body>' + body
           + '<script type="text/plain" id="font-license">' + lic + '</script><script>' + read("app.js") + '</script></body></html>')
    open("../rendszerezett-szamolas.html", "w", encoding="utf-8").write(out)
    print("kész:", len(out) // 1024, "KB")

build()
