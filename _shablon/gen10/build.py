import json, sys, importlib, os
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "..", "10-klas", "it", "")
sys.path.insert(0, HERE)
V_CSS = "20261214d"
HEAD = """<!DOCTYPE html>
<html lang="bg">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{ttl} – Информационни технологии, 10 клас</title>
<link rel="icon" type="image/svg+xml" href="../../icons/10-klas.svg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Nunito:wght@600;800;900&family=Nunito+Sans:wght@400;600;700&display=swap" rel="stylesheet">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;700&family=JetBrains+Mono:wght@700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../../interaktivni/ip-urok.css?v=20261213p">
<link rel="stylesheet" href="../../interaktivni/mk.css?v=20261230">
<link rel="stylesheet" href="it.css?v={vcss}">
<link rel="stylesheet" href="../../footer.css?v=20261128">
</head>
<body class="{cls}">
<script src="../../site-top.js?v=20261215e"></script>

<header class="hero {cls}">
  <div class="wrap">
    <div>
      <span class="tag">{tag}</span>
      <h1>{title}</h1>
      <p>{desc}</p>
    </div>
    <div class="hart" aria-hidden="true"><div class="big">{big}</div>{words}</div>
  </div>
</header>

<nav aria-label="Съдържание">
  <div class="wrap">
    {nav}
  </div>
</nav>

<main>
"""
POS = [("8%","10%"),("66%","4%"),("2%","72%"),("70%","80%"),("74%","40%"),("0%","40%")]
TEST = """<section class="band alt" id="test">
  <div class="wrap" style="max-width:820px">
    <h2>Тест: провери знанията си</h2>
    <p class="muted">{n} въпроса. Избери отговор на всеки и натисни „Провери“. Под всеки въпрос ще видиш обяснение.</p>
    <form id="quiz" style="margin-top:18px"></form>
    <div class="row"><button class="btn" id="check" type="button">Провери</button><button class="btn ghost" id="again" type="button">Започни отначало</button><span id="score" aria-live="polite"></span></div>
  </div>
</section>
"""
FOOT = """</main>

<section class="band"><div class="wrap pager">{prev}{next}</div><p class="note" style="text-align:center;margin:18px auto 0;max-width:none">Изгледите на програмите и сайтовете са схематични – бутоните може леко да се различават.</p></section>

<footer class="site-footer">
  <div class="sf-inner">
    <div class="sf-top">
      <div class="sf-brand">
        <div class="sf-logo" aria-hidden="true">&lt;/&gt;</div>
        <div class="sf-brand-text">
          <div class="sf-name">IT Зона</div>
          <div class="sf-tagline">Образователен портал по информационни технологии</div>
        </div>
      </div>
      <ul class="sf-links" aria-label="Навигация във футъра">
        <li><a href="https://itzona.github.io/">Начало</a></li>
        <li><a href="../../6-klas/index.html">6. клас</a></li>
        <li><a href="../../7-klas/index.html">7. клас</a></li>
        <li><a href="../../9-klas/index.html">9. клас</a></li>
        <li><a href="../../10-klas/index.html">10. клас</a></li>
        <li><a href="../../11-klas/index.html">11. клас</a></li>
        <li><a href="../../12-klas/index.html">12. клас</a></li>
      </ul>
    </div>
    <div class="sf-copy">© 2026 IT Зона · Учебни материали с образователна цел</div>
  </div>
</footer>

<script>const CUR={cur};</script>
<script src="it.js?v={vjs}"></script>
<script src="../../interaktivni/mk.js?v=20261230"></script>
<script>
/* „Покажи отговора“ в задачите */
document.querySelector("main").addEventListener("click",e=>{{const b=e.target.closest(".task .tg");if(!b)return;const a=b.parentElement.querySelector(".ans");a.hidden=!a.hidden;b.textContent=a.hidden?"Покажи отговора":"Скрий отговора";b.setAttribute("aria-expanded",!a.hidden)}});
{{
{js}
IT.init();MK.init();
}}
</script>
<script>
const QUIZ={quiz};
</script>
<script src="../../interaktivni/ip-urok.js?v=20261127"></script>
<script src="../../totop.js?v=20261202c" defer></script>
</body>
</html>
"""
def pager(p, cls):
    if not p: return ""
    f, small, t = p
    return f'<a{" class=\"nx\"" if cls else ""} href="{f}"><small>{small}</small>{t}</a>'
def build(name):
    m = importlib.import_module(name)
    M = m.META
    words = "".join(f'<span class="w" style="left:{POS[i][0]};top:{POS[i][1]}">{w}</span>' for i, w in enumerate(M["words"]))
    nav = "".join(f'<a href="#{a}">{b}</a>' for a, b in M["nav"]) + '<a href="#test">Тест</a>'
    h = HEAD.format(ttl=M["ttl"], vcss=V_CSS, cls=M["cls"], tag=M["tag"], title=M["title"], desc=M["desc"], big=M["big"], words=words, nav=nav)
    h += m.MAIN.strip("\n") + "\n" + TEST.format(n=len(m.QUIZ))
    h += FOOT.format(prev=pager(M.get("prev"), 0), next=pager(M.get("next"), 1), cur=M["cur"], vjs=M.get("vjs", "20261214d"), js=m.JS.strip("\n"), quiz=json.dumps(__import__("qmix").mix(m.QUIZ), ensure_ascii=False))
    open(OUT + M["file"], "w").write(h)
    print("ok", M["file"])
    return M["file"]
def bg(f):
    """преводи и речник (bg.py); в урок 5 „Преглед“ е View, не Review"""
    import subprocess
    subprocess.run([sys.executable, os.path.join(HERE, "..", "gen", "bg.py"), OUT + f], check=True)
    if f.startswith("urok-05"):
        s = open(OUT + f).read()
        s = s.replace('<span class="tr" lang="en">(Review)</span>', '<span class="tr" lang="en">(View)</span>').replace('<td lang="en">Review</td><td>Преглед</td>', '<td lang="en">View</td><td>Преглед</td>')
        open(OUT + f, "w").write(s)
names = sys.argv[1:] or sorted((x[:-3] for x in os.listdir(HERE) if x[0] == "L" and x.endswith(".py")), key=lambda x: int(x[1:]))
for a in names:
    bg(build(a))
