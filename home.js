/* Начална страница: интерактивният прозорец в заглавната част.
   Три примера (Python, HTML, Excel) – кодът и графиката се сменят сами на няколко секунди
   или при клик върху раздел. При „намалено движение“ не се сменят сами. */
(function () {
  var mock = document.getElementById('mock');
  if (!mock) return;
  var codeEl = document.getElementById('mockCode'),
      titleEl = document.getElementById('mockTitle'),
      bars = document.querySelectorAll('#mockBars i'),
      xEl = document.getElementById('mockX'),
      tabs = mock.querySelectorAll('.mock-tabs button');

  // k – ключова дума, s – низ, f – функция, c – коментар, t – таг, a – атрибут, n – число
  var EX = [
    { code: [
        '<span class="c"># среден успех по класове</span>',
        '<span class="k">import</span> pandas <span class="k">as</span> pd',
        'df = pd.<span class="f">read_csv</span>(<span class="s">"uspeh.csv"</span>)',
        'sr = df.<span class="f">groupby</span>(<span class="s">"клас"</span>)[<span class="s">"успех"</span>]',
        'sr.<span class="f">mean</span>().<span class="f">plot</span>(kind=<span class="s">"bar"</span>)'
      ], title: 'Среден успех по класове', x: ['8', '9', '10', '11', '12'], v: [62, 74, 68, 86, 92] },
    { code: [
        '<span class="t">&lt;h1</span> <span class="a">class</span>=<span class="s">"title"</span><span class="t">&gt;</span>Здравей!<span class="t">&lt;/h1&gt;</span>',
        '<span class="t">&lt;p&gt;</span>Моят първи сайт<span class="t">&lt;/p&gt;</span>',
        '<span class="t">&lt;style&gt;</span>',
        '  .title { <span class="a">color</span>: <span class="n">#EA580C</span>; }',
        '<span class="t">&lt;/style&gt;</span>'
      ], title: 'Посещения на сайта', x: ['пн', 'вт', 'ср', 'чт', 'пт'], v: [40, 58, 52, 80, 96] },
    { code: [
        '<span class="c">\' оценки в колона B</span>',
        '<span class="f">=AVERAGE</span>(B2:B29)',
        '<span class="f">=COUNTIF</span>(B2:B29;<span class="s">"&gt;=5,50"</span>)',
        '<span class="f">=IF</span>(B2&gt;=<span class="n">5,50</span>;<span class="s">"Отличен"</span>;<span class="s">""</span>)',
        '<span class="f">=MAX</span>(B2:B29)'
      ], title: 'Оценки в класа', x: ['2', '3', '4', '5', '6'], v: [14, 30, 64, 90, 72] }
  ];

  var cur = -1, timer = null;
  function show(i) {
    if (i === cur) return;
    cur = i;
    var e = EX[i];
    codeEl.innerHTML = e.code.map(function (l, n) {
      return '<span class="ln" style="--d:' + (n * 70) + 'ms"><span class="no">' + (n + 1) + '</span>' + l + '</span>';
    }).join('') + '<span class="cursor"></span>';
    titleEl.textContent = e.title;
    xEl.innerHTML = e.x.map(function (t) { return '<span>' + t + '</span>'; }).join('');
    for (var b = 0; b < bars.length; b++) bars[b].style.height = e.v[b] + '%';
    for (var t = 0; t < tabs.length; t++) {
      tabs[t].classList.toggle('on', t === i);
      tabs[t].setAttribute('aria-selected', t === i ? 'true' : 'false');
    }
  }
  var still = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  function auto() { if (!still) timer = setInterval(function () { show((cur + 1) % EX.length); }, 4500); }

  for (var t = 0; t < tabs.length; t++) {
    tabs[t].addEventListener('click', function () {
      clearInterval(timer); show(+this.dataset.t);
    });
  }
  // стълбчетата растат от нула при зареждане
  for (var b = 0; b < bars.length; b++) bars[b].style.height = '4%';
  requestAnimationFrame(function () { setTimeout(function () { show(0); auto(); }, 60); });

  // лек 3D наклон на прозореца при движение на мишката
  var vis = mock.parentNode;
  if (!still && window.matchMedia && matchMedia('(hover: hover)').matches) {
    vis.addEventListener('mousemove', function (ev) {
      var r = vis.getBoundingClientRect(),
          x = (ev.clientX - r.left) / r.width - .5,
          y = (ev.clientY - r.top) / r.height - .5;
      mock.style.transform = 'perspective(1200px) rotateY(' + (x * 6) + 'deg) rotateX(' + (-y * 6) + 'deg)';
    });
    vis.addEventListener('mouseleave', function () { mock.style.transform = ''; });
  }
})();

/* Падащо меню „Курсове“ в горната лента – всички класове и модули, за да не се превърта до картите.
   Списъкът е тук; при нов курс го добави и в site-top.js (хранилището uroci). */
(function () {
  var btn = document.getElementById('ddBtn'), box = document.getElementById('navDd');
  if (!btn || !box) return;
  var U = 'https://itzona.github.io/uroci/';
  var L = [
    ['6', 'КМИТ', 'Работа с графични изображения', '6-klas/', 'c-fuchsia'],
    ['7', 'КМИТ', 'Таблици и Python', '7-klas/', 'c-indigo'],
    ['9', 'Информационни технологии', 'Мрежи, Python, проект в екип', '9-klas/', 'c-blue'],
    ['10', 'Информационни технологии', 'Информация, програмиране и ИИ', '10-klas/', 'c-green'],
    ['11', 'Обработка и анализ на данни', 'Модул 1', '11-klas/danni/', 'c-teal'],
    ['11', 'Мултимедия', 'Модул 2', '11-klas/multimedia/', 'c-orange'],
    ['11', 'Интерактивни презентации', 'ИУЧ', 'interaktivni/11-klas.html', 'c-sky'],
    ['12', 'Уеб дизайн', 'Модул 3', '12-klas/web/', 'c-purple'],
    ['12', 'Решаване на проблеми с ИКТ', 'Модул 4', '12-klas/ikt/', 'c-rose'],
    ['12', 'Интерактивни презентации', 'ИУЧ', 'interaktivni/', 'c-indigo']
  ];
  var p = document.createElement('div');
  p.className = 'dd-panel'; p.id = 'ddPanel'; p.hidden = true;
  p.innerHTML = L.map(function (r) {
    return '<a class="dd-item ' + r[4] + '" href="' + U + r[3] + '"><span class="dd-num">' + r[0] + '<i>клас</i></span><span>' + r[1] + '<small>' + r[2] + '</small></span></a>';
  }).join('') + '<a class="dd-all" href="#uroci">Всички курсове</a>';
  // панелът е спрямо цялата лента (вдясно), за да се събира и на телефон
  box.closest('.header-inner').appendChild(p);
  function set(o) { p.hidden = !o; btn.setAttribute('aria-expanded', o ? 'true' : 'false'); }
  btn.addEventListener('click', function (e) { e.preventDefault(); set(p.hidden); });
  p.addEventListener('click', function (e) { if (e.target.closest('a')) set(false); });
  document.addEventListener('click', function (e) { if (!p.hidden && !p.contains(e.target) && !btn.contains(e.target)) set(false); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !p.hidden) { set(false); btn.focus(); } });
})();
