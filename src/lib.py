# -*- coding: utf-8 -*-
"""Közös segédek: számolás, ábrák, feladat-megjelenítés és ellenőrzés."""
import html, json, math
from itertools import product, permutations, combinations

# ---------- számolás ----------
F = math.factorial
C = math.comb
V = math.perm

def cnt(it, cond=lambda t: True):
    return sum(1 for t in it if cond(t))

def words(s):
    """Egy (ismétlődő betűket is tartalmazó) szó különböző átrendezései."""
    return sorted(set("".join(p) for p in permutations(s)))

def only(values):
    v = list(values)
    assert len(v) == 1, v
    return v[0]

def arr(n, cond=lambda t: True):
    """n különböző elem feltételt teljesítő sorrendjeinek száma."""
    return cnt(permutations(range(n)), cond)

def adj(t, a, b):
    return abs(t.index(a) - t.index(b)) == 1

# ---------- ábrák ----------
def esc(s):
    return html.escape(str(s), quote=True)

def svg(w, h, inner, label, cls="fig", maxw=None):
    return ('<svg class="%s" viewBox="0 0 %d %d" style="width:%dpx" role="img" aria-label="%s">%s</svg>'
            % (cls, w, h, maxw or w, esc(label), inner))

def text(x, y, s, size=13, fill="#21412f", weight=700, anchor="middle"):
    return '<text x="%s" y="%s" font-size="%s" font-weight="%s" fill="%s" text-anchor="%s">%s</text>' % (x, y, size, weight, fill, anchor, s)

def rect(x, y, w, h, fill, stroke="#86a28f", r=8):
    return '<rect x="%s" y="%s" width="%s" height="%s" rx="%s" fill="%s" stroke="%s" stroke-width="1.5"/>' % (x, y, w, h, r, fill, stroke)

def slots(items, total=None):
    """Helyek módszere: [(lehetőségek, felirat)] – HTML, telefonon is olvasható."""
    s = "<i>·</i>".join('<span class="slot"><b>%s</b><small>%s</small></span>' % it for it in items)
    if total is not None:
        s += "<i>=</i><strong>%s</strong>" % total
    return '<div class="slots">%s</div>' % s

def tree_svg(node, label, w=340):
    """node = (felirat, [gyerekek])"""
    leaves = []
    def layout(n, d):
        lab, kids = n
        if not kids:
            y = 18 + len(leaves) * 27
            leaves.append(y)
            return (lab, d, y, [])
        ch = [layout(k, d + 1) for k in kids]
        return (lab, d, (ch[0][2] + ch[-1][2]) / 2, ch)
    root = layout(node, 0)
    def depth(n):
        return max([n[1]] + [depth(c) for c in n[3]])
    D = depth(root) or 1
    step = (w - 70) / D
    edges, nodes = [], []
    def draw(n):
        x = 30 + n[1] * step
        for c in n[3]:
            cx = 30 + c[1] * step
            edges.append('<path d="M%.0f %.0f C%.0f %.0f %.0f %.0f %.0f %.0f" fill="none" stroke="#8ea797" stroke-width="1.8"/>'
                         % (x, n[2], (x + cx) / 2, n[2], (x + cx) / 2, c[2], cx, c[2]))
            draw(c)
        wid = max(26, 10 + 8.5 * len(n[0]))
        nodes.append(rect(x - wid / 2, n[2] - 11, wid, 22, "#fffef9", r=6) + text(x, n[2] + 4.5, n[0]))
    draw(root)
    return svg(w, int(18 + len(leaves) * 27), "".join(edges) + "".join(nodes), label)

def table(head, rows):
    return ('<div class="tablewrap"><table><tr>%s</tr>%s</table></div>'
            % ("".join("<th>%s</th>" % h for h in head),
               "".join("<tr>%s</tr>" % "".join("<td>%s</td>" % c for c in r) for r in rows)))

def binom(n, k):
    return '<span class="binom"><i><span>%s</span><span>%s</span></i></span>' % (n, k)

