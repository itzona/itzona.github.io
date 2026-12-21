/* Модул „Компютърно моделиране и информационни технологии – 6. клас“ (по съдържанието на учебника).
   Преди този файл страницата задава CUR – номер на урока (индекс в P), -1 за началната страница.
   Тук са: менюто (всички раздели; неразработените уроци са със знак „скоро“), оцветяване на Python код,
   упражнения (classify, order), проследяване на код (trace), Python в браузъра (Pyodide)
   и K7 – мини електронна таблица (сортиране, търсене и замяна, формули) и диаграми.
   Нов урок: добави го в P (файл, заглавие, етикет) – вместо "" сложи името на файла. */
const G=[
 {n:"Операционна система",full:"Операционна система и носители на информация",r:[0,1,2,3,4]},
 {n:"Текстообработка",full:"Компютърна текстообработка",r:[5,6,7,8,9,10,11]},
 {n:"Таблични данни",full:"Обработка на таблични данни",r:[12,13,14,15,16,17]},
 {n:"Графични изображения",full:"Работа с графични изображения",r:[18,19,50,20,21,22,23]},
 {n:"Презентация",full:"Компютърна презентация",r:[24,25,26,27,28,29]},
 {n:"Интернет",full:"Интернет и интегриране на дейности",r:[30,31,32,33,34]},
 {n:"Python",full:"Компютърно моделиране – вариант 1: Python",r:[35,36,37,38,39,40,41,42]},
 {n:"JavaScript",full:"Компютърно моделиране – вариант 2: JavaScript",r:[35,43,44,45,46,47,42]},
 {n:"Обобщение",full:"Какво научихте в 6. клас",r:[48,49]}];
/* [файл ("" – урокът още не е готов), заглавие, етикет в менюто] */
const P=[
 ["","Основни единици за измерване на информация","1"],
 ["","Операционна система","2"],
 ["","Операционна система (упражнение)","3"],
 ["","Носители на информация и файлови формати","4"],
 ["","Тест: Операционна система и носители на информация","Т"],
 ["","Въвеждане на текст, съдържащ специални знаци и символи","5"],
 ["","Вмъкване и форматиране на графични изображения от библиотека и файл","6"],
 ["","Въвеждане на текст. Вмъкване и форматиране на изображение (упражнение)","7"],
 ["","Търсене и замяна на текст. Търсене и получаване на помощна информация","8"],
 ["","Форматиране на страница. Отпечатване на текстов документ","9"],
 ["","Компютърна текстообработка (упражнение)","10"],
 ["","Тест: Компютърна текстообработка","Т"],
 ["","Създаване на таблица по модел с данни от различен тип. Формат на представяне на данните","11"],
 ["","Формули за извършване на аритметични действия с въведените данни. Функции: сумиране, средноаритметично, максимум и минимум","12"],
 ["","Създаване на таблица по модел с данни от различен тип. Използване на формули и функции (упражнение)","13"],
 ["","Отпечатване на таблица и на отделни части от нея","14"],
 ["","Обработка на таблични данни (упражнение)","15"],
 ["","Тест: Обработка на таблични данни","Т"],
 ["urok-16-formati-na-izobrazheniya.html","Основни файлови формати при създаване и обработка на изображения","16"],
 ["koledna-rabotilnica.html","Коледна работилница","★"],
 ["urok-17-digitalizirane.html","Дигитализиране на изображение чрез смартфон, скенер или цифров фотоапарат. Обработване и запазване на изображение","17"],
 ["urok-18-instrumenti.html","Инструменти за промяна на графично изображение: ориентация, контраст, осветеност, разделителна способност","18"],
 ["urok-19-izobrazheniya-uprazhnenie.html","Работа с графични изображения (упражнение)","19"],
 ["test-grafichni-izobrazheniya.html","Тест: Работа с графични изображения","Т"],
 ["","Използване на звукови файлове и звукови ефекти. Настройки на дизайна","20"],
 ["","Анимационни ефекти и времетраене на слайд","21"],
 ["","Запазване на презентация в различни файлови формати","22"],
 ["","Представяне на презентация пред публика","23"],
 ["","Компютърна презентация (упражнение)","24"],
 ["","Тест: Компютърна презентация","Т"],
 ["","Същност на глобалната мрежа интернет. Основни начини за достъп до интернет","25"],
 ["","Средства за комуникация в реално време. Правила за сигурност на децата в интернет","26"],
 ["","Търсене на материали по зададена тема на български и на чужд език. Авторски права по отношение на информация, публикувана в интернет","27"],
 ["","Интернет и интегриране на дейности (упражнение)","28"],
 ["","Тест: Интернет и интегриране на дейности","Т"],
 ["","Преминаване от език с блоково програмиране към скриптов текстов език","29"],
 ["","Език за програмиране Python","30"],
 ["","Реализиране на линеен и разклонен алгоритъм","31"],
 ["","Реализиране на цикличен алгоритъм","32"],
 ["","Създаване на компютърен герой и програмиране на състоянието му","33"],
 ["","Създаване на компютърен герой и програмиране на състоянието му (упражнение)","34"],
 ["","Създаване на анимация със скриптов текстов език (проекти)","35"],
 ["","Тест: Компютърно моделиране","Т"],
 ["","Език за програмиране JavaScript","36"],
 ["","Реализиране на линеен и разклонен алгоритъм","37"],
 ["","Реализиране на цикличен алгоритъм","38"],
 ["","Функция","39"],
 ["","Създаване на анимация със скриптов текстов език. Проекти","40"],
 ["","Какво научихте в 6. клас (обобщение)","О"],
 ["","Какво научихте в 6. клас (тест)","Т"],
 ["koledna-misiya.html","Коледна мисия: Спаси Коледа (игра)","★"]];
const cur=typeof CUR=="number"?CUR:-1;
/* KBASE – път до папката kmit/ от началната страница на класа (6-klas/index.html задава "kmit/"). */
const B=typeof KBASE=="string"?KBASE:"";
/* go(-1) – към началната страница на 6. клас, go(i) – към урок i */
function go(i){location.href=i<0||!P[i]||!P[i][0]?(B?"index.html":"../index.html"):B+P[i][0]}
/* ---------- меню ---------- */
let og=-1;
function tg(g,e){e.stopPropagation();og=og==g?-1:g;nav()}
document.addEventListener("click",e=>{if(e.target.closest&&e.target.closest(".menu a"))return;if(og!=-1){og=-1;nav()}});
document.addEventListener("keydown",e=>{if(e.key=="Escape"&&og!=-1){og=-1;nav()}});
const items=g=>g.r.map(i=>P[i][0]?`<a class="${i==cur?'on':''}" href="${B+P[i][0]}"${i==cur?' aria-current="page"':''}><span class="n">${P[i][2]}</span><span class="t">${P[i][1]}</span></a>`:`<a class="soon" aria-disabled="true" tabindex="-1"><span class="n">${P[i][2]}</span><span class="t">${P[i][1]}</span><span class="sn">скоро</span></a>`).join("");
(()=>{const s=document.createElement("style");s.textContent=`.menu a.soon{opacity:.55;cursor:default;pointer-events:none}.menu a .sn{margin-left:auto;flex:none;font-size:11px;font-weight:700;text-transform:uppercase;letter-spacing:.04em;padding:2px 8px;border-radius:99px;background:#eef0f4;color:#6b7280;align-self:center}`;document.head.appendChild(s)})();
function navIndex(){
  document.getElementById("nav").innerHTML='<a class="grp home" href="/"><svg class="ln" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" style="vertical-align:-3px;margin-right:6px"><path d="M3 11 12 4l9 7"/><path d="M5 10v10h14V10"/><path d="M10 20v-5h4v5"/></svg>Начало</a>'+G.map((g,gi)=>
    `<div class="dd"><button class="grp ${g.r.includes(cur)?'on':''}" onclick="tg(${gi},event)" aria-expanded="${og==gi}">${g.n} ▾</button><div class="menu" style="display:${og==gi?'block':'none'}"><div class="mh">${g.full}</div>${items(g)}</div></div>`).join("");
}
function navLesson(){
  let bar=document.getElementById("itzbar");
  if(!bar){
    const st=document.createElement("style");
    st.textContent=`#itzbar{background:var(--card);border-bottom:1px solid var(--line);font-family:Inter,Manrope,system-ui,sans-serif;position:relative;z-index:20}
#itzbar .itzb-in{max-width:1140px;margin:0 auto;padding:8px max(5vw,16px);display:flex;flex-wrap:wrap;gap:6px;align-items:center}
#itzbar .itzb-g{font-family:inherit;font-weight:700;font-size:14px;line-height:1;color:var(--ink);background:none;border:1px solid var(--line);border-radius:9px;padding:10px 14px;min-height:40px;cursor:pointer;text-decoration:none;display:inline-flex;align-items:center;gap:6px}
#itzbar .itzb-g:hover{background:var(--line)}
#itzbar .itzb-g.on{background:var(--acc);border-color:var(--acc);color:#fff}
#itzbar .itzb-dd{position:relative}
#itzbar .menu{position:absolute;top:calc(100% + 6px);left:0;width:min(440px,calc(100vw - 32px));background:var(--card);border:1px solid var(--line);border-radius:12px;padding:6px;box-shadow:0 14px 34px -14px rgba(0,0,0,.35);max-height:70vh;overflow:auto}
#itzbar .mh{padding:8px 12px 6px;font-size:12px;color:var(--mute);font-weight:700;border-bottom:1px solid var(--line);margin-bottom:4px}
#itzbar .menu a{display:flex;gap:8px;padding:9px 12px;border-radius:8px;color:var(--ink);text-decoration:none;font-size:14px;line-height:1.35}
#itzbar .menu a:hover{background:var(--line)}
#itzbar .menu a.on{color:var(--acc);font-weight:700}
#itzbar .menu .n{flex:0 0 1.8em;color:var(--mute)}
#itzbar .menu a.soon{color:var(--mute);cursor:default}#itzbar .menu a.soon:hover{background:none}
@media(max-width:600px){#itzbar .itzb-dd{position:static}#itzbar .menu{left:16px;right:16px;width:auto}}`;
    document.head.appendChild(st);
    bar=document.createElement("div");bar.id="itzbar";bar.setAttribute("role","navigation");bar.setAttribute("aria-label","Менюта на модула");
    document.body.prepend(bar);
    /* горна част: предметът и класът (както на началната страница, но без рисунките) */
    if(!window.ITZ_HDR){window.ITZ_HDR={title:"Компютърно моделиране и информационни технологии",sub:"6. клас",home:"../index.html",type:"data",base:"../../"};const hs=document.createElement("script");hs.src="../../lesson-hdr.js?v=20261201";document.head.appendChild(hs)}
    /* общият вид на уроците (urok-clean.css) и лентата със съдържанието */
    {const bs=document.createElement("script");bs.src="../../lesson-bg.js?v=20261216w";document.head.appendChild(bs)}
  }
  bar.innerHTML='<div class="itzb-in"><a class="itzb-g" href="/"><svg class="ln" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" style="vertical-align:-3px;margin-right:6px"><path d="M3 11 12 4l9 7"/><path d="M5 10v10h14V10"/><path d="M10 20v-5h4v5"/></svg></a><a class="itzb-g" href="../index.html">6. клас</a>'+G.map((g,gi)=>
    `<div class="itzb-dd"><button class="itzb-g ${g.r.includes(cur)?'on':''}" onclick="tg(${gi},event)" aria-expanded="${og==gi}">${g.n} ▾</button><div class="menu" style="display:${og==gi?'block':'none'}"><div class="mh">${g.full}</div>${items(g)}</div></div>`).join("")+'</div>';
}
function nav(){cur<0?navIndex():navLesson()}
nav();

