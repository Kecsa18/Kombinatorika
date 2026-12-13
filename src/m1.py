# -*- coding: utf-8 -*-
"""1. modul: a korábban elkészült mintamodul átemelése."""
import re
import lib
import m1data as D

def _old():
    src = open("m1figs.py", encoding="utf-8").read()
    src = src.replace("\nbuild()", "\n").replace("from data import P, Q, B, SKILLS", "")
    # telefonon is olvasható ábraszélességek
    for a, b in [("x = 6 + (i % 4) * 110", "x = 6 + (i % 4) * 84"), ("rect(x, yy, 98, 54", "rect(x, yy, 76, 54"),
                 ("x + 16 + j * 22", "x + 14 + j * 16"), ("svg(440, y, g,", "svg(340, y, g,"),
                 ("if x + need > 430", "if x + need > 340"), ("svg(440, y - 10, g,", "svg(340, y - 10, g,")]:
        assert a in src, a
        src = src.replace(a, b)
    ns = {}
    exec(src, ns)
    def ex(num, title, tag, task, solution, result, mistake, fig="", exam=""):
        return lib.examples([lib.ex(title, tag, task, solution, result, mistake, fig, exam)]).replace("Mintapélda 1 ·", "Mintapélda %d ·" % num)
    ns["ex"] = ex
    ns["tree_svg"] = lib.tree_svg
    ns["slots"] = lambda items, total, label: lib.slots(items, total)
    return ns

def _sections():
    ns = _old()
    body = open("m1body.html", encoding="utf-8").read()
    body = body.replace('<input type="text" id="g0" inputmode="numeric" size="5" class="guess">', '<input type="text" id="g0" data-key="g0" inputmode="numeric" size="5" class="guess">')
    for k in ("g1", "g2"):
        body = body.replace('<input type="text" id="%s" inputmode="numeric" size="5" class="guess">' % k, '<input type="text" id="%s" data-key="%s" inputmode="numeric" size="5" class="guess">' % (k, k))
    body = body.replace('<p id="guess1" class="msg"></p>', lib.guesscheck("g1", 6)).replace('<p id="guess2" class="msg"></p>', lib.guesscheck("g2", 15))
    body = body.replace("{{MENU_SLOTS}}", lib.slots([("9", "1. hely (1–9)"), ("9", "2. hely"), ("8", "3. hely")], "648"))
    secs = dict(re.findall(r'<section class="lesson" id="(\w+)">(.*?)</section>', body, re.S))
    out = []
    for slug, nav in [("lista", "Felsorolás"), ("tablazat", "Táblázat"), ("fa", "Fadiagram"), ("szorzas", "Szorzási elv"), ("osszeadas", "Összeadási elv")]:
        s = secs[slug]
        title = re.search(r"<h2>(.*?)</h2>", s).group(1)
        lead = re.search(r'<p class="lead">(.*?)</p>', s, re.S).group(1)
        s = s[s.index('<p class="lead">'):]
        s = s[s.index("</p>") + 4:]
        out.append(lib.chapter(slug, nav, title, lead, s))
    examples = ns["examples"]()
    P = [(p[0], p[1], p[2], p[3], p[4], "|".join(p[5]), p[6], p[7], p[8], p[9]) for p in D.P]
    std = lib.std_chapters("m1", [], D.B, P, D.Q, D.SKILLS, ["lista", "tablazat", "fa", "szorzas", "osszeadas"],
                           intro_ex="Olvasd el a feladatot, próbáld meg papíron, és csak utána nyisd ki a megoldást. Több példa egy-egy friss érettségi feladattípust követ, saját szöveggel.")
    std[0]["body"] = examples
    return out + std

def _js():
    app = open("m1app.js", encoding="utf-8").read()
    part = app[app.index("/* érmelabor */"):app.index("/* hibakereső */")]
    return "const {$,$$,el,msg,store,save}=K;\n" + part

MOD = dict(key="m1", num=1, title="Rendszerezett számolás", short="Rendszerezett számolás",
           tagline="Felsorolni bárki tud. De honnan tudod, hogy semmit sem hagytál ki, és semmit sem számoltál kétszer?",
           card="Felsorolás, táblázat, fadiagram, a szorzási és az összeadási elv.",
           chapters=_sections(), js=_js())