def frac(a, b):
    return '<span class="frac"><span>%s</span><span>%s</span></span>' % (a, b)

# ---------- szerkezeti elemek ----------
def card(cap, body, tag="", cls="", attrs=""):
    t = "<em>%s</em>" % tag if tag else ""
    return '<div class="card %s" %s><div class="cap"><span>%s</span>%s</div><div class="body">%s</div></div>' % (cls, attrs, cap, t, body)

def fold(title, body, adv=False):
    return '<details%s><summary><span>%s</span></summary><div>%s</div></details>' % (' class="adv"' if adv else "", title, body)

def adv(title, body):
    return fold(title, body, True)

def note(title, body, kind=""):
    return '<div class="note %s"><h4>%s</h4><p>%s</p></div>' % (kind, title, body)

def ask(q, answer, why, label="Válaszom"):
    """Azonnal ellenőrzött kérdés a tananyag közben."""
    return ('<div class="ask" data-answer="%d"><p>%s</p><form class="row" autocomplete="off"><input type="text" inputmode="numeric" size="8" placeholder="szám" aria-label="%s">'
            '<button class="btn primary">Ellenőrzés</button></form><p class="msg" aria-live="polite"></p><template>%s</template></div>' % (answer, q, label, why))

def choose(q, opts):
    """opts: [(szöveg, jó-e, visszajelzés)]"""
    assert sum(1 for o in opts if o[1]) == 1, q
    bs = "".join('<button type="button" class="btn" data-ok="%d" data-fb="%s">%s</button>' % (int(o[1]), esc(o[2]), o[0]) for o in opts)
    return '<div class="choose"><p>%s</p><div class="opts">%s</div><p class="msg" aria-live="polite"></p></div>' % (q, bs)

def reveal(title, steps):
    """Lépésenként felfedhető gondolatmenet."""
    return ('<div class="card reveal"><div class="cap"><span>%s</span><em>Lépésről lépésre</em></div><div class="body"><ol class="steps">%s</ol>'
            '<div class="row"><button type="button" class="btn primary next">Következő lépés</button></div></div></div>' % (title, "".join("<li>%s</li>" % s for s in steps)))

def guess(key, q):
    return '<div class="row"><label for="%s">%s</label><input type="text" id="%s" class="guess" data-key="%s" inputmode="numeric" size="6"></div>' % (key, q, key, key)

def guesscheck(key, answer):
    return '<p class="msg guesscheck" data-key="%s" data-answer="%d"></p>' % (key, answer)

def collector(key, items, length, rep=False, order=True, title="Gyűjtőlabor", tag="Próbáld ki", intro=""):
    body = '<p>%s</p><div class="coll" data-key="%s" data-items="%s" data-len="%d" data-rep="%d" data-order="%d"></div>' % (
        intro, key, esc(json.dumps(items, ensure_ascii=False)), length, int(rep), int(order))
    return card(title, body, tag)

# ---------- mintapéldák ----------
def ex(title, tag, task, steps, result, mistake, fig="", exam="", extra=""):
    return dict(title=title, tag=tag, task=task, steps=steps, result=result, mistake=mistake, fig=fig, exam=exam, extra=extra)

def examples(lst):
    out = []
    for i, x in enumerate(lst, 1):
        e = '<span class="tag exam">%s</span>' % x["exam"] if x["exam"] else ""
        sol = x["fig"] + "<ol class='steps'>%s</ol><p class='eq'>%s</p>" % ("".join("<li>%s</li>" % s for s in x["steps"]), x["result"])
        sol += "<div class='note warm'><h4>Itt szoktak hibázni</h4><p>%s</p></div>" % x["mistake"]
        out.append('<article class="card ex"><div class="body"><span class="tag">Mintapélda %d · %s</span>%s<h3>%s</h3><p>%s</p>%s%s</div></article>'
                   % (i, x["tag"], e, x["title"], x["task"], fold("Először te! Utána nyisd ki a megoldást", sol), x["extra"]))
    return "".join(out)

