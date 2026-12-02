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