const IT=(()=>{
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const esc=t=>String(t).replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
const shuffle=a=>{a=a.slice();for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a};

/* ---------- оцветяване на Python ---------- */
const KW=new Set("False None True and as assert break class continue def del elif else except finally for from global if import in is lambda nonlocal not or pass raise return try while with yield".split(" "));
const BI=new Set("print input int float str bool len range sum max min sorted round list dict set abs type enumerate zip open".split(" "));
function hl(s){let o='',i=0;
  while(i<s.length){const ch=s[i];
    if(ch=='#'){o+=`<span class="c">${esc(s.slice(i))}</span>`;break}
    if(ch=='"'||ch=="'"){let j=i+1;while(j<s.length&&s[j]!=ch){if(s[j]=='\\')j++;j++}let pre='';if(/[fFrR]$/.test(o.replace(/<[^>]*>/g,'').slice(-1))){}o+=`<span class="s">${esc(s.slice(i,j+1))}</span>`;i=j+1;continue}
    if(/[0-9]/.test(ch)&&!/[A-Za-z_0-9]/.test(s[i-1]||'')){let j=i;while(j<s.length&&/[0-9.]/.test(s[j]))j++;o+=`<span class="nm">${s.slice(i,j)}</span>`;i=j;continue}
    if(/[A-Za-z_Ѐ-ӿ]/.test(ch)){let j=i;while(j<s.length&&/[A-Za-z0-9_Ѐ-ӿ]/.test(s[j]))j++;const w=s.slice(i,j);
      o+=KW.has(w)?`<span class="k">${w}</span>`:BI.has(w)&&s[j]=='('?`<span class="bi">${w}</span>`:esc(w);i=j;continue}
    o+=esc(ch);i++}
  return o}
/* псевдокод: главните думи са ключови */
const PKW=/\b(НАЧАЛО|КРАЙ|ВЪВЕДИ|ИЗВЕДИ|АКО|ТО|ИНАЧЕ|КРАЙ_АКО|ДОКАТО|ПОВТАРЯЙ|КРАЙ_ДОКАТО|ЗА|ОТ|ДО|КРАЙ_ЗА|И|ИЛИ|НЕ)\b/g;
const hlp=s=>{const c=s.indexOf('//');const a=c<0?s:s.slice(0,c),b=c<0?'':s.slice(c);return esc(a).replace(/(„[^“]*“|"[^"]*")/g,'<span class="s">$1</span>').replace(/(^|[^\wА-я])(НАЧАЛО|КРАЙ_АКО|КРАЙ_ДОКАТО|КРАЙ_ЗА|КРАЙ|ВЪВЕДИ|ИЗВЕДИ|АКО|ТО|ИНАЧЕ|ДОКАТО|ЗА|ОТ|ДО|ИЛИ|НЕ|И)(?=$|[^\wА-я])/g,'$1<span class="k">$2</span>')+(b?`<span class="c">${esc(b)}</span>`:'')};

/* ---------- блокове с код: <pre class="pyc|psc" data-title> + по желание <ol class="lx"> ---------- */
function codes(){
  $$('pre.pyc,pre.psc').forEach(pre=>{
    const ps=pre.classList.contains('psc'),src=pre.textContent.replace(/^\n+/,'').replace(/\s+$/,''),lines=src.split('\n');
    const box=document.createElement('div');box.className='vba-box'+(ps?' pseudo':'');
    box.innerHTML=`<div class="hd"><span>${ps?'📝':'🐍'} ${esc(pre.dataset.title||(ps?'Псевдокод':'Python'))}</span><button type="button">📋 Копирай</button></div><div class="lines">${lines.map((l,i)=>`<div class="ln" data-n="${i+1}"><b>${i+1}</b><span>${(ps?hlp:hl)(l)||' '}</span></div>`).join('')}</div>`;
    const notes=pre.dataset.notes&&document.getElementById(pre.dataset.notes);
    pre.replaceWith(box);
    const cb=$('.hd button',box);cb.onclick=()=>{const ok=()=>{cb.textContent='✔ Копирано';setTimeout(()=>cb.textContent='📋 Копирай',1500)};if(navigator.clipboard)navigator.clipboard.writeText(src).then(ok,()=>{})};
    const ol=notes||box.nextElementSibling;
    if(ol&&ol.matches('ol.lx')){box.classList.add('has-notes');
      const lis=$$('li',ol),rng=li=>{const r=[];String(li.dataset.l).split(',').forEach(p=>{const[a,b]=p.split('-').map(Number);for(let n=a;n<=(b||a);n++)r.push(n)});return r};
      const mark=li=>{lis.forEach(x=>x.classList.toggle('on',x==li));const r=li?rng(li):[];$$('.ln',box).forEach(l=>l.classList.toggle('on',r.includes(+l.dataset.n)))};
      lis.forEach(li=>{li.tabIndex=0;li.onclick=()=>mark(li);li.onkeydown=e=>{if(e.key=='Enter'||e.key==' '){e.preventDefault();mark(li)}}});
      $$('.ln',box).forEach(l=>l.onclick=()=>{const li=lis.find(x=>rng(x).includes(+l.dataset.n));mark(li||null)})}
  });
}

/* ---------- разпредели в групи ---------- */
function classify(id,o){const el=document.getElementById(id);if(!el)return;
  let sel=null,done=0,right=0;const items=shuffle(o.items.map((x,i)=>({t:x[0],c:x[1],w:x[2]||'',i})));
  el.classList.add('cls');
  el.innerHTML=`<p class="note">${o.hint||'Щракни върху карта, после върху групата, в която мислиш, че принадлежи.'}</p><div class="pool">${items.map(x=>`<button type="button" class="chip" data-i="${x.i}">${esc(x.t)}</button>`).join('')}</div>
  <div class="cats" style="--n:${o.cats.length}">${o.cats.map((c,k)=>`<div class="cat" data-k="${k}" tabindex="0" role="button" aria-label="Група ${esc(c)}"><h4>${c}</h4><div class="in"></div></div>`).join('')}</div>
  <div class="fbk" aria-live="polite"></div><div class="row"><span class="score"></span><button type="button" class="btn ghost again">↺ Отначало</button></div>`;
  const fb=$('.fbk',el),sc=$('.score',el);
  const upd=()=>sc.textContent=`Верни: ${right} от ${done}${done==items.length?(right==items.length?' 🎉 Отлично!':' – виж обясненията'):''}`;
  $$('.chip',el).forEach(b=>b.onclick=()=>{if(b.disabled)return;$$('.chip',el).forEach(x=>x.classList.remove('sel'));b.classList.add('sel');sel=b});
  const put=cat=>{if(!sel)return;const it=o.items[+sel.dataset.i],k=+cat.dataset.k,ok=it[1]==k;
    const c=document.createElement('span');c.className='chip '+(ok?'ok':'bad');c.textContent=it[0]+(ok?' ✔':' ✘');$('.in',cat).append(c);
    sel.remove();sel=null;done++;if(ok)right++;
    fb.innerHTML=(ok?'<b>✔ Вярно.</b> ':`<b>✘ Не.</b> Правилната група е „${o.cats[it[1]]}“. `)+esc(it[2]||'');fb.className='fbk '+(ok?'ok':'bad');upd()};
  $$('.cat',el).forEach(c=>{c.onclick=()=>put(c);c.onkeydown=e=>{if(e.key=='Enter'||e.key==' '){e.preventDefault();put(c)}}});
  $('.again',el).onclick=()=>classify(id,o);upd()}

/* ---------- подреди ---------- */
function order(id,o){const el=document.getElementById(id);if(!el)return;
  let arr=shuffle(o.items.map((t,i)=>({t,i})));if(arr.every((x,i)=>x.i==i))arr.reverse();
  el.classList.add('ord');
  const draw=(chk)=>{el.innerHTML=`<p class="note">${o.hint||'Подреди с бутоните ▲ ▼ и натисни „Провери“.'}</p><ol>${arr.map((x,k)=>`<li class="${chk?(x.i==k?'ok':'bad'):''}"><span>${esc(x.t)}</span><span class="mv"><button type="button" data-k="${k}" data-d="-1" aria-label="Нагоре"${k==0?' disabled':''}>▲</button><button type="button" data-k="${k}" data-d="1" aria-label="Надолу"${k==arr.length-1?' disabled':''}>▼</button></span></li>`).join('')}</ol>
    <div class="row"><button type="button" class="btn chk">✔ Провери</button><button type="button" class="btn ghost again">↺ Разбъркай</button><span class="score" aria-live="polite">${chk?(arr.every((x,k)=>x.i==k)?'🎉 Правилно! '+(o.ok||''):`Верни места: ${arr.filter((x,k)=>x.i==k).length} от ${arr.length}`):''}</span></div>`;
    $$('.mv button',el).forEach(b=>b.onclick=()=>{const k=+b.dataset.k,d=+b.dataset.d;[arr[k],arr[k+d]]=[arr[k+d],arr[k]];draw()});
    $('.chk',el).onclick=()=>draw(true);$('.again',el).onclick=()=>order(id,o)};
  draw()}

/* ---------- проследяване на код ---------- */
function trace(id,o){const el=document.getElementById(id);if(!el)return;let k=-1,tm=null;
  el.classList.add('trc');
  el.innerHTML=`<div class="vba-box"><div class="hd"><span>${o.pseudo?'📝':'🐍'} ${esc(o.title||'Проследяване')}</span></div><div class="lines"></div></div>
  <div><div class="watch"></div><div class="cons"><div class="ch">Изход (конзола)</div><pre></pre></div>${o.note?`<p class="note">${o.note}</p>`:''}
  <div class="row"><button type="button" class="btn ghost" data-a="p">◀ Назад</button><button type="button" class="btn" data-a="n">Стъпка ▶</button><button type="button" class="btn ghost" data-a="r">⏩ Докрай</button><button type="button" class="btn ghost" data-a="z">↺</button></div><p class="note sinfo" aria-live="polite"></p></div>`;
  const L=$('.lines',el),W=$('.watch',el),C=$('.cons pre',el),I=$('.sinfo',el);
  const draw=()=>{const s=o.steps[k]||{};L.innerHTML=o.code.map((l,i)=>`<div class="ln${s.l==i+1?' on':''}"><b>${i+1}</b><span>${(o.pseudo?hlp:hl)(l)||' '}</span></div>`).join('');
    const vars=s.v||{};W.innerHTML=Object.keys(vars).length?Object.entries(vars).map(([a,b])=>`<div>${esc(a)} = <b>${esc(b)}</b></div>`).join(''):'<div class="muted">Още няма променливи</div>';
    C.textContent=o.steps.slice(0,k+1).map(x=>x.o).filter(x=>x!=null).join('\n');
    I.innerHTML=k<0?'Натисни „Стъпка ▶“.':`Стъпка ${k+1} от ${o.steps.length}${s.t?' – '+s.t:''}`;
    $('[data-a=p]',el).disabled=k<0;$('[data-a=n]',el).disabled=k>=o.steps.length-1};
  $('[data-a=n]',el).onclick=()=>{k=Math.min(o.steps.length-1,k+1);draw()};
  $('[data-a=p]',el).onclick=()=>{k=Math.max(-1,k-1);draw()};
  $('[data-a=z]',el).onclick=()=>{clearInterval(tm);k=-1;draw()};
  $('[data-a=r]',el).onclick=()=>{clearInterval(tm);tm=setInterval(()=>{if(k>=o.steps.length-1)return clearInterval(tm);k++;draw()},350)};
  draw()}

/* ---------- Python в браузъра ---------- */
let pyP=null;
function loadPy(status){if(pyP)return pyP;
  pyP=new Promise((res,rej)=>{status('⏳ Зареждам Python в браузъра (само първия път, до ~20 секунди)…');
    const s=document.createElement('script');s.src='https://cdn.jsdelivr.net/pyodide/v0.26.4/full/pyodide.js';
    s.onload=async()=>{try{const py=await loadPyodide();await py.runPythonAsync("import builtins, js\ndef _inp(p=''):\n    r = js.prompt(str(p))\n    return '' if r is None else str(r)\nbuiltins.input = _inp");res(py)}catch(e){rej(e)}};
    s.onerror=()=>rej(new Error('няма връзка с cdn.jsdelivr.net'));document.head.append(s)});
  pyP.catch(()=>{pyP=null});return pyP}
function pyRunners(){
  $$('div.py').forEach(d=>{
    const src=d.textContent.replace(/^\n+/,'').replace(/\s+$/,''),exp=d.dataset.out,files=(d.dataset.files||'').split(',').filter(Boolean);
    d.innerHTML=`<div class="pyhd"><span>🐍 ${esc(d.dataset.title||'Опитай сам – можеш да променяш кода')}</span><span class="row" style="gap:6px"><button type="button" class="btn run">▶ Изпълни</button><button type="button" class="btn ghost rst" title="Върни оригиналния код">↺</button></span></div>
    <div class="ed"><pre class="hl" aria-hidden="true"></pre><textarea spellcheck="false" autocapitalize="off" autocomplete="off" aria-label="Код на Python"></textarea></div>
    <div class="out"><div class="oh">Изход</div><pre class="o">${exp?'':d.dataset.img?'<span class="muted">Очакван резултат – диаграмата отдолу. Натисни „▶ Изпълни“, за да я начертаеш сам.</span>':'Натисни „▶ Изпълни“.'}</pre><div class="imgs"></div></div>`;
    const ta=$('textarea',d),hp=$('.hl',d),o=$('.o',d),imgs=$('.imgs',d);
    const paint=()=>{hp.innerHTML=ta.value.split('\n').map(l=>hl(l)||' ').join('\n')+'\n';ta.style.height='auto';ta.style.height=(ta.scrollHeight+4)+'px';hp.style.height=ta.style.height};
    ta.value=src;paint();ta.oninput=paint;
    ta.onkeydown=e=>{if(e.key=='Tab'){e.preventDefault();const s=ta.selectionStart;ta.setRangeText('    ',s,ta.selectionEnd,'end');paint()}if(e.key=='Enter'&&(e.ctrlKey||e.metaKey)){e.preventDefault();run()}};
    if(exp)o.innerHTML=`<span class="muted">Очакван резултат:</span>\n${esc(exp)}`;
    const expImg=d.dataset.img;if(expImg)imgs.innerHTML=`<img alt="Очаквана диаграма" src="${expImg}">`;
    $('.rst',d).onclick=()=>{ta.value=src;paint()};
    const status=t=>{o.textContent=t};
    async function run(){const b=$('.run',d);b.disabled=true;imgs.innerHTML='';
      try{const py=await loadPy(status);status('⏳ Изпълнявам…');
        for(const f of files){try{const r=await fetch(f);if(!r.ok)throw 0;py.FS.writeFile(f.split('/').pop(),new Uint8Array(await r.arrayBuffer()))}catch(e){throw new Error('не мога да заредя файла '+f+' (отвори страницата от сайта, не от диска)')}}
        let out='';py.setStdout({batched:s=>out+=s+'\n'});py.setStderr({batched:s=>out+=s+'\n'});
        await py.loadPackagesFromImports(ta.value);
        const mpl=/matplotlib/.test(ta.value);if(mpl)await py.runPythonAsync("import matplotlib\nmatplotlib.use('agg')");
        try{await py.runPythonAsync(ta.value)}catch(e){out+=String(e.message||e).split('\n').filter(l=>!/^  File "<exec>"|^  File "\/lib/.test(l)||/line \d+/.test(l)).slice(-4).join('\n').replace(/File "<exec>", /g,'')}
        if(mpl){const pics=py.runPython("import base64, io\nimport matplotlib.pyplot as plt\n_r=[]\nfor _n in plt.get_fignums():\n    _b=io.BytesIO(); plt.figure(_n).savefig(_b, format='png', dpi=110, bbox_inches='tight'); _r.append(base64.b64encode(_b.getvalue()).decode())\nplt.close('all')\n_r").toJs();
          imgs.innerHTML=pics.map(p=>`<img alt="Диаграма от кода" src="data:image/png;base64,${p}">`).join('')}
        o.textContent=out.trim()||'(програмата не изведе нищо)'}
      catch(e){o.innerHTML=`<span style="color:#b42318">Python не можа да се зареди: ${esc(e.message||e)}.</span>\nМожеш да копираш кода в Thonny или на https://www.online-python.com.${exp?'\n\n<span class="muted">Очакван резултат:</span>\n'+esc(exp):''}`;if(d.dataset.img)imgs.innerHTML=`<img alt="Очаквана диаграма" src="${d.dataset.img}">`}
      finally{b.disabled=false}}
    $('.run',d).onclick=run;
  });
}

/* ---------- чатбот (сценарии с избор на промпт) ---------- */
function chat(id,o){const el=document.getElementById(id);if(!el)return;el.classList.add('chatsim');
  el.innerHTML=`<div class="chat-scr"><div class="chat-top">🤖 ${esc(o.bot||'Чатбот с ИИ')}</div><div class="msgs"></div></div><div class="opts"></div><div class="fbk" aria-live="polite"></div>`;
  const M=$('.msgs',el),O=$('.opts',el),F=$('.fbk',el);let st=0;
  const add=(who,t)=>{const b=document.createElement('div');b.className='bub '+who;b.innerHTML=t;M.append(b);M.scrollTop=M.scrollHeight};
  const step=()=>{const s=o.steps[st];if(!s){O.innerHTML=`<button type="button" class="btn ghost">↺ Отначало</button>`;$('button',O).onclick=()=>{M.innerHTML='';F.textContent='';st=0;step()};return}
    if(s.q)F.innerHTML=`<b>${s.q}</b>`;
    O.innerHTML=s.opts.map((x,i)=>`<button type="button" class="opt" data-i="${i}">${esc(x.p)}</button>`).join('');
    $$('.opt',O).forEach(b=>b.onclick=()=>{const x=s.opts[+b.dataset.i];add('me',esc(x.p));O.innerHTML='';
      const typing=document.createElement('div');typing.className='bub bot';typing.textContent='…';M.append(typing);
      setTimeout(()=>{typing.remove();add('bot',x.a);F.innerHTML=`<span class="grade g${x.g}">${['','⚠️ Слаб промпт','👍 По-добре','🌟 Отличен промпт'][x.g]}</span> ${x.w}`;
        O.innerHTML=x.g<3&&!s.next?`<button type="button" class="btn ghost">↩ Опитай с друг промпт</button>`:`<button type="button" class="btn">Напред →</button>`;
        $('button',O).onclick=()=>{if(x.g<3&&!s.next){step()}else{st++;step()}}},650)})};
  step()}

const init=()=>{codes();pyRunners()};
return{hl,hlp,codes,classify,order,trace,pyRunners,chat,init,esc,shuffle};
})();


/* ================= K7 – електронна таблица и диаграми =================
   K7.sheet(id,{head:[…],rows:[[…]],sort:true,find:true,title})  – таблица със сортиране и търсене/замяна
   K7.formula(id,{head,rows,tasks:[{q,ans:"=SUM(B2:B6)",hint}]}) – ученикът пише формула; приема се всяка
        формула, която дава същия резултат като ans (поддържа + - * / ( ), клетки, области и SUM, AVERAGE, MIN, MAX, COUNT)
   K7.chart(id,{labels,series:[{name,data}],types:["col","bar","line","pie"],title,unit})
   K7.climate(id,{months,t,p,title}) – климатограма: валежи (стълбове, дясна ос) и температура (линия, лява ос) */
const K7=(()=>{
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const esc=IT.esc,L=i=>String.fromCharCode(65+i);
const isNum=v=>v!==""&&v!==null&&!isNaN(+v);
const fmt=v=>typeof v=="number"?(Math.round(v*100)/100).toString():v;
const grid=(head,rows,o={})=>`<div class="scroll"><table class="k7s"><thead><tr><th class="rn"></th>${head.map((h,i)=>`<th class="cl">${L(i)}</th>`).join("")}</tr></thead><tbody>
 <tr class="hdr"><th class="rn">1</th>${head.map((h,i)=>`<td>${esc(h)}${o.sort?`<span class="srt"><button type="button" data-c="${i}" data-d="1" title="Сортирай по възходящ ред (А→Я, 0→9)" aria-label="Сортирай ${esc(h)} възходящо">▲</button><button type="button" data-c="${i}" data-d="-1" title="Сортирай по низходящ ред (Я→А, 9→0)" aria-label="Сортирай ${esc(h)} низходящо">▼</button></span>`:""}</td>`).join("")}</tr>
 ${rows.map((r,k)=>`<tr><th class="rn">${k+2}</th>${r.map((c,i)=>`<td class="${isNum(c)?"n":""}${o.mark&&o.mark(k,i)?" hit":""}" data-r="${k}" data-c="${i}">${esc(fmt(c))}</td>`).join("")}</tr>`).join("")}</tbody></table></div>`;

function sheet(id,o){const el=document.getElementById(id);if(!el)return;el.classList.add("k7box");
  let rows=o.rows.map(r=>r.slice()),hits=[];const orig=o.rows.map(r=>r.slice());
  const draw=msg=>{el.innerHTML=(o.title?`<div class="k7t">${esc(o.title)}</div>`:"")+
    (o.find?`<div class="k7f"><label>Търси <input class="fq" value="${esc(o.q||"")}"></label><label>Замени с <input class="fr" value="${esc(o.r||"")}"></label><label class="ck"><input type="checkbox" class="fw"> цялото съдържание на клетката</label><button type="button" class="btn ghost fn">Намери всички</button><button type="button" class="btn fz">Замени всички</button></div>`:"")+
    grid(o.head,rows,{sort:o.sort,mark:(k,i)=>hits.some(h=>h[0]==k&&h[1]==i)})+
    `<div class="row"><span class="score k7m" aria-live="polite">${msg||""}</span><button type="button" class="btn ghost rs">↺ Върни таблицата</button></div>`;
    $$(".srt button",el).forEach(b=>b.onclick=()=>{const c=+b.dataset.c,d=+b.dataset.d;
      rows.sort((a,b)=>{const x=a[c],y=b[c];return d*(isNum(x)&&isNum(y)?x-y:String(x).localeCompare(String(y),"bg"))});hits=[];
      draw(`Сортирано по „${o.head[c]}“ – ${d>0?"възходящ ред (A→Я, 0→9)":"низходящ ред (Я→А, 9→0)"}. Редовете се местят цели – данните на всеки ред остават заедно.`)});
    $(".rs",el).onclick=()=>{rows=orig.map(r=>r.slice());hits=[];draw("")};
    if(o.find){const q=$(".fq",el),r=$(".fr",el),w=$(".fw",el);
      const find=()=>{const t=q.value.trim().toLowerCase();hits=[];if(!t)return 0;
        rows.forEach((row,k)=>row.forEach((c,i)=>{const s=String(c).toLowerCase();if(w.checked?s==t:s.includes(t))hits.push([k,i])}));return hits.length};
      $(".fn",el).onclick=()=>{const qv=q.value,rv=r.value,wc=w.checked,n=find();draw(q.value.trim()?`Намерени клетки: ${n}`:"Напиши какво търсиш.");$(".fq",el).value=qv;$(".fr",el).value=rv;$(".fw",el).checked=wc};
      $(".fz",el).onclick=()=>{const qv=q.value,rv=r.value,wc=w.checked,t=qv.trim();if(!t){draw("Напиши какво търсиш.");return}
        const n=find(),re=new RegExp(t.replace(/[.*+?^${}()|[\]\\]/g,"\\$&"),"gi");
        hits.forEach(([k,i])=>{const v=wc?rv:String(rows[k][i]).replace(re,rv);rows[k][i]=isNum(v)?+v:v});
        draw(n?`Заменени клетки: ${n}`:"Няма такива клетки.");$(".fq",el).value=qv;$(".fr",el).value=rv;$(".fw",el).checked=wc}}};
  draw("")}

/* ---------- изчисляване на проста формула ---------- */
function evalF(f,head,rows){
  let s=String(f).trim().toUpperCase().replace(/\s+/g,"").replace(/;/g,",");
  if(!s.startsWith("="))throw new Error("Формулата започва със знака =");
  s=s.slice(1);
  const val=ref=>{const m=ref.match(/^\$?([A-Z])\$?(\d+)$/),c=m[1].charCodeAt(0)-65,r=+m[2];
    if(r==1)return head[c];const v=(rows[r-2]||[])[c];if(v===undefined)throw new Error("Клетката "+ref+" е извън таблицата");return isNum(v)?+v:v};
  const rng=(a,b)=>{const pa=a.replace(/\$/g,"").match(/([A-Z])(\d+)/),pb=b.replace(/\$/g,"").match(/([A-Z])(\d+)/),out=[];
    for(let c=Math.min(pa[1].charCodeAt(0),pb[1].charCodeAt(0));c<=Math.max(pa[1].charCodeAt(0),pb[1].charCodeAt(0));c++)
      for(let r=Math.min(+pa[2],+pb[2]);r<=Math.max(+pa[2],+pb[2]);r++)out.push(val(String.fromCharCode(c)+r));return out};
  const nums=a=>a.flat(9).filter(v=>typeof v=="number");
  const F={SUM:(...a)=>nums(a).reduce((x,y)=>x+y,0),AVERAGE:(...a)=>{const n=nums(a);if(!n.length)throw new Error("#DIV/0!");return n.reduce((x,y)=>x+y,0)/n.length},
    MIN:(...a)=>Math.min(...nums(a)),MAX:(...a)=>Math.max(...nums(a)),COUNT:(...a)=>nums(a).length,ROUND:(x,n)=>Math.round(x*10**(n||0))/10**(n||0)};
  const AL={СУМА:"SUM",SUMA:"SUM",СРЕДНО:"AVERAGE",AVG:"AVERAGE",БРОЙ:"COUNT"};
  if(!/^[A-Z0-9$:.,+\-*/()А-Я]*$/.test(s))throw new Error("Непознат знак във формулата");
  let js=s.replace(/([A-ZА-Я]+)\(/g,(m,n)=>{n=AL[n]||n;if(!F[n])throw new Error("Непозната функция "+n);return "F."+n+"("})
    .replace(/(\$?[A-Z]\$?\d+):(\$?[A-Z]\$?\d+)/g,'R("$1","$2")')
    .replace(/(^|[^A-Z"$.])(\$?[A-Z]\$?\d+)(?![\d"])/g,'$1V("$2")');
  if(/[A-ZА-Я]{2,}(?!\()/.test(js.replace(/F\.[A-Z]+|R\("[^"]*","[^"]*"\)|V\("[^"]*"\)/g,"")))throw new Error("Провери адресите на клетките");
  let fn;try{fn=Function("F","R","V",'"use strict";return ('+js+")")}catch(e){throw new Error("Провери скобите и знаците във формулата")}
  const r=fn(F,rng,val);
  if(typeof r!="number"||!isFinite(r))throw new Error("#DIV/0! или текст в сметката");return r}

function formula(id,o){const el=document.getElementById(id);if(!el)return;el.classList.add("k7box");
  el.innerHTML=(o.title?`<div class="k7t">${esc(o.title)}</div>`:"")+grid(o.head,o.rows)+o.tasks.map((t,i)=>{const exp=evalF(t.ans,o.head,o.rows);
    return `<div class="k7q" data-i="${i}"><p><b>${i+1}.</b> ${t.q}</p><div class="k7in"><span class="fxl">fx</span><input spellcheck="false" autocomplete="off" placeholder="=…" aria-label="Формула за задача ${i+1}"><button type="button" class="btn">Провери</button><button type="button" class="btn ghost sh">Отговор</button></div><p class="fbk"></p></div>`}).join("");
  $$(".k7q",el).forEach(q=>{const t=o.tasks[+q.dataset.i],exp=evalF(t.ans,o.head,o.rows),inp=$("input",q),fb=$(".fbk",q);
    const chk=()=>{const v=inp.value.trim();if(!v){fb.className="fbk bad";fb.textContent="Напиши формулата.";return}
      try{const r=evalF(v,o.head,o.rows),ok=Math.abs(r-exp)<1e-9;fb.className="fbk "+(ok?"ok":"bad");
        fb.innerHTML=ok?`✔ Вярно! Резултатът е <b>${fmt(r)}</b>.`+(t.why?" "+t.why:""):`✘ Резултатът е ${fmt(r)}, а трябва да е ${fmt(exp)}.`+(t.hint?" Подсказка: "+t.hint:"")}
      catch(e){fb.className="fbk bad";fb.textContent="✘ "+e.message+(t.hint?". Подсказка: "+t.hint:"")}};
    $(".btn:not(.sh)",q).onclick=chk;inp.onkeydown=e=>{if(e.key=="Enter")chk()};
    $(".sh",q).onclick=()=>{fb.className="fbk ok";fb.innerHTML=`Една възможна формула: <code>${esc(t.ans)}</code> → ${fmt(exp)}`}})}

/* ---------- диаграми (SVG) ---------- */
const PAL=["#4F46E5","#16A34A","#EA580C","#0891B2","#DB2777","#CA8A04","#7C3AED","#64748B"];
const nice25=m=>{if(m<=0)return 1;const p=10**Math.floor(Math.log10(m)),f=m/p;return (f<=1?1:f<=2?2:f<=2.5?2.5:f<=5?5:10)*p};
const nice=m=>{if(m<=0)return 1;const p=10**Math.floor(Math.log10(m)),f=m/p;return (f<=1?1:f<=2?2:f<=5?5:10)*p};
function svgChart(type,o){const W=560,H=320,pl=46,pr=o.right?46:16,pt=16,pb=58,iw=W-pl-pr,ih=H-pt-pb,lab=o.labels,ser=o.series;
  let s=`<svg viewBox="0 0 ${W} ${H}" class="k7c" role="img" aria-label="${esc(o.title||"Диаграма")}">`;
  if(type=="pie"){const d=ser[0].data,tot=d.reduce((a,b)=>a+b,0);let a0=-Math.PI/2;const cx=170,cy=150,r=120;
    d.forEach((v,i)=>{const a1=a0+v/tot*2*Math.PI,big=a1-a0>Math.PI?1:0,x0=cx+r*Math.cos(a0),y0=cy+r*Math.sin(a0),x1=cx+r*Math.cos(a1),y1=cy+r*Math.sin(a1),am=(a0+a1)/2;
      s+=`<path d="M${cx},${cy} L${x0},${y0} A${r},${r} 0 ${big} 1 ${x1},${y1} Z" fill="${PAL[i%8]}" stroke="#fff" stroke-width="2"><title>${esc(lab[i])}: ${v}</title></path>`;
      if(v/tot>.05)s+=`<text x="${cx+r*.65*Math.cos(am)}" y="${cy+r*.65*Math.sin(am)+4}" text-anchor="middle" class="pl">${Math.round(v/tot*100)}%</text>`;a0=a1});
    lab.forEach((l,i)=>{s+=`<rect x="330" y="${30+i*24}" width="14" height="14" rx="3" fill="${PAL[i%8]}"/><text x="352" y="${42+i*24}" class="lg">${esc(l)} – ${d[i]}</text>`});
    return s+"</svg>"}
  const all=ser.filter(x=>!x.right).flatMap(x=>x.data),dmn=Math.min(0,...all),dmx=Math.max(...all,1);
  const st=nice25((dmx-dmn)/5),mnn=Math.floor(dmn/st)*st,mx=Math.ceil(dmx/st)*st,Y=v=>pt+ih-(v-mnn)/(mx-mnn)*ih;
  const n=lab.length,bw=iw/n,nt=Math.round((mx-mnn)/st);
  for(let k=0;k<=nt;k++){const v=mnn+st*k,y=Y(v);s+=`<line x1="${pl}" x2="${W-pr}" y1="${y}" y2="${y}" class="gl"/><text x="${pl-6}" y="${y+4}" text-anchor="end" class="ax">${fmt(v)}</text>`}
  if(o.right){/* дясна ос: нулата съвпада с нулата на лявата, деленията са на същите линии */
    const up=Math.round(mx/st),rst=nice25(Math.max(...ser.filter(x=>x.right).flatMap(x=>x.data),1)/up),rmx=rst*up;
    for(let k=0;k<=up;k++)s+=`<text x="${W-pr+6}" y="${Y(st*k)+4}" class="ax">${fmt(rst*k)}</text>`;
    s+=`<text x="${W-8}" y="${pt-4}" text-anchor="end" class="ax">${esc(o.right)}</text>`;o._rY=v=>Y(0)-v/rmx*(Y(0)-Y(mx))}
  if(o.left)s+=`<text x="4" y="${pt-4}" class="ax">${esc(o.left)}</text>`;
  if(type=="bar"){/* хоризонтални ленти */s=`<svg viewBox="0 0 ${W} ${H}" class="k7c" role="img" aria-label="${esc(o.title||"Диаграма")}">`;const lw=110,ix=W-lw-24,bh=(H-pt-40)/n,X=v=>lw+v/mx*ix;
    for(let k=0;k<=nt;k++){const v=st*k;s+=`<line y1="${pt}" y2="${H-40}" x1="${X(v)}" x2="${X(v)}" class="gl"/><text y="${H-24}" x="${X(v)}" text-anchor="middle" class="ax">${fmt(v)}</text>`}
    lab.forEach((l,i)=>{s+=`<text x="${lw-8}" y="${pt+i*bh+bh/2+4}" text-anchor="end" class="ax">${esc(l)}</text>`;
      ser.forEach((se,j)=>{const h=bh*.7/ser.length,y=pt+i*bh+bh*.15+j*h;s+=`<rect x="${lw}" y="${y}" width="${Math.max(0,X(se.data[i])-lw)}" height="${h-1}" rx="2" fill="${se.color||PAL[j]}"><title>${esc(l)}: ${se.data[i]}</title></rect>`})});
    return s+legend(ser,H-8)+"</svg>"}
  lab.forEach((l,i)=>{const x=pl+bw*i+bw/2;s+=`<text x="${x}" y="${H-pb+16}" text-anchor="middle" class="ax">${esc(l)}</text>`});
  ser.forEach((se,j)=>{const col=se.color||PAL[j],YY=se.right?o._rY:Y;
    if(type=="col"||se.type=="col"){const nb=ser.filter(x=>type=="col"||x.type=="col").length,jj=ser.filter((x,q)=>q<j&&(type=="col"||x.type=="col")).length,w=bw*.7/nb;
      se.data.forEach((v,i)=>{const x=pl+bw*i+bw*.15+jj*w,y0=YY(Math.max(0,v)),y1=YY(Math.min(0,v));s+=`<rect x="${x}" y="${y0}" width="${w-2}" height="${Math.max(0,y1-y0)}" rx="2" fill="${col}"><title>${esc(lab[i])}: ${v}</title></rect>`})}
    else{const pts=se.data.map((v,i)=>`${pl+bw*i+bw/2},${YY(v)}`).join(" ");s+=`<polyline points="${pts}" fill="none" stroke="${col}" stroke-width="3" stroke-linejoin="round"/>`+
      se.data.map((v,i)=>`<circle cx="${pl+bw*i+bw/2}" cy="${YY(v)}" r="4" fill="#fff" stroke="${col}" stroke-width="2.5"><title>${esc(lab[i])}: ${v}</title></circle>`).join("")}});
  if(mnn<0)s+=`<line x1="${pl}" x2="${W-pr}" y1="${Y(0)}" y2="${Y(0)}" stroke="#334155" stroke-width="1.5"/>`;
  return s+legend(ser,H-10)+"</svg>"}
const legend=(ser,y)=>{let x=60,s="";ser.forEach((se,j)=>{s+=`<rect x="${x}" y="${y-11}" width="14" height="14" rx="3" fill="${se.color||PAL[j]}"/><text x="${x+20}" y="${y+1}" class="lg">${esc(se.name)}</text>`;x+=40+se.name.length*8});return s};
const TN={col:"Колонна (хистограма)",bar:"Лентова",line:"Линейна (графика)",pie:"Кръгова"};
function chart(id,o){const el=document.getElementById(id);if(!el)return;el.classList.add("k7box");const types=o.types||["col"];let t=types[0];
  const draw=()=>{el.innerHTML=(o.title?`<div class="k7t">${esc(o.title)}</div>`:"")+(types.length>1?`<div class="k7tabs" role="tablist">${types.map(x=>`<button type="button" role="tab" aria-selected="${x==t}" class="${x==t?"on":""}" data-t="${x}">${TN[x]}</button>`).join("")}</div>`:"")+
    svgChart(t,o)+(o.notes&&o.notes[t]?`<p class="note">${o.notes[t]}</p>`:"");$$(".k7tabs button",el).forEach(b=>b.onclick=()=>{t=b.dataset.t;draw()})};draw()}
function climate(id,o){chart(id,{title:o.title,labels:o.months,left:"°C",right:"мм",series:[{name:"Валежи (мм)",data:o.p,type:"col",right:true,color:"#3B82F6"},{name:"Температура (°C)",data:o.t,color:"#DC2626"}],types:["combo"]})}
return{sheet,formula,chart,climate,evalF};
})();


/* ================= K6 – работа с изображения (всичко се рисува в браузъра, без външни файлове) =================
   K6.pixels(id)                     – малка картина от пиксели; при посочване се вижда цветът (R, G, B)
   K6.zoom(id)                       – растерно и векторно изображение при увеличение
   K6.formats(id)                    – един и същ образ, записан като BMP, JPG, PNG, GIF и WEBP: размер на файла, качество, прозрачност
   K6.scan(id)                       – сканиране: разделителна способност (dpi) → пиксели и размер на файла
   K6.pixart(id)                     – пиксел-арт 16 × 16 / 32 × 32 с лупа (коледна работилница): шаблони, молив, запълване, гума, изтегляне ×1/×4/×10 като PNG/JPG/BMP
   K6.depth(id)                      – брой цветове (1, 4, 8, 16, 24 бита за пиксел) и размер без компресия
   K6.rgbcmyk(id)                    – цветови модели RGB (светлина) и CMYK (мастила) с плъзгачи
   K6.vec(id)                        – векторна линия: форма, дебелина, цвят, вид, запълване; кодът на SVG файла
   K6.transp(id)                     – лого с прозрачен фон върху 4 фона според формата
   K6.saveas(id)                     – прозорецът „Запиши като“ на Paint: истински файлове BMP (1/4/8/24 бита), JPG, GIF, TIFF, PNG и техните размери
   K6.editor(id,{src,tools,goals,title}) – редактор: завъртане, обръщане, изрязване, яркост, контраст, размер, запис;
        src: "scene" (снимка), "bad" (тъмна, бледа и обърната настрани) или функция, която връща canvas; goals – цели за упражнение (проверка с бутон);
        ученикът може да отвори и своя снимка. */
const K6=(()=>{
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)],esc=IT.esc;
const cv=(w,h)=>{const c=document.createElement("canvas");c.width=w;c.height=h;return c};
const kb=n=>n<1024?n+" B":n<1048576?(n/1024).toFixed(n<10240?1:0).replace(".",",")+" KB":(n/1048576).toFixed(2).replace(".",",")+" MB";
const blob=(c,type,q)=>new Promise(r=>c.toBlob(b=>r(b),type,q));

/* ---------- рисунки: пейзаж (като снимка) и лого с прозрачен фон ---------- */
function scene(w,h){const c=cv(w,h),x=c.getContext("2d");x.scale(w/800,h/600);
  let g=x.createLinearGradient(0,0,0,330);g.addColorStop(0,"#2563eb");g.addColorStop(.7,"#93c5fd");g.addColorStop(1,"#e0f2fe");x.fillStyle=g;x.fillRect(0,0,800,600);
  g=x.createRadialGradient(620,110,10,620,110,120);g.addColorStop(0,"rgba(254,240,138,.95)");g.addColorStop(1,"rgba(254,240,138,0)");x.fillStyle=g;x.fillRect(480,0,280,240);
  x.fillStyle="#fde047";x.beginPath();x.arc(620,110,46,0,7);x.fill();
  x.fillStyle="rgba(255,255,255,.92)";[[130,95],[350,60],[470,150]].forEach(([a,b],k)=>[[0,0,28],[30,-14,34],[64,0,26],[32,8,30]].forEach(([dx,dy,r])=>{x.beginPath();x.arc(a+dx,b+dy,r*(k==2?.7:1),0,7);x.fill()}));
  const poly=(pts,col)=>{x.fillStyle=col;x.beginPath();x.moveTo(pts[0][0],pts[0][1]);pts.slice(1).forEach(p=>x.lineTo(p[0],p[1]));x.closePath();x.fill()};
  poly([[0,330],[120,190],[210,270],[330,150],[470,300],[560,210],[700,320],[800,250],[800,360],[0,360]],"#64748b");
  poly([[300,175],[330,150],[362,180],[345,190],[330,178],[315,192]],"#f8fafc");poly([[100,213],[120,190],[143,215],[130,222],[118,212]],"#f8fafc");poly([[543,227],[560,210],[580,232],[566,236],[558,228]],"#f8fafc");
  g=x.createLinearGradient(0,300,0,420);g.addColorStop(0,"#4d7c0f");g.addColorStop(1,"#65a30d");x.fillStyle=g;
  x.beginPath();x.moveTo(0,340);x.quadraticCurveTo(200,280,420,330);x.quadraticCurveTo(620,370,800,320);x.lineTo(800,600);x.lineTo(0,600);x.fill();
  g=x.createLinearGradient(0,390,0,520);g.addColorStop(0,"#0ea5e9");g.addColorStop(1,"#0369a1");x.fillStyle=g;
  x.beginPath();x.ellipse(560,450,230,62,0,0,7);x.fill();
  x.fillStyle="rgba(254,240,138,.55)";x.fillRect(600,420,40,4);x.fillRect(590,432,60,4);x.fillRect(605,444,30,3);
  x.fillStyle="#fff";x.globalAlpha=.5;for(let i=0;i<14;i++)x.fillRect(380+i*28,455+(i%3)*14,14,2);x.globalAlpha=1;
  /* къща */
  x.fillStyle="#fef3c7";x.fillRect(130,370,150,110);x.fillStyle="#b91c1c";poly([[115,375],[205,300],[295,375]],"#b91c1c");
  x.fillStyle="#7c2d12";x.fillRect(185,420,40,60);x.fillStyle="#93c5fd";x.fillRect(145,395,30,28);x.fillRect(240,395,30,28);
  x.strokeStyle="#fff";x.lineWidth=3;x.strokeRect(145,395,30,28);x.strokeRect(240,395,30,28);x.beginPath();x.moveTo(160,395);x.lineTo(160,423);x.moveTo(255,395);x.lineTo(255,423);x.stroke();
  x.fillStyle="#57534e";x.fillRect(250,318,18,36);
  /* елхи */
  [[40,470,1],[330,440,.8],[365,470,1.1],[760,430,.9],[60,420,.7]].forEach(([a,b,s])=>{x.fillStyle="#78350f";x.fillRect(a-5*s,b,10*s,26*s);
    [0,1,2].forEach(k=>poly([[a-34*s+k*6*s,b-k*26*s],[a,b-60*s-k*24*s],[a+34*s-k*6*s,b-k*26*s]],k%2?"#166534":"#15803d"))});
  /* табела и цветя – дребни детайли */
  x.fillStyle="#92400e";x.fillRect(318,520,8,50);x.fillStyle="#fff7ed";x.fillRect(268,500,110,30);x.strokeStyle="#92400e";x.lineWidth=3;x.strokeRect(268,500,110,30);
  x.fillStyle="#1f2937";x.font="bold 17px Inter,Arial,sans-serif";x.textAlign="center";x.fillText("ЕЗЕРОТО",323,521);
  const fl=["#f43f5e","#facc15","#a855f7","#fb923c","#f8fafc"];for(let i=0;i<46;i++){const a=(i*97)%800,b=545+((i*53)%50);x.fillStyle="#166534";x.fillRect(a,b,2,10);x.fillStyle=fl[i%5];x.beginPath();x.arc(a+1,b,4,0,7);x.fill()}
  return c}
function logo(w){const c=cv(w,w),x=c.getContext("2d");x.scale(w/240,w/240);
  const g=x.createLinearGradient(0,0,240,240);g.addColorStop(0,"#c026d3");g.addColorStop(1,"#6d28d9");x.fillStyle=g;x.beginPath();x.arc(120,120,96,0,7);x.fill();
  x.strokeStyle="rgba(255,255,255,.6)";x.lineWidth=5;x.beginPath();x.arc(120,120,80,0,7);x.stroke();
  x.fillStyle="#fff";x.font="900 70px Inter,Arial,sans-serif";x.textAlign="center";x.textBaseline="middle";x.fillText("6",120,112);
  x.font="800 22px Inter,Arial,sans-serif";x.fillText("КЛАС",120,160);
  x.fillStyle="#facc15";[[40,40],[200,46],[206,196]].forEach(([a,b])=>{x.beginPath();for(let i=0;i<10;i++){const r=i%2?7:17,t=i*Math.PI/5-Math.PI/2;x.lineTo(a+r*Math.cos(t),b+r*Math.sin(t))}x.fill()});
  return c}

/* ---------- 1. пиксели ---------- */
function pixels(id){const el=document.getElementById(id);if(!el)return;el.classList.add("k6box");
  const N=16,src=cv(N,N),sx=src.getContext("2d");sx.imageSmoothingQuality="high";sx.drawImage(scene(320,240),100,40,160,160,0,0,N,N);
  const d=sx.getImageData(0,0,N,N).data;
  el.innerHTML=`<div class="k6pix"><div class="k6grid" style="--n:${N}">${Array.from({length:N*N},(_,i)=>`<i data-i="${i}" style="background:rgb(${d[i*4]},${d[i*4+1]},${d[i*4+2]})"></i>`).join("")}</div>
  <div class="k6pinfo"><div class="k6sw"></div><p class="pi">Посочи (или докосни) пиксел.</p><label class="ck"><input type="checkbox" class="gl" checked> покажи мрежата</label>
  <p class="note">Тази картина е само ${N} × ${N} = ${N*N} пиксела. Всеки пиксел е едно квадратче с <b>един цвят</b>, записан с три числа – колко червено (R), зелено (G) и синьо (B) има в него, от 0 до 255.</p></div></div>`;
  const pi=$(".pi",el),sw=$(".k6sw",el),gr=$(".k6grid",el);
  const show=t=>{const i=+t.dataset.i,r=d[i*4],g=d[i*4+1],b=d[i*4+2];$$(".on",gr).forEach(x=>x.classList.remove("on"));t.classList.add("on");
    sw.style.background=`rgb(${r},${g},${b})`;pi.innerHTML=`Ред ${Math.floor(i/N)+1}, колона ${i%N+1}<br><b style="color:#dc2626">R = ${r}</b> · <b style="color:#16a34a">G = ${g}</b> · <b style="color:#2563eb">B = ${b}</b>`};
  gr.addEventListener("pointerover",e=>{if(e.target.dataset.i)show(e.target)});gr.addEventListener("click",e=>{if(e.target.dataset.i)show(e.target)});
  $(".gl",el).onchange=e=>gr.classList.toggle("nogrid",!e.target.checked)}

/* ---------- 2. растер и вектор при увеличение ---------- */
function zoom(id){const el=document.getElementById(id);if(!el)return;el.classList.add("k6box");
  const svg=`<svg viewBox="0 0 48 48" xmlns="http://www.w3.org/2000/svg"><circle cx="24" cy="24" r="21" fill="#fde047" stroke="#ca8a04" stroke-width="2"/><circle cx="17" cy="19" r="3" fill="#1f2937"/><circle cx="31" cy="19" r="3" fill="#1f2937"/><path d="M14 29q10 10 20 0" fill="none" stroke="#1f2937" stroke-width="2.5" stroke-linecap="round"/></svg>`;
  el.innerHTML=`<div class="row k6zr"><label>Увеличение: <b class="zv">1×</b> <input type="range" min="1" max="12" value="1" class="zs" aria-label="Увеличение"></label></div>
  <div class="k6two"><figure><div class="k6win"><canvas class="rs" width="48" height="48"></canvas></div><figcaption><b>Растерно</b> (48 × 48 пиксела, напр. PNG) – при увеличение се виждат квадратчетата.</figcaption></figure>
  <figure><div class="k6win"><div class="vs">${svg}</div></div><figcaption><b>Векторно</b> (SVG – кръгове и линии) – остава гладко при всяко увеличение.</figcaption></figure></div>`;
  const im=new Image();im.onload=()=>$(".rs",el).getContext("2d").drawImage(im,0,0,48,48);im.src="data:image/svg+xml;charset=utf-8,"+encodeURIComponent(svg);
  const set=v=>{$(".zv",el).textContent=v+"×";[$(".rs",el),$(".vs",el)].forEach(n=>{n.style.width=n.style.height=(48*v*2)+"px"})};
  $(".zs",el).oninput=e=>set(+e.target.value);set(1)}

/* ---------- 3. файлови формати ---------- */
const FM={
  BMP:{t:"Без компресия – всеки пиксел се записва с 3 байта. Най-големият файл. Не поддържа прозрачност.",tr:0},
  JPG:{t:"Компресия <b>със загуба</b>: малък файл, но при ниско качество се появяват „квадратчета“ и петна около ръбовете и текста. Подходящ за снимки. Няма прозрачност.",tr:0,q:1},
  PNG:{t:"Компресия <b>без загуба</b>: картината е точно като оригинала. Поддържа <b>прозрачност</b>. Подходящ за лога, рисунки, екранни снимки. При снимки файлът е голям.",tr:1},
  GIF:{t:"Най-много <b>256 цвята</b> – преливанията стават на ивици. Поддържа прозрачност (пълна или никаква) и <b>анимация</b>. Подходящ за малки анимации и прости рисунки.",tr:1},
  WEBP:{t:"Съвременен формат за уеб: и със загуба, и без загуба, с прозрачност и анимация. Файлът е по-малък от JPG при същото качество.",tr:1,q:1}};
function quant(c){/* 256 цвята без разсейване: 6 нива червено × 7 зелено × 6 синьо */const x=c.getContext("2d"),im=x.getImageData(0,0,c.width,c.height),d=im.data,L=(v,n)=>Math.round(Math.round(v/255*(n-1))*255/(n-1));
  for(let i=0;i<d.length;i+=4){d[i]=L(d[i],6);d[i+1]=L(d[i+1],7);d[i+2]=L(d[i+2],6);d[i+3]=d[i+3]<128?0:255}x.putImageData(im,0,0);return c}
function formats(id){const el=document.getElementById(id);if(!el)return;el.classList.add("k6box");
  let fmt="JPG",pic="photo",q=80,busy=0;
  el.innerHTML=`<div class="k6fm"><div class="k6view"><div class="k6win chk"><canvas class="k6out"></canvas></div><div class="k6det"><span>Увеличен детайл (×4)</span><canvas class="det" width="120" height="80"></canvas></div></div>
  <div class="k6ctl"><div class="k6tabs" role="tablist" aria-label="Картина"><button type="button" data-p="photo" class="on">Снимка</button><button type="button" data-p="logo">Лого с прозрачен фон</button></div>
  <p class="lb">Запиши като:</p><div class="k6tabs fmts" role="tablist" aria-label="Формат">${Object.keys(FM).map(k=>`<button type="button" data-f="${k}" class="${k==fmt?"on":""}">${k}</button>`).join("")}</div>
  <label class="qq">Качество: <b class="qv">80</b> <input type="range" min="1" max="100" value="80" class="qs" aria-label="Качество"></label>
  <div class="k6size"><span>Размер на файла</span><b class="sz">…</b><span class="sz2"></span></div><p class="ft"></p></div></div>`;
  const out=$(".k6out",el),det=$(".det",el),dx=det.getContext("2d");
  async function draw(){const my=++busy;const W=pic=="photo"?480:240,H=pic=="photo"?360:240,src=pic=="photo"?scene(W,H):logo(W);const f=FM[fmt];
    $(".qq",el).style.display=f.q?"":"none";$(".ft",el).innerHTML=f.t;
    let c=cv(W,H),x=c.getContext("2d"),size,res;
    if(!f.tr){x.fillStyle="#fff";x.fillRect(0,0,W,H)}x.drawImage(src,0,0);
    if(fmt=="BMP"){size=54+(Math.ceil(W*3/4)*4)*H;res=c}
    else if(fmt=="GIF"){quant(c);const b=await blob(c,"image/png");size=Math.round(b.size*.9);res=c}
    else{const type={JPG:"image/jpeg",PNG:"image/png",WEBP:"image/webp"}[fmt],b=await blob(c,type,f.q?q/100:undefined);
      if(fmt=="WEBP"&&b.type!="image/webp"){if(my!=busy)return;$(".sz",el).textContent="–";$(".sz2",el).textContent="Този браузър не може да записва WEBP – опитай в Chrome или Edge.";res=c;size=null}
      else{size=b.size;res=await createImageBitmap(b)}}
    if(my!=busy)return;
    out.width=W;out.height=H;const ox=out.getContext("2d");ox.clearRect(0,0,W,H);ox.drawImage(res,0,0);
    dx.imageSmoothingEnabled=false;dx.clearRect(0,0,120,80);dx.drawImage(out,pic=="photo"?178:80,pic=="photo"?299:90,30,20,0,0,120,80);
    if(size!=null){$(".sz",el).textContent=kb(size);const raw=W*H*3;$(".sz2",el).textContent=`${W} × ${H} пиксела · ${Math.round(size/raw*100)}% от размера без компресия`}}
  $$("[data-f]",el).forEach(b=>b.onclick=()=>{fmt=b.dataset.f;$$("[data-f]",el).forEach(x=>x.classList.toggle("on",x==b));draw()});
  $$("[data-p]",el).forEach(b=>b.onclick=()=>{pic=b.dataset.p;$$("[data-p]",el).forEach(x=>x.classList.toggle("on",x==b));draw()});
  let t;$(".qs",el).oninput=e=>{q=+e.target.value;$(".qv",el).textContent=q;clearTimeout(t);t=setTimeout(draw,60)};
  draw()}

/* ---------- 4. сканиране: dpi ---------- */
function scan(id){const el=document.getElementById(id);if(!el)return;el.classList.add("k6box");
  const sizes={"Снимка 10 × 15 см":[15,10],"Лист A4 (21 × 29,7 см)":[29.7,21],"Карта за игра 6 × 9 см":[9,6]},D=[75,150,300,600];let sz=Object.keys(sizes)[0],dpi=150;
  el.innerHTML=`<div class="k6fm"><div class="k6view"><div class="k6win"><canvas class="sc"></canvas></div><p class="note">Един и същ участък от снимката (табелата), сканиран с избраната разделителна способност.</p></div>
  <div class="k6ctl"><p class="lb">Какво сканираме:</p><div class="k6tabs col">${Object.keys(sizes).map(k=>`<button type="button" data-s="${k}" class="${k==sz?"on":""}">${k}</button>`).join("")}</div>
  <p class="lb">Разделителна способност:</p><div class="k6tabs">${D.map(v=>`<button type="button" data-d="${v}" class="${v==dpi?"on":""}">${v} dpi</button>`).join("")}</div>
  <div class="k6size"><span>Изображението ще бъде</span><b class="px"></b><span class="mb"></span></div></div></div>`;
  const c=$(".sc",el);
  const draw2=()=>{const [wc,hc]=sizes[sz],W=Math.round(wc/2.54*dpi),H=Math.round(hc/2.54*dpi);
    $(".px",el).textContent=`${W} × ${H} пиксела`;$(".mb",el).innerHTML=`${(W*H/1e6).toFixed(1).replace(".",",")} мегапиксела · без компресия ≈ <b>${kb(W*H*3)}</b>`;
    const n=Math.max(6,Math.round(15/2.54*dpi*140/800)),m=Math.round(n*60/140),big=scene(Math.round(n*800/140),Math.round(n*600/140)),k=n/140;
    c.width=n;c.height=m;const x=c.getContext("2d");x.drawImage(big,-253*k,-485*k)};
  $$("[data-s]",el).forEach(b=>b.onclick=()=>{sz=b.dataset.s;$$("[data-s]",el).forEach(x=>x.classList.toggle("on",x==b));draw2()});
  $$("[data-d]",el).forEach(b=>b.onclick=()=>{dpi=+b.dataset.d;$$("[data-d]",el).forEach(x=>x.classList.toggle("on",x==b));draw2()});
  draw2()}

/* ---------- 5. редактор ---------- */
const BAD={br:-25,ct:-30};
function bc(c,br,ct){if(!br&&!ct)return c;const x=c.getContext("2d"),im=x.getImageData(0,0,c.width,c.height),d=im.data,C=ct*2.55,f=259*(C+255)/(255*(259-C)),B=br*2.55;
  for(let i=0;i<d.length;i+=4)for(let j=0;j<3;j++){const v=f*(d[i+j]-128)+128+B;d[i+j]=v<0?0:v>255?255:v}x.putImageData(im,0,0);return c}
function stats(c){const W=Math.min(160,c.width),H=Math.max(1,Math.round(W*c.height/c.width)),s=cv(W,H),x=s.getContext("2d");x.drawImage(c,0,0,W,H);
  const d=x.getImageData(0,0,W,H).data;let n=0,m=0,m2=0;for(let i=0;i<d.length;i+=4){const y=.299*d[i]+.587*d[i+1]+.114*d[i+2];n++;m+=y;m2+=y*y}m/=n;return{mean:m,sd:Math.sqrt(m2/n-m*m)}}
function orient(src,rot,fh){const r=((rot%4)+4)%4,W=r%2?src.height:src.width,H=r%2?src.width:src.height,c=cv(W,H),x=c.getContext("2d");
  x.translate(W/2,H/2);if(fh)x.scale(-1,1);x.rotate(r*Math.PI/2);x.drawImage(src,-src.width/2,-src.height/2);return c}
function editor(id,o={}){const el=document.getElementById(id);if(!el)return;el.classList.add("k6box","k6ed");
  const tools=o.tools||["rot","flip","crop","light","size","save"];
  let base,ref,S,cropMode=false,sel=null,saved=null,name="snimka";
  const load=(c,isBad)=>{base=c;S={rot:0,fh:0,br:0,ct:0,crop:null,w:null};saved=null;if(isBad){ref=stats(scene(400,300))}};
  if(typeof o.src=="function"){load(o.src());ref=stats(base)}else if(o.src=="bad"){const sc=scene(1200,900);load(bc(orient(sc,1,0),BAD.br,BAD.ct),true)}else{load(scene(1200,900));ref=stats(base)}
  const has=t=>tools.includes(t);
  el.innerHTML=`${o.title?`<div class="k7t">${esc(o.title)}</div>`:""}<div class="k6edw"><div class="k6view"><div class="k6win stage"><canvas class="ed"></canvas><div class="selr" hidden></div></div>
   <p class="dims"></p></div>
  <div class="k6ctl">
   ${has("rot")||has("flip")?`<p class="lb">Ориентация</p><div class="k6btns">${has("rot")?`<button type="button" class="btn ghost" data-a="l" title="Завърти наляво (обратно на часовниковата стрелка)">↺ 90° наляво</button><button type="button" class="btn ghost" data-a="r" title="Завърти надясно (по часовниковата стрелка)">↻ 90° надясно</button>`:""}${has("flip")?`<button type="button" class="btn ghost" data-a="h">⇆ Обърни хоризонтално</button><button type="button" class="btn ghost" data-a="v">⇅ Обърни вертикално</button>`:""}</div>`:""}
   ${has("crop")?`<p class="lb">Изрязване</p><div class="k6btns"><button type="button" class="btn ghost" data-a="crop">Изрежи…</button><button type="button" class="btn" data-a="ok" hidden>Приложи изрязването</button><button type="button" class="btn ghost" data-a="nocrop" hidden>Отказ</button></div><p class="note cn" hidden>Плъзни с мишката (или пръста) върху снимката, за да маркираш частта, която остава.</p>`:""}
   ${has("light")?`<p class="lb">Цветове</p><label class="k6sl">Осветеност (яркост) <b class="bv">0</b><input type="range" min="-100" max="100" value="0" class="br" aria-label="Осветеност"></label><label class="k6sl">Контраст <b class="cv">0</b><input type="range" min="-100" max="100" value="0" class="ct" aria-label="Контраст"></label>`:""}
   ${has("size")?`<p class="lb">Размер (разделителна способност)</p><label class="k6sl">Ширина <b class="wv"></b><input type="range" min="20" max="1200" value="1200" class="ws" aria-label="Ширина в пиксели"></label><label class="wnl">или точно: <input type="number" min="20" class="wn" aria-label="Ширина в пиксели (число)"> px</label><p class="note">Височината се променя сама – пропорциите се запазват.</p>`:""}
   ${has("save")?`<p class="lb">Запиши като</p><div class="k6btns"><select class="sf" aria-label="Формат"><option value="image/jpeg|jpg">JPG</option><option value="image/png|png">PNG</option></select><button type="button" class="btn" data-a="save">Изтегли файла</button></div><p class="note sinfo"></p>`:""}
   <div class="k6btns" style="margin-top:12px"><button type="button" class="btn ghost" data-a="reset">Върни оригинала</button><label class="btn ghost up">Отвори своя снимка<input type="file" accept="image/*" hidden></label></div>
   ${o.goals?`<div class="k6goal"><p class="lb">Задачата е изпълнена, ако:</p><ul class="gl">${o.goals.map(g=>`<li>${g.t}</li>`).join("")}</ul><button type="button" class="btn" data-a="chk">Провери</button><p class="fbk" aria-live="polite"></p></div>`:""}
  </div></div>`;
  const ed=$(".ed",el),stage=$(".stage",el),sr=$(".selr",el);
  /* изображението след ориентация и изрязване (без мащаб) */
  const oriented=()=>orient(base,S.rot,S.fh);
  const cropped=()=>{let c=oriented();if(!S.crop)return c;const [a,b,w,h]=S.crop,X=Math.round(a*c.width),Y=Math.round(b*c.height),W=Math.max(1,Math.round(w*c.width)),H=Math.max(1,Math.round(h*c.height)),n=cv(W,H);n.getContext("2d").drawImage(c,X,Y,W,H,0,0,W,H);return n};
  const result=()=>{let c=cropped();const ws=$(".ws",el);if(ws){ws.max=c.width;if(S.w==null||S.w>c.width)S.w=c.width;ws.value=S.w;const wn=$(".wn",el);wn.max=c.width;if(document.activeElement!=wn)wn.value=S.w}
    const W=S.w||c.width,H=Math.max(1,Math.round(W*c.height/c.width));let n=c;if(W!=c.width){n=cv(W,H);const x=n.getContext("2d");x.imageSmoothingQuality="high";x.drawImage(c,0,0,W,H)}else n=(()=>{const k=cv(c.width,c.height);k.getContext("2d").drawImage(c,0,0);return k})();
    return bc(n,S.br,S.ct)};
  let szT;
  const render=()=>{const c=cropMode?bc(oriented(),S.br,S.ct):result();ed.width=c.width;ed.height=c.height;ed.getContext("2d").drawImage(c,0,0);
    ed.classList.toggle("pix",!cropMode&&c.width<400);
    const d=$(".dims",el);d.textContent=cropMode?"Маркирай частта, която да остане.":`${c.width} × ${c.height} пиксела (${(c.width*c.height).toLocaleString("bg-BG")} пиксела)`;
    if(!cropMode&&has("save")){clearTimeout(szT);szT=setTimeout(async()=>{const [t]=$(".sf",el).value.split("|");const b=await blob(c,t,.85);d.textContent=`${c.width} × ${c.height} пиксела · като ${t=="image/png"?"PNG":"JPG"} ≈ ${kb(b.size)}`},120)}
    const wv=$(".wv",el);if(wv)wv.textContent=`${c.width} px`;const bv=$(".bv",el);if(bv)bv.textContent=S.br;const cvv=$(".cv",el);if(cvv)cvv.textContent=S.ct};
  /* ориентация: виж обяснението в началото – въртене при обърнато изображение е в обратна посока */
  const rotC=(d)=>{S.rot+=S.fh?-d:d;if(S.crop){let[a,b,w,h]=S.crop;S.crop=d>0?[1-b-h,a,h,w]:[b,1-a-w,h,w]}S.w=null};
  const act={l:()=>rotC(-1),r:()=>rotC(1),h:()=>{S.fh^=1;if(S.crop)S.crop[0]=1-S.crop[0]-S.crop[2]},v:()=>{S.fh^=1;S.rot+=2;if(S.crop)S.crop[1]=1-S.crop[1]-S.crop[3]},
    reset:()=>{S={rot:0,fh:0,br:0,ct:0,crop:null,w:null};["br","ct"].forEach(k=>{const i=$("."+k,el);if(i)i.value=0});cropOff()},
    crop:()=>{cropMode=true;S.crop=null;S.w=null;sel=null;sr.hidden=true;tg(true)},ok:()=>{if(sel&&sel[2]>.03&&sel[3]>.03)S.crop=sel;cropOff()},nocrop:()=>cropOff(),
    save:async()=>{const [t,ext]=$(".sf",el).value.split("|"),c=result(),b=await blob(c,t,.85),a=document.createElement("a");a.href=URL.createObjectURL(b);a.download=name+"."+ext;document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(a.href),4000);
      saved={ext,size:b.size};$(".sinfo",el).textContent=`Записано: ${name}.${ext} (${kb(b.size)}). Файлът е в папката „Изтегляния“.`},
    chk:()=>{const info={...S,rot:((S.rot%4)+4)%4,out:result(),saved,ref};const r=o.goals.map(g=>[g.f(info),g]);
      $$(".gl li",el).forEach((li,i)=>li.className=r[i][0]?"ok":"bad");const n=r.filter(x=>x[0]).length,fb=$(".k6goal .fbk",el);
      fb.className="fbk "+(n==r.length?"ok":"bad");fb.innerHTML=n==r.length?"✔ Браво! Всички условия са изпълнени.":`Изпълнени: ${n} от ${r.length}. `+r.filter(x=>!x[0]).map(x=>x[1].h||"").filter(Boolean).slice(0,1).join("")}};
  const tg=on=>{$$('[data-a="ok"],[data-a="nocrop"],.cn',el).forEach(b=>b.hidden=!on);const c=$('[data-a="crop"]',el);if(c)c.hidden=on;render()};
  const cropOff=()=>{cropMode=false;sr.hidden=true;tg(false)};
  $$("[data-a]",el).forEach(b=>b.addEventListener("click",()=>{act[b.dataset.a]();if(!["crop","ok","nocrop","reset","save","chk"].includes(b.dataset.a))render();else if(b.dataset.a=="reset")render()}));
  ["br","ct"].forEach(k=>{const i=$("."+k,el);if(i)i.oninput=()=>{S[k]=+i.value;render()}});
  const ws=$(".ws",el);if(ws)ws.oninput=()=>{S.w=+ws.value;render()};
  const wn=$(".wn",el);if(wn)wn.onchange=wn.onkeyup=e=>{const v=Math.round(+wn.value);if(v>=20&&(e.type=="change"||e.key=="Enter")){S.w=v;render()}};
  const sf=$(".sf",el);if(sf)sf.onchange=render;
  $(".up input",el).onchange=e=>{const f=e.target.files[0];if(!f)return;name=f.name.replace(/\.[^.]+$/,"")+"-obrabotena";const im=new Image();im.onload=()=>{const k=Math.min(1,1600/Math.max(im.width,im.height)),c=cv(Math.round(im.width*k),Math.round(im.height*k));
    c.getContext("2d").drawImage(im,0,0,c.width,c.height);load(c);ref=stats(c);["br","ct"].forEach(k=>{const i=$("."+k,el);if(i)i.value=0});cropOff();URL.revokeObjectURL(im.src)};im.src=URL.createObjectURL(f)};
  /* изрязване с плъзгане */
  let p0=null;const pos=e=>{const r=ed.getBoundingClientRect();return[Math.min(1,Math.max(0,(e.clientX-r.left)/r.width)),Math.min(1,Math.max(0,(e.clientY-r.top)/r.height))]};
  const showSel=()=>{if(!sel){sr.hidden=true;return}const r=ed.getBoundingClientRect(),s=stage.getBoundingClientRect();sr.hidden=false;
    Object.assign(sr.style,{left:(r.left-s.left+sel[0]*r.width)+"px",top:(r.top-s.top+sel[1]*r.height)+"px",width:sel[2]*r.width+"px",height:sel[3]*r.height+"px"})};
  ed.addEventListener("pointerdown",e=>{if(!cropMode)return;e.preventDefault();ed.setPointerCapture(e.pointerId);p0=pos(e);sel=[p0[0],p0[1],0,0];showSel()});
  ed.addEventListener("pointermove",e=>{if(!cropMode||!p0)return;const p=pos(e);sel=[Math.min(p0[0],p[0]),Math.min(p0[1],p[1]),Math.abs(p[0]-p0[0]),Math.abs(p[1]-p0[1])];showSel()});
  ed.addEventListener("pointerup",()=>{p0=null});
  render()}
/* сравнение „преди / след“: items=[{t:"надпис",rot,fh,br,ct,w}] – w е ширина в пиксели (по-малка → по-едри пиксели) */
function cmp(id,items){const el=document.getElementById(id);if(!el)return;el.classList.add("k6cmp");const src=scene(400,300);
  el.innerHTML=items.map(()=>`<figure><canvas></canvas><figcaption></figcaption></figure>`).join("");
  $$("figure",el).forEach((f,i)=>{const it=items[i];let c=orient(src,it.rot||0,it.fh||0);
    if(it.w){const W=it.w,H=Math.round(W*c.height/c.width),n=cv(W,H);n.getContext("2d").drawImage(c,0,0,W,H);c=n;$("canvas",f).classList.add("pix")}
    c=bc(c,it.br||0,it.ct||0);const k=$("canvas",f);k.width=c.width;k.height=c.height;k.getContext("2d").drawImage(c,0,0);$("figcaption",f).innerHTML=it.t})}
/* помощни проверки за целите на упражненията */
const G6={
  orient:i=>i.rot==3&&!i.fh,
  light:i=>{const s=stats(i.out);return Math.abs(s.mean-i.ref.mean)<=i.ref.mean*.18},
  contrast:i=>{const s=stats(i.out);return s.sd>=i.ref.sd*.8},
  crop:i=>!!i.crop&&i.crop[2]*i.crop[3]<.8,
  width:n=>i=>i.out.width==n||Math.abs(i.out.width-n)<=5,
  savedAs:ext=>i=>!!i.saved&&i.saved.ext==ext};

/* ---------- 8. пиксел-арт (коледна работилница): платно 16 × 16 или 32 × 32, лупа за рисуване, шаблони,
   изтегляне като PNG/JPG/BMP в истински размер или увеличено ×4 / ×10 (файлът е малък и пикселите не личат) ---------- */
function pixart(id){const el=document.getElementById(id);if(!el)return;el.classList.add("k6box");
  let N=32,Z=1,K=4,SM=1;
  const COL={r:["#dc2626","червено"],g:["#16a34a","зелено"],d:["#14532d","тъмнозелено"],y:["#facc15","жълто"],o:["#f97316","оранжево"],w:["#ffffff","бяло"],
    s:["#bae6fd","светлосиньо"],u:["#2563eb","синьо"],p:["#ec4899","розово"],b:["#92400e","кафяво"],e:["#9ca3af","сиво"],k:["#1f2937","черно"]};
  const TPL={"Елха":[".......y........","......yyy.......",".......y........",".......g........","......ggg.......",".....ggrgg......","....gggggug.....",".....ggggg......",
      "....gyggggg.....","...gggggrggg....","..ggrggggggug...","....ggggggg.....","...gguggggyg....",".gggrggggggygg..",".......b........","......bbb......."],
    "Снежен човек":["................","......kkkk......","......kkkk......",".....kkkkkk.....","......wwww......",".....wkwwkw.....",".....wwwooo.....","......wwww......",
      "....rrrrrrrr....","....wwwwrwww....","...wwwwkwwwww...","..wwwwwwwwwwww..","..wwwwwkwwwwww..","..wwwwwwwwwwww..","...wwwwwwwwww...","................"],
    "Подарък":["................",".....r....r.....","......r..r......",".......rr.......","..uuuuurruuuuu..","..uuuuurruuuuu..","..uuuuurruuuuu..","..uuuuurruuuuu..",
      "..rrrrrrrrrrrr..","..rrrrrrrrrrrr..","..uuuuurruuuuu..","..uuuuurruuuuu..","..uuuuurruuuuu..","..uuuuurruuuuu..","..uuuuurruuuuu..","................"],
    "Звезда":["................",".......y........",".......y........","......yyy.......","......yyy.......","yyyyyyyyyyyyyyy.",".yyyyyyyyyyyyy..","..yyyyyyyyyyy...",
      "...yyyyoyyyy....","...yyyyyyyyy....","..yyyyyyyyyyy...","..yyyy...yyyy...",".yyy.......yyy..",".yy.........yy..","................","................"]};
  /* шаблони 32 × 32 – нарисувани отделно, по-фини (не са уголемени 16 × 16) */
  const TPL32={"Елха":["................................", "...............yy...............", "...............yy...............", ".............yyyyyy.............", "..............yyoy..............", "..............yyyy..............", "..............ygdy..............", "..............gggd..............", ".............ggggdd.............", "............ggggdddrr...........", "...........ygggggddrr...........", "..........ggyggggddddy..........", ".........ggggrrggdddydd.........", "...........wwrryyyyyd...........", "..........ggggggdgdddd..........", ".........ggggggggdddddd.........", "........yggggggggduudddd........", ".......ggygggggggduuddddd.......", "......ggggyyggggggddddddyd......", "..........wwwyggggdwww..........", "........ggggggyooyyyyddd........", ".......ggggppggooggdddddd.......", "......gggggppggggggddrrddd......", ".....gyyggggggggggggdrrdddd.....", "....ggggygggggggggggdddddddd....", "...gggggguuygggggppggdddooyyd...", ".........uu......pp.....oo......", "..............bbbk..............", "..............bbbk..............", "..............bbbk..............", "..............bbbk..............", "................................"],
    "Снежен човек":[".............kkkkkkk............", ".............kkkkkkk............", ".............kkkkkkk............", ".............rrrrrrr............", "...........kkkkkkkkkkk..........", "...........ewwwwwwse............", "...........ewwwwwwwse...........", "...........ewwkwwwkse...........", ".....b.....ewwwwwwwse.......b...", ".....b.....ewwwwooose.......b...", "....b.b....eswwwwsso......bbb...", ".....bb....ewwkkwkk.......bb....", ".......bb..rrrrrrrrrrr..bb......", "........b..rrrrrrrrrrr..b.......", ".........bbwwwwwwwrrsebb........", "...........bwwwwkwrrsb..........", "..........ewwwwwwwrrse..........", "..........eswwwwwwyyse..........", "...........ewwwwkwsse...........", "..........ewwwwwwwwse...........", ".........ewwwwwwwwwwse..........", "........ewwwwwwwwwwwwse.........", "........ewwwwwwwkwwwwsse........", "........ewwwwwwwwwwwwsse........", "........ewwwwwwwwwwwwsse........", "........ewwwwwwwkwwwwsse........", "........ewwwwwwwwwwwwsse........", "........eswwwwwwwwwwssse........", ".........eswwwwwwwwwsse.........", "..........eswwwwwwssse..........", "...........esssssssse...........", "............esssssse............"],
    "Подарък":["................................", "................................", "........rrrrr......rrrrr........", ".......rrrrrrr....rrrrrrr.......", ".......rrr.rrr....rrr.rrr.......", "......rrr...rrrrrrrr...rrr......", "......rrr...rrroorrr...rrr......", ".......rrr.rrrroorrrr.rrr.......", ".......rrrrrrrrrrrrrrrrrr.......", "........rrrrr.rrrr.rrrrr........", "...sssssssssrrrrrrrrsssssssss...", "...rrrrrrrrrrrrrrrrrrrrrrrrrr...", "...roorrrrrrrrrrrrrrrrrrrroor...", "...rrrrrrrrrrrrrrrrrrrrrrrrrr...", "...uuuuuuuuuuurrrruuuuuuuuuuu...", "....kkkkkkkkkkrrrrkkkkkkkkkk....", "....usuuuuuusurrorusuuuuuusu....", "....suuuuuusuurrorsuuuuuusuu....", "....uuuuuusuuurroruuuuuusuuu....", "....uuuuusuuuurroruuuuusuuuu....", "....uuuusuuuuurroruuuusuuuuu....", "....uuusuuuuuurroruuusuuuuuu....", "....uusuuuuuusrroruusuuuuuus....", "....usuuuuuusurrorusuuuuuusu....", "....suuuuuusuurrorsuuuuuusuu....", "....uuuuuusuuurroruuuuuusuuu....", "....uuuuusuuuurroruuuuusuuuu....", "....uuuusuuuuurroruuuusuuuuu....", "....uuusuuuuuurroruuusuuuuuu....", "....uusuuuuuusrroruusuuuuuus....", "....usuuuuuusurrorusuuuuuusu....", "................................"],
    "Звезда":["................................", "................................", "...s............................", "..sss...........................", "...s...........oo...........s...", "...............oo..........sss..", "...............yy...........s...", "..............oyyo..............", "..............owyo..............", ".............oywyyo.............", ".............oyyyyo.............", ".............owyyyo.............", "...ooooooooooyyyyyyoooooooooo...", "...ooyyyyyyyywyyyyyyyyyyyyyoo...", ".....oyywwyyyyyyyyyyyyyyyyo.....", "......oyyyyyyyyyyyyyyyyyyo......", ".......ooyyyyyyyyyyyyyyoo.......", ".........oyyyyyyyyyyyyo.........", "..........oyyyyyyyyyyo..........", "..........oyyyyyyyyyyo..........", "..........oyyyyyyyyyyo..........", "..........yyyyyyyyyyyy..........", ".........oyyyyyooyyyyyo.........", ".........oyyyyo..oyyyyo.........", ".........yyyoo....ooyyy.........", "........oyyo........oyyo........", "........oyo..........oyo........", "........o..............o........", ".....s....................s.....", "................................", "................................", "................................"],
    "Камбанка":["................................", ".........g....rrrr....g.........", ".........ggg..rrrr.gggg.........", "........ggggggrrrrgggggg........", "........gggg.errrre.gggg........", "............eyyrrooe............", "...........eyyyyyyooe...........", "..........eyyyyyyyooe...........", "..........eyyyyyyyoooe..........", "..........eywyyyyyyooe..........", ".........eyyyyyyyyyooe..........", ".........eyyyyyyyyyoooe.........", ".........eyyyyyyyyyoooe.........", ".........eywyyyyyyyoooe.........", ".........eyyyyyyyyyoooe.........", ".........eyyyyyyyyyoooe.........", "........eyywyyyyyyyooooe........", "........eyyyyyyyyyyooooe........", "........eyyyyyyyyyyooooe........", "........eyyyyyyyyyyooooe........", "........eyyyyyyyyyyooooe........", ".......eyyyyyyyyyyyoooooe.......", "......eyyyyyyyyyyyyooooooe......", ".....eyyyyyyyyyyyyyyooooooe.....", "....eyyyyyyyyyyyyyyyoooooooe....", "....eoooooooooooooooooooooooe...", "....eoooooooooobboooooooooooe...", ".....eeeeeeeeebbbbeeeeeeeeee....", "..............bbbb..............", "..............bbbb..............", "...............bb...............", "................................"],
    "Свещ":["................................", "...............o................", "...............o................", "..............ooo...............", ".........y...ooyoo....y.........", ".............ooyoo..............", "............ooyyyoo.............", "............oyyyyo..............", ".......y.....oyyy.......y.......", "..............oy................", "...............kk...............", "...............kk...............", "............wrrrwrrw............", "............rwrrwrpw............", "............rwrrwrpr............", "............rwrrrrrr............", "............rwrrrrpr............", "............rwrrrrpr............", "............rwrrrrrr............", "............rwrrrrpr............", "............rwrrrrpr............", "............rwrrrrrr............", "............rwrrrrpr............", "............rwrrrrpr............", "............rwrrrrrr............", "............rwrrrrpr............", "............rrrrrrpr............", "............rrrrrrrr............", "........eeeeeeeeeeeeeeee........", "........eeeeeeeeeeeeeeee........", "......eeeeeeeeeeeeeeeeeeee......", "................................"],
    "Джинджифилово човече":["................................", ".............eeeeee.............", "............ebbbbbbe............", "...........ebbbbbbbbe...........", "..........ebbbbbbbbbbe..........", "..........ebbbbbbbbbbe..........", "..........ebbbkbbbkbbe..........", "..........ebbbbbbbbbbe..........", "..........ebbwbbbbbwbe..........", "..........ebbbwwwwwbbe..........", "...........ebbbbbbbbe...........", ".........eeeebbbbbbeeee.........", "......eeebbbbbbbbbbbbbbee.......", "....eebbbbbbbgggrgggbbbbbeee....", "...ebbbbbbbbbbbbbbbbbbbbbbbbe...", "..ebbbbbbbbbbbbbrbbbbbbbbbbbbe..", "..ebwwbbbbbbbbbbbbbbbbbbbbbwwe..", "..ebwwbbbbbbbbbbbbbbbbbbbbbwwe..", "..ebbbeeeebbbbbbbbbbbbeeebbbbe..", "...eee...ebbbbbbrbbbbbe..eeee...", ".........ebbbbbbbbbbbbe.........", ".........ebbbbbbbbbbbbe.........", ".........ebbbbbbbbbbbbe.........", ".........ebbbbbbrbbbbbe.........", "........ebbbbbbbbbbbbbbe........", "........ebbbbbbebbbbbbbe........", "........ebbbbbbeebbbbbbe........", "........ebbbbbbeebbbbbbe........", "........ebwwwbe.ebbwwwbe........", "........ebbbbbe..ebbbbbe........", ".........eeeee....eeeee.........", "................................"],
    "Шапка на Дядо Коледа":["................................", "................................", "................................", "................................", "...................eeee.........", "...............eeeerrrre........", "..............errrrrrrrre.......", ".............errrrrrrrrrre......", "............errrrrrrrrrrrre.....", "...........errrrrrrrrrrrrrre....", "..........errrrrrrrrrrrrrrrre...", ".........errrrrrrrrrrrrrrrrre...", ".........errprrrrrrrreeerrrre...", "........errrrrrrrrrrrre.erre....", "........errrrrrrrrrrrre.eewwee..", "........errprrrrrrrrrreewwwwwwe.", ".......errrrrrrrrrrrrrrewwwwwwe.", ".......errprrrrrrrrrrrrwwwwsswwe", ".......errrrrrrrrrrrrrrwwwssswwe", "......errrrrrrrrrrrrrrrrwwssswe.", "......errrrrrrrrrrrrrrrrwwwwwwe.", "......errrrrrrrrrrrrrrrrrewwee..", "....eerrrrrrrrrrrrrrrrrrreee....", "...ewwwwwwwwwwwwwwwwwwwwwwwwe...", "...eswwswwswwswwswwswwswwswwe...", "...ewwwwwwwwwwwwwwwwwwwwwwwwe...", "...ewwwwwwwwwwwwwwwwwwwwwwwwe...", "...esssssssssssssssssssssssse...", "...esssssssssssssssssssssssse...", "....eeeeeeeeeeeeeeeeeeeeeeee....", "................................", "................................"],
    "Чорап":[".....................eee........", "....................eyyye.......", "........eeeeeeeeeeeeeyyye.......", ".......ewwwwwwwwwwwwwyyye.......", ".......ewwwwwwwwwwwwwwwe........", ".......ewwwwwwwwwwwwwwwe........", ".......ewwwwwwwwwwwwwwwe........", ".......essssssssssssssse........", ".......essssssssssssssse........", "........eerrrrrrrrrreee.........", ".........errrrrrrrrre...........", ".........errrrrrrrrre...........", ".........errrrrrrrrre...........", ".........egggggggggge...........", ".........egggggggggge...........", ".........errrrrrrrrre...........", ".........errrrrrrrrre...........", ".........errrrrrrrrre...........", ".........errrrrrrrrre...........", ".........egggggggggge...........", ".........egggggggggggeee........", ".........errrrrrrrrrrrrre.......", ".........errrrrrrrrrrrrrre......", "........errrrrrrrrrrrrrrrre.....", "........errrrrrrrrrrrrrwwwe.....", "........erwwwwrrrrrrrrwwwwwe....", ".........ewwwwrrrrrrrwwwwwwe....", "..........ewwwrrrrrrrwwwwwe.....", "...........ewwrrrrrrrrwwwe......", "............errrrrrrrrrwe.......", ".............eeeeeeeeeee........", "................................"],
    "Снежинка":["................................", "................................", "................................", "........su............us........", ".........u.u........u.u.........", ".........uuu........uuu.........", "........uuuu.u....u.uuuu........", ".........uuu.u....u.uuu.........", "...........u.u....u.u...........", ".........uuuuu....uuuuu.........", "..........uuuu....uuuu..........", ".............u....u.............", ".............uu..uu.............", "...u...u......ussu......u...u...", "...uu..uu.....ssss.....uu..uu...", "....uu..uu...sswwss...uu..uu....", ".suuuuuuuuuuusswwssuuuuuuuuuuus.", "...uu..uu.....ssss.....uu..uu...", "...u...u......ussu......u...u...", ".............uu..uu.............", ".............u....u.............", "..........uuuu....uuuu..........", ".........uu.uu....uuuuu.........", "...........u.u....u.u...........", ".........uuu.u....u.uuu.........", "........uuuu.u....u.uuuu........", ".........uuu........uuu.........", ".........u.u........u.u.........", "........su............us........", "................................", "................................", "................................"],
    "Бастунче":["...........eeeeeeeee............", "..........errwwwwrrwe...........", ".........errwwwwrrwwwe..........", "........errwwwwrrwwwwre.........", ".......errwwwwrrwwwwrrwe........", "......errwwwwrrwwwwrrwwwe.......", ".....errwwwwrreeewrrwwwwre......", ".....erwwwwrre...erwwwwrre......", ".....ewwwwrre.....ewwwrrwe......", ".....ewwwrre.......ewrrwwe......", ".....ewwrrwe.......errwwwe......", ".....ewrrwwe.......erwwwwe......", "......erwwe........ewwwwre......", ".......eee.........ewwwrre......", "...................ewwrrse......", "...................ewrrswe......", "...................errwwwe......", "...................erwwwwe......", "...................ewwwwre......", "...................ewwwrre......", "...................ewwrrse......", "...................ewrrswe......", "...................errwwwe......", "...................erwwwwe......", "...................ewwwwre......", "...................ewwwrre......", "...................ewwrrse......", "...................ewrrswe......", "...................errwwwe......", "...................erwwwwe......", "....................ewwwe.......", ".....................eee........"],
    "Ръкавица":["................................", "................................", "................................", "...............eee..............", "............eeeuuue.............", "...........euuuuuuuee...........", "..........euuuuuuuuuue..........", ".........euuuuuuuuuuuue.........", ".........euuuuuuuuuuuue.........", "........euuuuuwuuwuuuue.........", "........euuuuuwuuwuuuue.........", ".......euuuuuuuuuuuuuuue.e......", ".......euuuuwuuwuuwuuuueeue.....", ".......euuuuwuuwuuwuuuueuuue....", ".......euuuuuuuuuuuuuuuuuuuue...", ".......euuuuuwuuwuuwuuuuuuuuue..", ".......euuuuuwuuwuuwuuuuuuuue...", ".......euuuuuuuuuuuuuuuuuuuue...", "........euuuwuuwuuwuuuuuuuue....", "........euuuwuuwuuwuuuuuuue.....", "........euuuuuuuuuuuuuuuuue.....", "........euuuuuuuuuuuuuuuue......", "........euuuuuuuuuuuuuuuue......", "........euuuuuuuuuuuuuuue.......", ".......ewwwwwwwwwwwwwwwwwe......", ".......eswswswswswswswswse......", ".......ewwwwwwwwwwwwwwwwwe......", ".......ewswswswswswswswsse......", ".......ewwwwwwwwwwwwwwwwwe......", ".......ewwwwwwwwwwwwwwwwwe......", "........eeeeeeeeeeeeeeeee.......", "................................"]};
  /* Scale2x: от 16 × 16 прави 32 × 32 с по-гладки наклонени линии */
  const up2=(v,n)=>{const o=Array(4*n*n).fill("");
    for(let y=0;y<n;y++)for(let x=0;x<n;x++){const P=v[y*n+x],A=y>0?v[(y-1)*n+x]:P,D=y<n-1?v[(y+1)*n+x]:P,C=x>0?v[y*n+x-1]:P,B=x<n-1?v[y*n+x+1]:P,m=2*n,i=2*y*m+2*x;
      o[i]=C==A&&C!=D&&A!=B?A:P;o[i+1]=A==B&&A!=C&&B!=D?B:P;o[i+m]=D==C&&D!=B&&C!=A?C:P;o[i+m+1]=B==D&&B!=A&&D!=C?D:P}return o};
  const down2=(v,n)=>{const m=n/2,o=Array(m*m).fill("");for(let y=0;y<m;y++)for(let x=0;x<m;x++)o[y*m+x]=v[2*y*n+2*x]||v[2*y*n+2*x+1]||v[(2*y+1)*n+2*x]||v[(2*y+1)*n+2*x+1];return o};
  /* шаблонът е за оцветяване: остава тънък черен контур около областите, вътрешността е празна;
     сенките се броят към основния цвят, а малките детайли (очи, копчета, играчки до 6 пиксела) остават цветни */
  const GRP={d:"g",o:"y",s:"w",p:"r"};
  const fromTpl=k=>{const v=(N==32?TPL32[k]:TPL[k]).join("").split("").map(ch=>ch=="."?"":ch),gp=v.map(c=>c&&(GRP[c]||c)),id=Array(N*N).fill(-1),sz=[];
    for(let i=0;i<N*N;i++)if(gp[i]&&id[i]<0){const n=sz.length,st=[i];id[i]=n;let c=0;while(st.length){const j=st.pop();c++;const x=j%N,y=(j-x)/N;
      [[x-1,y],[x+1,y],[x,y-1],[x,y+1]].forEach(([a,b])=>{if(a<0||b<0||a>=N||b>=N)return;const q=b*N+a;if(id[q]<0&&gp[q]==gp[j]){id[q]=n;st.push(q)}})}sz.push(c)}
    const big=i=>gp[i]&&sz[id[i]]>6;
    return v.map((ch,i)=>{if(!ch)return"";if(ch=="e")return"k";if(!big(i))return ch;const x=i%N,y=(i-x)/N;
      return [[x-1,y],[x+1,y],[x,y-1],[x,y+1]].some(([a,b])=>{if(a<0||b<0||a>=N||b>=N)return true;const q=b*N+a;return !v[q]||(big(q)&&id[q]!=id[i]&&id[q]<id[i])})?"k":""})};
  let a=fromTpl("Елха"),col="r",tool="pen",down=false,hist=[];
  const sw=Object.entries(COL).map(([k,[c,n]])=>`<button type="button" data-c="${k}" title="${n}" aria-label="${n}" style="background:${c}"${k==col?' class="on"':''}></button>`).join("");
  el.innerHTML=`<div class="k6pa"><div><div class="k6pw"><div class="k6grid k6pg"></div></div>
  <p class="note" style="text-align:center">Рисувай с мишката или с пръст. Шахматното поле означава <b>прозрачен</b> пиксел. С <b>лупата</b> увеличаваш платното, за да рисуваш точно; файлът, който изтегляш, не се променя от лупата.</p>
  <div class="lb">Как ще изглежда изтегленият файл (в истински размер)</div><div class="k6prev"><canvas></canvas><span class="pvl"></span></div></div>
  <div class="k6ctl"><div class="lb">Платно</div><div class="k6tabs nn"><button type="button" data-n="16">16 × 16 – едри пиксели</button><button type="button" data-n="32" class="on">32 × 32 – по-фина рисунка</button></div>
  <div class="lb">Лупа (само за рисуването)</div><div class="k6tabs zz"><button type="button" data-z="1" class="on">100 %</button><button type="button" data-z="2">200 %</button><button type="button" data-z="3">300 %</button></div>
  <div class="lb">Започни от шаблон</div><div class="k6tabs tpl"></div>
  <div class="lb">Инструмент</div><div class="k6tabs tl"><button type="button" data-k="pen" class="on">Молив</button><button type="button" data-k="fill">Запълване с цвят</button><button type="button" data-k="er">Гума</button><button type="button" data-k="mv" class="mvb" hidden>Премести платното</button><button type="button" class="un">Отмени</button></div>
  <div class="lb">Цвят</div><div class="k6pal">${sw}</div>
  <div class="k6size"><span>Оцветени пиксели</span><b class="cnt"></b><span class="ncol"></span></div>
  <div class="lb">Размер на файла при изтегляне</div><div class="k6tabs kk"><button type="button" data-k="1">Истински</button><button type="button" data-k="4" class="on">Увеличен ×4</button><button type="button" data-k="10">Голям ×10</button></div>
  <div class="k6tabs sm" style="margin-top:8px"><button type="button" data-s="1" class="on">Гладки ръбове</button><button type="button" data-s="0">Квадратни пиксели</button></div>
  <p class="note dsz" style="margin:6px 0 8px"></p>
  <div class="k6btns"><button type="button" class="btn" data-f="png">PNG</button><button type="button" class="btn ghost" data-f="jpg">JPG</button><button type="button" class="btn ghost" data-f="bmp">BMP</button></div>
  <div class="scroll"><table class="k6pt"><thead><tr><th>Формат</th><th>Размер на файла</th><th>Прозрачният фон</th></tr></thead><tbody>
  <tr><td>PNG</td><td class="zp">…</td><td>остава прозрачен</td></tr><tr><td>JPG</td><td class="zj">…</td><td>става бял</td></tr><tr><td>BMP</td><td class="zb">…</td><td>става бял</td></tr></tbody></table></div></div></div>`;
  const gr=$(".k6pg",el),wrap=$(".k6pw",el);let cells=[];
  const build=()=>{$(".tpl",el).innerHTML=Object.keys(N==32?TPL32:TPL).map(t=>`<button type="button" data-t="${t}">${t}</button>`).join("")+`<button type="button" data-t="">Празно платно</button>`;gr.style.setProperty("--n",N);gr.style.width=Z*100+"%";gr.style.maxWidth=Z*420+"px";gr.innerHTML=Array.from({length:N*N},(_,i)=>`<i data-i="${i}"></i>`).join("");cells=$$("i",gr);
    $(".mvb",el).hidden=Z==1;if(Z==1&&tool=="mv")setTool("pen");paint()};
  const setTool=k=>{tool=k;$$(".tl button[data-k]",el).forEach(x=>x.classList.toggle("on",x.dataset.k==k));gr.style.touchAction=k=="mv"?"pan-x pan-y":"none";gr.style.cursor=k=="mv"?"grab":""};
  const paint=()=>{cells.forEach((c,i)=>c.style.background=a[i]?COL[a[i]][0]:"");
    const n=a.filter(Boolean).length,u=new Set(a.filter(Boolean)).size;$(".cnt",el).textContent=`${n} от ${N*N}`;$(".ncol",el).textContent=u?`${u} ${u==1?"цвят":"цвята"}`:"";
    $(".dsz",el).innerHTML=`Файлът ще е <b>${N*K} × ${N*K} пиксела</b>`+(K==1?" – колкото е платното; на екрана изглежда мъничък."+(SM?" В истински размер изглаждане няма – всеки пиксел от платното е един пиксел във файла.":""):SM?" – рисунката се уголемява и ръбовете се <b>изглаждат</b>, затова пикселите не личат.":` – всеки пиксел от платното става квадратче ${K} × ${K}.`);
    const pc=$(".k6prev canvas",el),d=draw(null);pc.width=d.width;pc.height=d.height;pc.getContext("2d").drawImage(d,0,0);$(".pvl",el).textContent=`${d.width} × ${d.height}`;sizes()};
  /* при изглаждане: Scale2x няколко пъти (стъпалата по наклонените ръбове стават гладки линии), после смаляване до размера на файла – ръбовете се омекотяват */
  const RGB=Object.fromEntries(Object.entries(COL).map(([k,[h]])=>[k,[1,3,5].map(i=>parseInt(h.slice(i,i+2),16))]));
  const draw=(bg)=>{const W=N*K,c=cv(W,W),x=c.getContext("2d");if(bg){x.fillStyle=bg;x.fillRect(0,0,W,W)}
    if(!SM||K==1){a.forEach((v,i)=>{if(v){x.fillStyle=COL[v][0];x.fillRect(i%N*K,Math.floor(i/N)*K,K,K)}});return c}
    let v=a,n=N;while(n<W*1.6){v=up2(v,n);n*=2}
    const big=cv(n,n),bx=big.getContext("2d"),im=bx.createImageData(n,n);
    v.forEach((ch,i)=>{if(ch){const q=RGB[ch];im.data.set([q[0],q[1],q[2],255],i*4)}});bx.putImageData(im,0,0);
    x.imageSmoothingEnabled=true;x.imageSmoothingQuality="high";x.drawImage(big,0,0,W,W);return c};
  const bmp=()=>{const c=draw("#fff");return bmpEnc(c.width,c.height,24,c.getContext("2d").getImageData(0,0,c.width,c.height).data)};
  const get=f=>f=="bmp"?Promise.resolve(bmp()):f=="jpg"?blob(draw("#fff"),"image/jpeg",.9):blob(draw(),"image/png");
  let tm;const sizes=()=>{clearTimeout(tm);tm=setTimeout(async()=>{for(const[f,k]of[["png","zp"],["jpg","zj"],["bmp","zb"]]){const b=await get(f);$("."+k,el).textContent=b?kb(b.size):"–"}},250)};
  const fill=(i,to)=>{const from=a[i];if(from===to)return;const st=[i];while(st.length){const j=st.pop();if(a[j]!==from)continue;a[j]=to;const x=j%N,y=(j-x)/N;
    if(x>0)st.push(j-1);if(x<N-1)st.push(j+1);if(y>0)st.push(j-N);if(y<N-1)st.push(j+N)}};
  const at=e=>{const t=document.elementFromPoint(e.clientX,e.clientY);return t&&t.parentNode==gr?+t.dataset.i:-1};
  const act=(i,first)=>{if(i<0)return;if(tool=="fill"){if(first)fill(i,col)}else a[i]=tool=="er"?"":col;paint()};
  const save=()=>{hist.push(a.slice());if(hist.length>40)hist.shift()};
  let mv=null;
  gr.addEventListener("pointerdown",e=>{if(tool=="mv"){if(e.pointerType=="mouse"){mv=[e.clientX,e.clientY,wrap.scrollLeft,wrap.scrollTop];gr.style.cursor="grabbing"}return}
    e.preventDefault();save();down=true;try{gr.setPointerCapture(e.pointerId)}catch(_){}act(at(e),true)});
  gr.addEventListener("pointermove",e=>{if(mv){wrap.scrollLeft=mv[2]-(e.clientX-mv[0]);wrap.scrollTop=mv[3]-(e.clientY-mv[1]);return}if(down&&tool!="fill")act(at(e))});
  const up=()=>{down=false;if(mv){mv=null;gr.style.cursor="grab"}};gr.addEventListener("pointerup",up);gr.addEventListener("pointercancel",up);gr.addEventListener("pointerleave",()=>{if(mv)up()});
  const tabs=(sel,key,fn)=>$(sel,el).onclick=e=>{const b=e.target.closest("button");if(!b)return;$$(sel+" button",el).forEach(x=>x.classList.toggle("on",x==b));fn(b.dataset[key])};
  tabs(".nn","n",v=>{v=+v;if(v==N)return;save();a=v==32?up2(a,16):down2(a,32);N=v;hist=[];build()});
  tabs(".zz","z",v=>{Z=+v;build()});
  tabs(".kk","k",v=>{K=+v;paint()});
  tabs(".sm","s",v=>{SM=+v;paint()});
  $(".tpl",el).onclick=e=>{const b=e.target.closest("button");if(!b)return;save();a=b.dataset.t?fromTpl(b.dataset.t):Array(N*N).fill("");paint()};
  $(".tl",el).onclick=e=>{const b=e.target.closest("button");if(!b)return;if(b.classList.contains("un")){if(hist.length&&hist[hist.length-1].length==N*N){a=hist.pop();paint()}return}setTool(b.dataset.k)};
  $(".k6pal",el).onclick=e=>{const b=e.target.closest("button");if(!b)return;col=b.dataset.c;$$(".k6pal button",el).forEach(x=>x.classList.toggle("on",x==b));
    if(tool=="er"||tool=="mv")setTool("pen")};
  $(".k6btns",el).onclick=async e=>{const b=e.target.closest("button[data-f]");if(!b)return;const f=b.dataset.f,bl=await get(f);if(!bl)return;
    const l=document.createElement("a");l.href=URL.createObjectURL(bl);l.download="koleda."+f;document.body.appendChild(l);l.click();setTimeout(()=>{URL.revokeObjectURL(l.href);l.remove()},1500)};
  build()}


/* ---------- кодиране на файлове (истински BMP, GIF и TIFF, за да се види точният размер) ---------- */
const WIN16=["000000","800000","008000","808000","000080","800080","008080","c0c0c0","808080","ff0000","00ff00","ffff00","0000ff","ff00ff","00ffff","ffffff"].map(h=>[0,2,4].map(i=>parseInt(h.slice(i,i+2),16)));
const PAL8=(()=>{const p=[];for(let r=0;r<6;r++)for(let g=0;g<7;g++)for(let b=0;b<6;b++)p.push([r*51,Math.round(g*255/6),b*51]);return p})();
/* reduce(c,bits) – картината с 1, 4, 8, 16 или 24 бита за пиксел: {c – новата картина, d – пикселите, idx – номерата в палитрата, pal} */
function reduce(c,bits){const W=c.width,H=c.height,o=cv(W,H),x=o.getContext("2d");x.fillStyle="#fff";x.fillRect(0,0,W,H);x.drawImage(c,0,0);
  const im=x.getImageData(0,0,W,H),d=im.data,n=W*H,idx=bits<=8?new Uint8Array(n):null;
  for(let i=0;i<n;i++){const r=d[i*4],g=d[i*4+1],b=d[i*4+2];let k=0,R=r,G=g,B=b;
    if(bits==1){k=.299*r+.587*g+.114*b>=128?1:0;R=G=B=k*255}
    else if(bits==4){let e0=1e9;for(let j=0;j<16;j++){const p=WIN16[j],e=(p[0]-r)**2+(p[1]-g)**2+(p[2]-b)**2;if(e<e0){e0=e;k=j}}[R,G,B]=WIN16[k]}
    else if(bits==8){k=Math.round(r/51)*42+Math.round(g*6/255)*6+Math.round(b/51);[R,G,B]=PAL8[k]}
    else if(bits==16){R=Math.round(Math.round(r/255*31)*255/31);G=Math.round(Math.round(g/255*63)*255/63);B=Math.round(Math.round(b/255*31)*255/31)}
    if(idx)idx[i]=k;d[i*4]=R;d[i*4+1]=G;d[i*4+2]=B;d[i*4+3]=255}
  x.putImageData(im,0,0);return{c:o,d,idx,pal:bits==1?[[0,0,0],[255,255,255]]:bits==4?WIN16:bits==8?PAL8:null}}
function bmpEnc(W,H,bits,d,idx,pal){const row=Math.ceil(W*bits/32)*4,pn=bits<=8?1<<bits:0,off=54+pn*4,sz=off+row*H,b=new ArrayBuffer(sz),v=new DataView(b),u=new Uint8Array(b);
  v.setUint16(0,0x4D42,true);v.setUint32(2,sz,true);v.setUint32(10,off,true);v.setUint32(14,40,true);v.setInt32(18,W,true);v.setInt32(22,H,true);v.setUint16(26,1,true);v.setUint16(28,bits,true);
  v.setUint32(34,row*H,true);v.setInt32(38,2835,true);v.setInt32(42,2835,true);v.setUint32(46,pn,true);
  for(let i=0;i<pn;i++){const p=pal[i]||[0,0,0];u[54+i*4]=p[2];u[55+i*4]=p[1];u[56+i*4]=p[0]}
  for(let y=0;y<H;y++){const o=off+(H-1-y)*row;for(let x=0;x<W;x++){const i=y*W+x;
    if(bits==24){u[o+x*3]=d[i*4+2];u[o+x*3+1]=d[i*4+1];u[o+x*3+2]=d[i*4]}
    else if(bits==8)u[o+x]=idx[i];else if(bits==4)u[o+(x>>1)]|=x&1?idx[i]:idx[i]<<4;else if(idx[i])u[o+(x>>3)]|=0x80>>(x&7)}}
  return new Blob([b],{type:"image/bmp"})}
function gifEnc(W,H,idx,pal){const o=[],w8=b=>o.push(b&255),w16=v=>{w8(v);w8(v>>8)};
  [..."GIF89a"].forEach(ch=>w8(ch.charCodeAt(0)));w16(W);w16(H);w8(0xF7);w8(0);w8(0);
  for(let i=0;i<256;i++){const p=pal[i]||[0,0,0];w8(p[0]);w8(p[1]);w8(p[2])}
  w8(0x2C);w16(0);w16(0);w16(W);w16(H);w8(0);w8(8);
  const buf=[];let size=9,next=258,dict=new Map(),acc=0,bits=0;
  const emit=c=>{acc|=c<<bits;bits+=size;while(bits>=8){buf.push(acc&255);acc>>>=8;bits-=8}};
  emit(256);let pre=idx[0];
  for(let i=1;i<idx.length;i++){const k=idx[i],key=pre<<8|k,v=dict.get(key);if(v!==undefined){pre=v;continue}
    emit(pre);if(next>(1<<size)-1&&size<12)size++;
    if(next<4096)dict.set(key,next++);else{emit(256);dict.clear();next=258;size=9}
    pre=k}
  emit(pre);if(next>(1<<size)-1&&size<12)size++;emit(257);if(bits>0)buf.push(acc&255);
  for(let i=0;i<buf.length;i+=255){const s=buf.slice(i,i+255);w8(s.length);s.forEach(w8)}
  w8(0);w8(0x3B);return new Blob([new Uint8Array(o)],{type:"image/gif"})}
function tifEnc(W,H,d){const n=W*H*3,E0=12,ifd=8,bps=ifd+2+E0*12+4,xr=bps+6,yr=xr+8,dat=yr+8,b=new ArrayBuffer(dat+n),v=new DataView(b),u=new Uint8Array(b);
  u[0]=u[1]=73;v.setUint16(2,42,true);v.setUint32(4,ifd,true);v.setUint16(ifd,E0,true);let p=ifd+2;
  const E=(tag,type,cnt,val)=>{v.setUint16(p,tag,true);v.setUint16(p+2,type,true);v.setUint32(p+4,cnt,true);if(type==3&&cnt==1)v.setUint16(p+8,val,true);else v.setUint32(p+8,val,true);p+=12};
  E(256,4,1,W);E(257,4,1,H);E(258,3,3,bps);E(259,3,1,1);E(262,3,1,2);E(273,4,1,dat);E(277,3,1,3);E(278,4,1,H);E(279,4,1,n);E(282,5,1,xr);E(283,5,1,yr);E(296,3,1,2);
  [0,2,4].forEach(i=>v.setUint16(bps+i,8,true));v.setUint32(xr,96,true);v.setUint32(xr+4,1,true);v.setUint32(yr,96,true);v.setUint32(yr+4,1,true);
  for(let i=0,j=dat;i<W*H;i++){u[j++]=d[i*4];u[j++]=d[i*4+1];u[j++]=d[i*4+2]}
  return new Blob([b],{type:"image/tiff"})}
const dl=(bl,name)=>{const l=document.createElement("a");l.href=URL.createObjectURL(bl);l.download=name;document.body.appendChild(l);l.click();setTimeout(()=>{URL.revokeObjectURL(l.href);l.remove()},1500)};
const tabs=(el,sel,fn)=>$$(sel,el).forEach(b=>b.onclick=()=>{$$(sel,el).forEach(x=>x.classList.toggle("on",x==b));fn(b)});

/* ---------- 9. брой цветове (дълбочина на цвета) ---------- */
function depth(id){const el=document.getElementById(id);if(!el)return;el.classList.add("k6box");
  const L=[[1,"2 цвята","Всеки пиксел е или <b>черен</b>, или <b>бял</b> – 1 бит е 0 или 1. Достатъчно за чертеж или текст, но не и за снимка."],
    [4,"16 цвята","4 бита дават 2 × 2 × 2 × 2 = <b>16</b> цвята. Програмата избира най-близкия от 16-те – небето и тревата стават на петна."],
    [8,"256 цвята","8 бита дават <b>256</b> цвята (като GIF). Отдалече изглежда добре, но плавните преливания в небето стават на <b>ивици</b>."],
    [16,"65 536 цвята","16 бита дават <b>65 536</b> цвята. Почти не се различава от оригинала."],
    [24,"около 16,7 милиона","24 бита (по 8 за червено, зелено и синьо) дават около <b>16,7 милиона</b> цвята – като естествените цветове в природата. Така се пазят снимките."]];
  const W=480,H=360,src=scene(W,H);let b=24;
  el.innerHTML=`<div class="k6fm"><div class="k6view"><div class="k6win"><canvas class="k6out"></canvas></div><div class="k6det"><span>Увеличено небе около слънцето</span><canvas class="det" width="160" height="80"></canvas></div></div>
  <div class="k6ctl"><p class="lb">Битове за един пиксел</p><div class="k6tabs col">${L.map(([n,t])=>`<button type="button" data-b="${n}" class="${n==b?"on":""}">${n} ${n==1?"бит":"бита"} → ${t}</button>`).join("")}</div>
  <div class="k6size"><span>Брой цветове</span><b class="nc"></b><span class="sz"></span></div><div class="k6pals"></div><p class="ft"></p></div></div>`;
  const out=$(".k6out",el),det=$(".det",el);out.width=W;out.height=H;
  const draw=()=>{const r=reduce(src,b),l=L.find(z=>z[0]==b);out.getContext("2d").drawImage(r.c,0,0);
    const dx=det.getContext("2d");dx.imageSmoothingEnabled=false;dx.drawImage(r.c,300,20,80,40,0,0,160,80);
    $(".nc",el).textContent=b==24?"16 777 216":(2**b).toLocaleString("bg-BG");
    $(".sz",el).innerHTML=`${W} × ${H} пиксела × ${b} ${b==1?"бит":"бита"} = <b>${kb(W*H*b/8)}</b> без компресия`;
    $(".k6pals",el).innerHTML=r.pal&&b<8?r.pal.map(p=>`<i style="background:rgb(${p})"></i>`).join(""):b==8?`<span class="k6grad g8"></span>`:`<span class="k6grad"></span>`;
    $(".ft",el).innerHTML=l[2]};
  tabs(el,"[data-b]",x=>{b=+x.dataset.b;draw()});draw()}

/* ---------- 10. цветови модели RGB и CMYK ---------- */
function rgbcmyk(id){const el=document.getElementById(id);if(!el)return;el.classList.add("k6box");
  let m="rgb";const v={r:255,g:200,b:0,c:0,m:60,y:100,k:0};
  const svgR=`<svg viewBox="0 0 300 260" class="k6mix"><rect width="300" height="260" rx="14" fill="#000"/><g style="isolation:isolate"><circle cx="150" cy="95" r="68" fill="#f00" style="mix-blend-mode:screen"/><circle cx="110" cy="160" r="68" fill="#0f0" style="mix-blend-mode:screen"/><circle cx="190" cy="160" r="68" fill="#00f" style="mix-blend-mode:screen"/></g>
    <g font-family="Inter,Arial,sans-serif" font-weight="700" font-size="14" text-anchor="middle"><text x="150" y="62" fill="#fff">Red</text><text x="70" y="200" fill="#fff">Green</text><text x="232" y="200" fill="#fff">Blue</text><text x="150" y="146" fill="#000">бяло</text></g></svg>`;
  const svgC=`<svg viewBox="0 0 300 260" class="k6mix"><rect width="300" height="260" rx="14" fill="#fff" stroke="#e5e7eb"/><g style="isolation:isolate"><circle cx="150" cy="95" r="68" fill="#0ff" style="mix-blend-mode:multiply"/><circle cx="110" cy="160" r="68" fill="#f0f" style="mix-blend-mode:multiply"/><circle cx="190" cy="160" r="68" fill="#ff0" style="mix-blend-mode:multiply"/></g>
    <g font-family="Inter,Arial,sans-serif" font-weight="700" font-size="14" text-anchor="middle" fill="#1f2937"><text x="150" y="62">Cyan</text><text x="66" y="200">Magenta</text><text x="234" y="200">Yellow</text><text x="150" y="146" fill="#fff">тъмно</text></g></svg>`;
  const SL={rgb:[["r","R – Red (червено)","#dc2626",255],["g","G – Green (зелено)","#16a34a",255],["b","B – Blue (синьо)","#2563eb",255]],
    cmyk:[["c","C – Cyan (синьозелено)","#06b6d4",100],["m","M – Magenta (пурпурно)","#c026d3",100],["y","Y – Yellow (жълто)","#ca8a04",100],["k","K – Black (черно)","#1f2937",100]]};
  el.innerHTML=`<div class="k6fm"><div class="k6view"><div class="k6tabs"><button type="button" data-m="rgb" class="on">RGB – екран</button><button type="button" data-m="cmyk">CMYK – принтер</button></div><div class="mixw" style="margin-top:10px"></div><p class="note mt"></p></div>
  <div class="k6ctl"><div class="sls"></div><div class="k6sw2"><i></i><span class="cv"></span></div></div></div>`;
  const draw=()=>{let r,g,b;if(m=="rgb"){r=v.r;g=v.g;b=v.b;$(".cv",el).innerHTML=`R = ${r} · G = ${g} · B = ${b}<br><small>Светлина: 0 – изключено, 255 – най-ярко</small>`}
    else{const f=x=>1-v[x]/100;r=Math.round(255*f("c")*f("k"));g=Math.round(255*f("m")*f("k"));b=Math.round(255*f("y")*f("k"));$(".cv",el).innerHTML=`C = ${v.c}% · M = ${v.m}% · Y = ${v.y}% · K = ${v.k}%<br><small>Колко мастило от всеки цвят пада върху белия лист</small>`}
    $(".k6sw2 i",el).style.background=`rgb(${r},${g},${b})`};
  const build=()=>{$(".mixw",el).innerHTML=m=="rgb"?svgR:svgC;
    $(".mt",el).innerHTML=m=="rgb"?"<b>RGB</b> смесва <b>светлина</b>: екранът свети с червени, зелени и сини точици. Трите заедно, най-ярко – <b>бяло</b>. Ползват го мониторите, телефоните, скенерите и цифровите фотоапарати.":"<b>CMYK</b> смесва <b>мастила</b> върху бял лист: всяко мастило „поглъща“ част от светлината. Трите заедно дават почти черно, затова принтерът има и отделно <b>черно</b> (K). Ползват го принтерите и печатниците.";
    $(".sls",el).innerHTML=SL[m].map(([k,t,c,mx])=>`<label class="k6sl">${t}: <b>${v[k]}${mx==100?"%":""}</b><input type="range" min="0" max="${mx}" value="${v[k]}" data-k="${k}" style="accent-color:${c}"></label>`).join("");
    $$(".sls input",el).forEach(i=>i.oninput=()=>{v[i.dataset.k]=+i.value;i.previousElementSibling.textContent=i.value+(m=="cmyk"?"%":"");draw()});draw()};
  tabs(el,"[data-m]",x=>{m=x.dataset.m;build()});build()}

/* ---------- 11. векторна графика: линии (форма, дебелина, цвят, вид) и запълване ---------- */
function vec(id){const el=document.getElementById(id);if(!el)return;el.classList.add("k6box");
  const st=[];for(let i=0;i<10;i++){const r=i%2?55:130,t=i*Math.PI/5-Math.PI/2;st.push(`${Math.round(200+r*Math.cos(t))} ${Math.round(155+r*Math.sin(t))}`)}
  const SH={line:["Права линия (отсечка)","M50 240 L350 60",0],curve:["Крива","M30 200 C110 20 230 300 370 70",0],leaf:["Лист (затворена)","M200 25 C300 85 320 200 200 285 C80 200 100 85 200 25 Z",1],star:["Звезда (затворена)","M"+st.join(" L")+" Z",1]};
  const LC=["#166534","#1f2937","#dc2626","#2563eb","#c026d3","#ea580c"],DS={solid:"плътна",dash:"пунктир",dot:"точки"},FL={none:"без запълване",color:"цвят",grad:"преливане",pat:"шаблон (райета)",tex:"текстура (точки)"};
  let s="leaf",w=4,lc=LC[0],ds="solid",fl="color",z=1;
  el.innerHTML=`<div class="k6fm"><div class="k6view"><div class="k6win"><svg class="k6vec" viewBox="0 0 400 310"></svg></div>
  <label class="k6sl" style="margin-top:10px">Увеличение: <b class="zv">1×</b><input type="range" min="1" max="10" value="1" class="zs"></label>
  <p class="lb">Така изглежда файлът (SVG) – само „рецепта“, без пиксели:</p><pre class="k6code"></pre><p class="note bs"></p></div>
  <div class="k6ctl"><p class="lb">Форма</p><div class="k6tabs col sh">${Object.entries(SH).map(([k,v])=>`<button type="button" data-s="${k}" class="${k==s?"on":""}">${v[0]}</button>`).join("")}</div>
  <label class="k6sl">Дебелина: <b class="wv">${w}</b><input type="range" min="1" max="20" value="${w}" class="ws"></label>
  <p class="lb">Цвят на линията</p><div class="k6pal lc">${LC.map(c=>`<button type="button" data-c="${c}" style="background:${c}" class="${c==lc?"on":""}" aria-label="${c}"></button>`).join("")}</div>
  <p class="lb">Вид на линията</p><div class="k6tabs ds">${Object.entries(DS).map(([k,t])=>`<button type="button" data-d="${k}" class="${k==ds?"on":""}">${t}</button>`).join("")}</div>
  <p class="lb">Запълване</p><div class="k6tabs fl">${Object.entries(FL).map(([k,t])=>`<button type="button" data-f="${k}" class="${k==fl?"on":""}">${t}</button>`).join("")}</div><p class="note fn"></p></div></div>`;
  const svg=$(".k6vec",el);
  const DEF=`<defs><linearGradient id="${id}g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#bef264"/><stop offset="1" stop-color="#15803d"/></linearGradient><pattern id="${id}p" width="12" height="12" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="12" height="12" fill="#dcfce7"/><rect width="6" height="12" fill="#22c55e"/></pattern><pattern id="${id}t" width="14" height="14" patternUnits="userSpaceOnUse"><rect width="14" height="14" fill="#fef9c3"/><circle cx="4" cy="4" r="2.5" fill="#ca8a04"/><circle cx="11" cy="10" r="1.8" fill="#a16207"/></pattern></defs>`;
  const draw=()=>{const [nm,d,cl]=SH[s],f=cl?{none:"none",color:"#4ade80",grad:`url(#${id}g)`,pat:`url(#${id}p)`,tex:`url(#${id}t)`}[fl]:"none",
      da=ds=="dash"?` stroke-dasharray="${w*3} ${w*2}"`:ds=="dot"?` stroke-dasharray="0 ${w*2}"`:"";
    const shape=`<path d="${d}" fill="${f}" stroke="${lc}" stroke-width="${w}"${da} stroke-linecap="round" stroke-linejoin="round"/>`;
    const vw=400/z,vh=310/z;svg.setAttribute("viewBox",`${200-vw/2} ${155-vh/2} ${vw} ${vh}`);svg.innerHTML=DEF+shape;
    const code=`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 310">\n  ${shape.replace(/url\(#\w+?(g|p|t)\)/,m=>({g:"преливане",p:"шаблон",t:"текстура"})[m.slice(-2,-1)])}\n</svg>`;
    $(".k6code",el).textContent=code;$(".bs",el).innerHTML=`Размерът на този файл е около <b>${new Blob([code]).size} байта</b>. Същата картина като растерна (400 × 310 пиксела, BMP) – <b>${kb(54+1200*310)}</b>.`;
    $$(".fl button",el).forEach(b=>b.disabled=!cl);$(".fn",el).innerHTML=cl?"Затворените линии могат да се <b>запълват</b> – с цвят, преливане, шаблон или текстура.":"Тази линия не е затворена – няма какво да се запълни. Избери <b>Лист</b> или <b>Звезда</b>.";
    $(".zv",el).textContent=z+"×"};
  tabs(el,".sh [data-s]",b=>{s=b.dataset.s;draw()});tabs(el,".lc [data-c]",b=>{lc=b.dataset.c;draw()});tabs(el,".ds [data-d]",b=>{ds=b.dataset.d;draw()});tabs(el,".fl [data-f]",b=>{fl=b.dataset.f;draw()});
  $(".ws",el).oninput=e=>{w=+e.target.value;$(".wv",el).textContent=w;draw()};$(".zs",el).oninput=e=>{z=+e.target.value;draw()};draw()}

/* ---------- 12. прозрачност: едно лого върху различни фонове ---------- */
function transp(id){const el=document.getElementById(id);if(!el)return;el.classList.add("k6box");
  const F={PNG:1,GIF:1,TIF:1,WEBP:1,JPG:0,BMP:0},BG=["#ffffff","#dbeafe","#fef9c3","#fca5a5"];let f="PNG";
  el.innerHTML=`<p class="lb">Логото е записано като:</p><div class="k6tabs">${Object.keys(F).map(k=>`<button type="button" data-f="${k}" class="${k==f?"on":""}">${k}</button>`).join("")}</div>
  <div class="k6bgs">${BG.map(c=>`<div style="background:${c}"><canvas width="150" height="150"></canvas></div>`).join("")}</div><p class="ft" style="margin-top:10px"></p>`;
  const lg=logo(150);
  const draw=()=>{$$(".k6bgs canvas",el).forEach(c=>{const x=c.getContext("2d");x.clearRect(0,0,150,150);if(!F[f]){x.fillStyle="#fff";x.fillRect(0,0,150,150)}x.drawImage(lg,0,0)});
    $(".ft",el).innerHTML=F[f]?`<b>${f}</b> поддържа <b>прозрачност</b>: около кръга няма нищо и през него се вижда фонът. Логото стои добре върху всеки фон – без допълнителна обработка.`:`<b>${f}</b> не поддържа прозрачност: прозрачните места стават <b>бели</b> и около логото се вижда бял квадрат.`};
  tabs(el,"[data-f]",b=>{f=b.dataset.f;draw()});draw()}

/* ---------- 13. Paint: Запиши като – един файл в различни формати ---------- */
function saveas(id){const el=document.getElementById(id);if(!el)return;el.classList.add("k6box");
  const T=[["mono","Monochrome Bitmap (*.bmp)",".bmp","Черно-бяла картина (1 бит)"],["c16","16 Color Bitmap (*.bmp)",".bmp","16 цвята (4 бита)"],["c256","256 Color Bitmap (*.bmp)",".bmp","256 цвята (8 бита)"],["b24","24-bit Bitmap (*.bmp; *.dib)",".bmp","24 бита – около 16,7 млн. цвята"],
    ["jpg","JPEG (*.jpg; *.jpeg; *.jpe; *.jfif)",".jpg","компресия със загуба"],["gif","GIF (*.gif)",".gif","до 256 цвята"],["tif","TIFF (*.tif; *.tiff)",".tif","високо качество, без компресия"],["png","PNG (*.png)",".png","компресия без загуба"]];
  const W=480,H=360,src=scene(W,H);let t="png",name="ezeroto";const saved={},busy={n:0};
  el.innerHTML=`<div class="k6fm"><div class="k6view"><div class="k6win"><canvas class="k6out" width="${W}" height="${H}"></canvas></div><div class="k6det"><span>Увеличен детайл (×4)</span><canvas class="det" width="160" height="80"></canvas></div></div>
  <div class="k6dlg"><div class="hd">Запиши като (Save As)</div><div class="bd">
  <label>Име на файла (File name):<input class="fnm" value="${name}.png" readonly></label>
  <div class="lbl">Запиши като тип (Save as type):</div><div class="lst" role="listbox">${T.map(([k,n])=>`<button type="button" role="option" data-t="${k}" class="${k==t?"on":""}">${n}</button>`).join("")}</div>
  <p class="warn" hidden></p><div class="k6size"><span class="tn"></span><b class="sz">…</b></div>
  <div class="k6btns"><button type="button" class="btn sv">Запиши</button><button type="button" class="btn ghost dw">Изтегли файла</button></div></div></div></div>
  <p class="lb" style="margin-top:14px">Записаните файлове (както в File Explorer → Подробности)</p><div class="scroll"><table class="k6fe"><thead><tr><th>Име</th><th>Тип</th><th>Размер</th></tr></thead><tbody><tr class="em"><td colspan="3">Избери тип и натисни „Запиши“ – пробвай всички формати.</td></tr></tbody></table></div>`;
  const make=async k=>{if(k=="mono"||k=="c16"||k=="c256"){const b={mono:1,c16:4,c256:8}[k],r=reduce(src,b);return{c:r.c,bl:bmpEnc(W,H,b,r.d,r.idx,r.pal)}}
    if(k=="gif"){const r=reduce(src,8);return{c:r.c,bl:gifEnc(W,H,r.idx,r.pal)}}
    const r=reduce(src,24);if(k=="b24")return{c:r.c,bl:bmpEnc(W,H,24,r.d)};if(k=="tif")return{c:r.c,bl:tifEnc(W,H,r.d)};
    const bl=await blob(r.c,k=="jpg"?"image/jpeg":"image/png",k=="jpg"?.75:undefined);return{c:k=="jpg"?await createImageBitmap(bl):r.c,bl}};
  let cur=null;
  const draw=async()=>{const my=++busy.n,info=T.find(x=>x[0]==t);$(".fnm",el).value=name+info[2];$(".tn",el).textContent=info[3];$(".sz",el).textContent="…";
    const w=$(".warn",el);w.hidden=!["mono","c16","c256","gif"].includes(t);w.innerHTML="Paint ще предупреди, че <b>цветовете ще се променят</b> (качеството ще намалее) – файлът пази по-малко цветове.";
    const r=await make(t);if(my!=busy.n)return;cur=r;$(".k6out",el).getContext("2d").drawImage(r.c,0,0);
    const dx=$(".det",el).getContext("2d");dx.imageSmoothingEnabled=false;dx.drawImage(r.c,300,20,40,20,0,0,160,80);$(".sz",el).textContent=kb(r.bl.size)};
  const table=()=>{const rows=T.filter(x=>saved[x[0]]),mx=Math.max(...rows.map(x=>saved[x[0]])),mn=Math.min(...rows.map(x=>saved[x[0]]));
    $(".k6fe tbody",el).innerHTML=rows.map(([k,n,e])=>`<tr class="${rows.length>1&&saved[k]==mx?"mx":rows.length>1&&saved[k]==mn?"mn":""}"><td>${name}${e}</td><td>${n.replace(/ \(.*/,"")}</td><td>${kb(saved[k])}</td></tr>`).join("")+(rows.length>1?`<tr class="lg"><td colspan="3"><span class="mx">най-голям</span> <span class="mn">най-малък</span></td></tr>`:"")};
  tabs(el,"[data-t]",b=>{t=b.dataset.t;draw()});
  $(".sv",el).onclick=()=>{if(!cur)return;saved[t]=cur.bl.size;table()};
  $(".dw",el).onclick=()=>{if(cur)dl(cur.bl,name+T.find(x=>x[0]==t)[2])};
  draw()}

return{scene,logo,pixels,zoom,formats,scan,editor,cmp,G6,stats,pixart,depth,rgbcmyk,vec,transp,saveas,reduce,bmpEnc,gifEnc,tifEnc};
})();