# ---------- gyakorló ----------
LEVELS = ["Alapozás", "Alkalmazás", "Visszafelé", "Kihívás"]

def check_problems(mod, P):
    titles = set()
    for p in P:
        lvl, title, task, ans, chk, hints, sol, mist, other, wrong = p
        assert ans == chk, (mod, title, ans, chk)
        assert len(hints.split("|")) == 3, (mod, title, "3 tipp kell")
        assert ans not in wrong, (mod, title, "a jó válasz a hibásak között")
        assert title not in titles, (mod, title)
        titles.add(title)

def practice(mod, P, levels=LEVELS):
    check_problems(mod, P)
    out = ['<div class="filters row" data-levels="%s"></div><p class="msg pracScore"></p>' % esc(json.dumps(levels, ensure_ascii=False))]
    for i, p in enumerate(P):
        lvl, title, task, ans, _, hints, sol, mist, other, wrong = p
        pid = "%s:%d" % (mod, i)
        w = esc(json.dumps({str(k): v for k, v in wrong.items()}, ensure_ascii=False))
        body = ('<span class="tag">%s · %d. feladat</span><h4>%s</h4><p>%s</p>'
                '<form class="row" autocomplete="off"><label for="%s-p%d">Válaszom:</label><input type="text" id="%s-p%d" inputmode="numeric" placeholder="szám"><button class="btn primary">Ellenőrzés</button>'
                '<button type="button" class="btn warm hintbtn">Segítséget kérek (0/3)</button></form><p class="msg" aria-live="polite"></p><ol class="hints"></ol>'
                % (levels[lvl], i + 1, title, task, mod, i, mod, i))
        body += '<template>%s</template>' % "".join("<li>%s</li>" % h for h in hints.split("|"))
        extra = ""
        if mist:
            extra += "<div class='note warm'><h4>Tipikus hiba</h4><p>%s</p></div>" % mist
        if other:
            extra += "<div class='note'><h4>Ellenőrzés más úton</h4><p>%s</p></div>" % other
        body += fold("Részletes megoldás", "<p>Eredmény: <b>%s</b></p><p>%s</p>%s" % (ans, sol, extra))
        out.append('<article class="card prac" id="%s-f%d" data-level="%d" data-id="%s" data-answer="%d" data-wrong="%s"><div class="body">%s</div></article>' % (mod, i + 1, lvl, pid, ans, w, body))
    return "".join(out)

