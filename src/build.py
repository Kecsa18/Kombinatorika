# -*- coding: utf-8 -*-
import html, importlib, os, re, sys
import lib

def read(n):
    return open(n, encoding="utf-8").read()

KEYS = [k for k in ("m0", "m1", "m2", "m3", "m4", "m5", "m6", "m7", "m8", "m9") if os.path.exists(k + ".py")]
MODS = [importlib.import_module(k).MOD for k in KEYS]

LOGO = '<svg viewBox="0 0 42 39" width="30" height="28" aria-hidden="true"><rect x="3" y="12" width="16" height="22" rx="3" transform="rotate(-16 11 23)" fill="#accfc1" stroke="#1b433c" stroke-width="1.6"/><rect x="12" y="6" width="16" height="24" rx="3" fill="#e9ac78" stroke="#1b433c" stroke-width="1.6"/><rect x="22" y="3" width="16" height="24" rx="3" transform="rotate(10 30 15)" fill="#325c50" stroke="#1b433c" stroke-width="1.6"/></svg>'

def menu(cur):
    links = '<a href="#start"><b>⌂</b>Kezdőlap</a>' + "".join(
        '<a href="#%s"%s><b>%d</b>%s</a>' % (m["key"], ' aria-current="page"' if m is cur else "", m["num"], m["short"]) for m in MODS)
    return '<details class="modmenu"><summary>☰ %d. modul · %s</summary><div>%s</div></details>' % (cur["num"], cur["short"], links)

def module(m):
    nav = "".join('<a href="#%s-%s"><span class="n">%d</span>%s</a>' % (m["key"], c["slug"], i + 1, c["nav"]) for i, c in enumerate(m["chapters"]))
    secs = "".join('<section class="lesson" id="%s-%s"><div class="kicker"><i></i>%d. modul · %d. fejezet</div><h2>%s</h2><p class="lead">%s</p>%s</section>'
                   % (m["key"], c["slug"], m["num"], i + 1, c["title"], c["lead"], c["body"]) for i, c in enumerate(m["chapters"]))
    return ('<div class="module" id="mod-%s" data-key="%s" data-title="%s"><div class="hero mod"><div><div class="eyebrow"><i></i>Kombinatorika · %d. modul</div><h1>%s</h1><p>%s</p></div></div>'
            '<div class="layout"><aside class="side">%s<nav aria-label="Fejezetek">%s</nav><div class="prog"><span>Kész fejezetek</span><b class="progText"></b></div><div class="track"><i></i></div></aside><main>%s</main></div></div>'
            % (m["key"], m["key"], lib.esc(m["short"]), m["num"], m["title"], m["tagline"], menu(m), nav, secs))

def home():
    cards = "".join('<a class="modcard" data-key="%s" href="#%s"><span class="num">%d</span><h3>%s</h3><p>%s</p><div class="track"><i></i></div><small></small></a>'
                    % (m["key"], m["key"], m["num"], m["title"], m["card"]) for m in MODS)
    art = import_hero()
    total = sum(c["body"].count('class="card prac"') for m in MODS for c in m["chapters"])
    return ('<div id="start"><div class="hero"><div><div class="eyebrow"><i></i>Középszintű érettségi</div><h1>Kombinatorika</h1><p>Kísérletezz, hibázz, javíts! Tíz modul a rendszerezett felsorolástól a témazáróig, %d azonnal ellenőrzött gyakorlófeladattal.</p></div><div>%s</div></div>'
            '<p class="row"><a class="btn primary" id="continue" href="#m1" hidden></a></p>'
            '<div class="note lav"><h4>Hogyan haladj?</h4><p>Ha most kezded, menj sorban. Ha ismétlesz, kezdd a <a href="#m0">0. modul belépő tesztjével</a>: megmutatja, hol érdemes elmélyedni. Naponta 30–40 perc elég; a tudáspróbát néhány nap múlva töltsd ki újra.</p></div>'
            '<div class="modgrid">%s</div>'
            '<div class="row"><button type="button" class="btn warm randomTask">🎲 Véletlen, még meg nem oldott feladat</button></div>'
            '<footer>Matematikafüzet · Kombinatorika. A középszintű érettségi követelmények 1.3 pontjához készült; az „Emelt szint” jelölésű, lenyitható részek kihagyhatók. Internet nélkül is működik; a haladásodat ez a böngésző őrzi meg.</footer></div>'
            % (total, art, cards))

def import_hero():
    ns = {}
    src = read("m1figs.py").replace("\nbuild()", "\n").replace("from data import P, Q, B, SKILLS", "")
    exec(src, ns)
    return ns["hero"]()

def build():
    body = ('<header class="mast"><div class="frame"><a class="brand" href="#start">%s Matematikafüzet</a><a class="home" href="#start">Modulok</a></div></header><div class="frame">'
            '<noscript><p class="note warm">A kísérletekhez és az ellenőrzéshez kapcsold be a JavaScriptet.</p></noscript>' % LOGO
            + home() + "".join(module(m) for m in MODS) + "</div>")
    assert "{{" not in body
    ids = re.findall(r'\sid="([^"]+)"', body)
    dup = sorted({i for i in ids if ids.count(i) > 1})
    assert not dup, ("ismétlődő azonosítók", dup[:10])
    targets = set(ids) | set(KEYS) | {"start"}
    refs = re.findall(r'href="#([^"]*)"', body)
    for w in re.findall(r'data-where="([^"]*)"', body):
        refs += __import__("json").loads(html.unescape(w))
    bad = sorted({r for r in refs if r not in targets and r.split("-")[0] in ("m0", "m1", "m2", "m3", "m4", "m5", "m6", "m7", "m8", "m9") and (r.split("-")[0] in KEYS)})
    bad += sorted({r for r in refs if r not in targets and not re.match(r"m\d($|-)", r)})
    assert not bad, ("törött belső hivatkozás", bad[:10])
    js = read("core.js") + "".join("(function(){\n%s\n})();\n" % m["js"] for m in MODS if m["js"]) + read("engine.js")
    css = read("fonts.css") + read("core.css") + "".join(m.get("css", "") for m in MODS)
    out = ('<!DOCTYPE html>\n<html lang="hu"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
           '<title>Kombinatorika – érettségi tananyag</title>'
           '<meta name="claude:search" content="Kombinatorika: interaktív magyar nyelvű matematika tananyag a középszintű érettségire: sorba rendezés, kiválasztás, binomiális együttható, gyakorló feladatok, hibakereső, témazáró.">'
           '<style>' + css + '</style></head><body>' + body
           + '<script type="text/plain" id="font-license">' + html.escape(read("fontlicense.txt")) + '</script><script>' + js + '</script></body></html>')
    open("../index.html", "w", encoding="utf-8").write(out)
    print("kész:", len(out) // 1024, "KB; modulok:", " ".join(KEYS), "; feladatok:", out.count('class="card prac"'))

build()