# ---------- tudáspróba ----------
def quiz(mod, Q, skills, where, praise="Hibátlan! Mehet a következő modul."):
    out = []
    for i, (skill, q, opts, ans, expl) in enumerate(Q):
        assert 0 <= skill < len(skills), (mod, q)
        name = "%s-q%d" % (mod, i)
        head = '<fieldset data-skill="%d"' % skill
        if opts is None:
            out.append(head + ' data-answer="%d"><legend>%d. kérdés</legend><p>%s</p><div class="row"><input type="text" inputmode="numeric" id="%s" aria-label="Válasz a(z) %d. kérdésre" placeholder="szám" autocomplete="off"></div><template>%s</template><div class="fb" hidden></div></fieldset>' % (ans, i + 1, q, name, i + 1, expl))
        else:
            n = len(opts)
            assert len(expl) == n and 0 <= ans < n, (mod, q)
            order = [(k + (i * 3 + i // 3 + 2)) % n for k in range(n)]
            labs = "".join('<label class="opt"><input type="radio" name="%s" value="%d" data-fb="%s"><span>%s</span></label>' % (name, k, esc(expl[k]), opts[k]) for k in order)
            out.append(head + ' data-answer="%d"><legend>%d. kérdés</legend><p>%s</p>%s<div class="fb" hidden></div></fieldset>' % (ans, i + 1, q, labs))
    return ('<form class="quiz" data-mod="%s" data-skills="%s" data-where="%s" data-praise="%s" autocomplete="off">%s<div class="row"><button class="btn primary">Kiértékelés</button><button type="button" class="btn quizReset">Újrakezdés</button></div></form><div class="quizResult" aria-live="polite"></div>'
            % (mod, esc(json.dumps(skills, ensure_ascii=False)), esc(json.dumps(where)), esc(praise), "".join(out)))

def bughunt(B):
    out = []
    for i, (title, task, lines, bad, why, fix) in enumerate(B):
        assert 0 <= bad < len(lines), title
        ls = "".join('<li><button type="button" class="btn" data-k="%d"><b>%d.</b><span>%s</span></button></li>' % (k, k + 1, s) for k, s in enumerate(lines))
        out.append('<div class="card bug" data-bad="%d"><div class="cap"><span>%d. eset · %s</span><em>Hol a hiba?</em></div><div class="body"><p>%s</p><ol>%s</ol><p class="msg" aria-live="polite">Kattints arra a sorra, ahol a gondolatmenet először elromlik.</p><div class="note" hidden><h4>Mi történt?</h4><p>%s</p><p><b>Helyesen:</b> %s</p></div></div></div>' % (bad, i + 1, title, task, ls, why, fix))
    return "".join(out)

def chapter(slug, nav, title, lead, body):
    return dict(slug=slug, nav=nav, title=title, lead=lead, body=body)

def std_chapters(mod, E, B, P, Q, skills, where, qtime=15, intro_ex="", praise=None):
    """A minden modul végén azonos négy fejezet."""
    return [
        chapter("peldak", "Mintapéldák", "Mintapéldák", intro_ex or "Olvasd el a feladatot, próbáld meg papíron, és csak utána nyisd ki a megoldást.", examples(E)),
        chapter("hibak", "Hibakereső", "Hibakereső", "Minden „diákmegoldás” meggyőzően hangzik. Keresd meg azt a sort, ahol először elromlik.", bughunt(B)),
        chapter("gyakorlas", "Gyakorlás", "Feladatgyűjtemény", "%d feladat négy csoportban. A tippek egymásra épülnek: annyit kérj, amennyi kell." % len(P), practice(mod, P)),
        chapter("proba", "Tudáspróba", "Tudáspróba", "%d kérdés, kérdésenként 1 pont, nagyjából %d perc. Segítség nélkül dolgozz." % (len(Q), qtime),
                quiz(mod, Q, skills, ["%s-%s" % (mod, w) for w in where], praise or "Hibátlan! Mehet a következő modul.")
                + note("Hogy tartósan megmaradjon", "Néhány nap múlva töltsd ki újra a tudáspróbát, és oldj meg a gyűjteményből vegyesen öt olyan feladatot, amelyet még nem láttál.")),
    ]

def ndistinct(s):
    """Különböző átrendezések száma rekurzív leszámlálással (nem képlettel)."""
    from functools import lru_cache
    @lru_cache(None)
    def go(counts):
        if not any(counts):
            return 1
        return sum(go(counts[:i] + (c - 1,) + counts[i + 1:]) for i, c in enumerate(counts) if c)
    return go(tuple(s.count(ch) for ch in sorted(set(s))))

def blocks(items):
    """Egymás mellé rakott elemek / összeragasztott blokkok ábrája. items: szöveg vagy lista (blokk)."""
    def one(t, c):
        return '<span class="tok big" style="background:%s">%s</span>' % (c, t)
    cols = ["#f4b184", "#a9d0bd", "#c9bbe4", "#f2d58a", "#b9cfe6", "#e8a0a8", "#c6d99a"]
    out, k = "", 0
    for it in items:
        if isinstance(it, list):
            inner = ""
            for t in it:
                inner += one(t, cols[k % 7]); k += 1
            out += '<span class="blk">%s</span>' % inner
        else:
            out += one(it, cols[k % 7]); k += 1
    return '<div class="blkrow">%s</div>' % out
