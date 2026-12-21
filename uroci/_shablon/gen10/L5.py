META = dict(file="urok-05-spodelyane-v-oblaka.html", cur=5, cls="s1",
 ttl="Урок 5: Споделяне на дигитално съдържание чрез облачни технологии (упражнение)",
 tag="Урок 5 · Упражнение · Обработка на информацията и комуникация · 10 клас",
 title="Споделяне на дигитално съдържание чрез облачни технологии",
 desc="Упражнение: организираме файлове в облачно пространство, създаваме и редактираме онлайн документ, споделяме го с подходящи права и проверяваме синхронизирането.",
 big="📁", words=["Учебен проект","Папки","Споделяне","Права","Синхронизиране"],
 nav=[("pripomnim","Да си припомним"),("kazus","Практически казус"),("oblak","Мини облак"),("kak","Как се прави"),("analiz","Анализ на ситуация"),("obobshtenie","Обобщение на темата"),("zapomnete","Запомнете")],
 prev=("urok-04-oblachni-tehnologii.html","← Урок 4","Облачни технологии – съхраняване, споделяне и синхронизиране"),
 next=("test-1-informaciya.html","Тест →","Тест: Обработка на информацията и комуникация"))
MAIN = r'''
<section class="band" id="pripomnim">
  <div class="wrap">
    <div class="grid2">
      <div class="learn" style="grid-template-columns:1fr;margin:0"><h3>Да си припомним</h3><ul><li>организиране на файлове в облачно пространство;</li><li>създаване и редактиране на онлайн документи;</li><li>споделяне на файлове с други потребители;</li><li>задаване на подходящи права за достъп;</li><li>прилагане на правила за безопасно използване на облачни услуги;</li><li>обобщаване на знанията си за надеждната информация и облачните технологии.</li></ul></div>
      <div class="note-box" style="margin:0;background:#fdecea;border-color:#f5c2bd;align-items:flex-start"><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="#b91c1c" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3 2 21h20z"/><path d="M12 10v5M12 18h.01"/></svg><span><b>Важно!</b> Работете само с учебни файлове. Не въвеждайте истински пароли, лични данни, телефонни номера, адреси или друга чувствителна информация. Използвайте профили и облачна платформа, одобрени от училището.</span></div>
    </div>
  </div>
</section>

<section class="band alt" id="kazus">
  <div class="wrap">
    <h2>Практически задачи</h2>
    <div class="grid2" style="margin-top:12px">
      <div><h3>Практически казус</h3><p>Трима съученици правят обща презентация. Искат материалите да са на едно място, да пишат по едно и също време и никой извън групата да не вижда работата им.</p><p>Решават да ползват облак – там файловете се пазят, споделят и се редактират от няколко души наведнъж.</p><p>Използвайте облачната платформа, с която разполагате в училище, и изпълнете следните задачи.</p></div>
      <div class="card"><h3>Структура на папките</h3><pre style="margin:0;font:15px/1.6 'JetBrains Mono',monospace;white-space:pre">Учебен проект
├── Текстове
├── Изображения
└── Презентация</pre></div>
    </div>
    <h3 style="margin-top:20px">Задачи – отбелязвай изпълнените</h3>
    <ol class="qs" id="steps" style="margin-top:10px">
      <li>Създайте папка с име „Учебен проект“ в облачното пространство.</li>
      <li>Създайте в нея следната структура от папки: Текстове, Изображения, Презентация.</li>
      <li>Качете поне по един подходящ файл в две от създадените папки.</li>
      <li>Създайте онлайн документ с име „План на проекта“ или редактирайте вече съществуващ документ.</li>
      <li>Добавете кратка информация за: темата на проекта; участниците; задачите, които трябва да бъдат изпълнени.</li>
      <li>Споделете документа с двама участници в проекта. Задайте различно право на всеки участник и сравнете възможните действия.</li>
      <li>Задайте право <b>Преглед</b> и проверете какви действия може да извършва потребителят: може ли да отвори документа; може ли да добавя коментари; може ли да променя или изтрива съдържание; може ли да споделя документа с други хора.</li>
      <li>Променете правото на <b>Редактиране</b> и проверете какви допълнителни действия стават възможни.</li>
      <li>Какво може да се случи, ако интернет връзката бъде прекъсната, преди промените да са запазени?</li>
      <li>Ако условията позволяват, отворете документа от друго устройство или чрез друг потребителски профил. Проверете дали промените се синхронизират.</li>
      <li>Прекратете споделянето на документа.</li>
    </ol>
    <p class="note" id="stepsN"></p>
  </div>
</section>

<section class="band" id="oblak">
  <div class="wrap">
    <h2>Мини облак: упражнение в браузъра</h2>
    <p class="muted">Ако нямате облачна платформа под ръка или искате първо да се упражните – изпълнете задачите в този опростен облак. Отдясно се отбелязва кои задачи вече са изпълнени.</p>
    <div class="grid2" style="margin-top:12px;grid-template-columns:minmax(0,1.5fr) minmax(0,1fr)">
      <div class="drive" id="drive"></div>
      <div class="card"><h3>Изпълнени задачи</h3><ul class="goals" id="goals"></ul><button type="button" class="btn ghost" id="dRst" style="margin-top:10px">↺ Отначало</button></div>
    </div>
  </div>
</section>

<section class="band alt" id="kak">
  <div class="wrap">
    <h2>Как се прави: споделяне, коментари и версии</h2>
    <p class="muted">Стъпките са показани в Google Документи. В OneDrive и Word за уеб бутоните са подобни: <b>Споделяне</b> (Share), <b>Може да преглежда</b> (Can view), <b>Може да редактира</b> (Can edit).</p>
    <div class="walk" data-walk="docs" data-title="Общ документ „План на проекта“"></div>
    <h3 style="margin-top:22px">Какво може всяко право?</h3>
    <div class="scroll"><table class="defs"><tr><th>Действие</th><th>Преглед</th><th>Коментиране</th><th>Редактиране</th></tr>
      <tr><td>Отваря документа</td><td>да</td><td>да</td><td>да</td></tr>
      <tr><td>Добавя коментари</td><td>не</td><td>да</td><td>да</td></tr>
      <tr><td>Променя и изтрива съдържание</td><td>не</td><td>не (само предлага промени)</td><td>да</td></tr>
      <tr><td>Споделя с други хора</td><td>не</td><td>не</td><td>да, ако собственикът го позволи</td></tr>
    </table></div>
  </div>
</section>

<section class="band" id="analiz">
  <div class="wrap">
    <h2>Анализ на ситуация</h2>
    <ol class="qs" style="margin-top:12px">
      <li>В какви ситуации е подходящо да предоставите право <b>Преглед</b>?<details><summary>Покажи отговора</summary><p>Когато човекът трябва само да види готовия материал – родители, публика, съученици от друг клас; при споделяне чрез публична връзка.</p></details></li>
      <li>Кога е необходимо да предоставите право <b>Редактиране</b>?<details><summary>Покажи отговора</summary><p>Само на участниците в проекта, които трябва да пишат и променят съдържанието.</p></details></li>
      <li>Каква е разликата между потребител, който може само да преглежда файл, и потребител, който може да го променя?<details><summary>Покажи отговора</summary><p>Който преглежда, може само да отвори и прочете файла. Който редактира, може да добавя, променя и изтрива съдържание (и понякога да споделя файла).</p></details></li>
      <li>Какви рискове създава споделянето на файл чрез публична връзка?<details><summary>Покажи отговора</summary><p>Всеки, който получи връзката, може да отвори файла – тя може да бъде препратена на непознати. Ако правото е „Редактиране“, всеки може да промени или изтрие съдържанието.</p></details></li>
      <li>Какви действия могат да намалят риска от нежелан достъп до информация?<details><summary>Покажи отговора</summary><p>Споделяне само с конкретни хора, най-малкото нужно право, без чувствителни данни, двуфакторно удостоверяване, прекратяване на споделянето след края на работата.</p></details></li>
    </ol>
  </div>
</section>

<section class="band alt" id="obobshtenie">
  <div class="wrap">
    <h2>Обобщение на темата</h2>
    <p>В тази тема се научихме да преценяваме на какво в интернет може да се вярва и как да работим в облака, без да излагаме файловете си.</p>
    <div class="grid2" style="margin-top:12px">
      <div class="summary"><h3>При работа с информация в интернет е важно да:</h3><ul><li>проверявате автора, датата на публикуване и първоизточника;</li><li>сравнявате информацията от няколко независими източника;</li><li>разграничавате фактите от мненията;</li><li>разпознавате признаци на погрешна информация, дезинформация и кликбейт;</li><li>отчитате, че изображения, звук и видео могат да бъдат създадени или променени чрез изкуствен интелект.</li></ul></div>
      <div class="summary"><h3>При използване на облачни технологии е важно да:</h3><ul><li>организирате файловете в ясна структура от папки;</li><li>използвате подходящи права за достъп;</li><li>споделяте информация само с необходимите потребители;</li><li>проверявате настройките за споделяне на достъп;</li><li>използвате публични връзки само когато това е необходимо;</li><li>съхранявате важните файлове по сигурен начин.</li></ul></div>
    </div>
  </div>
</section>

<section class="band" id="zapomnete">
  <div class="wrap">
    <div class="remember"><h3>Накратко</h3><ol>
      <li>Преди да повярвате, потърсете същото в други сериозни източници.</li>
      <li>Много харесвания и споделяния не правят една публикация вярна.</li>
      <li>Давайте достъп само на хората, на които файлът наистина им трябва.</li>
      <li>Давайте най-малкото право, с което човекът може да свърши работата си.</li>
      <li>Поглеждайте кой има достъп – и преди, и след като споделите.</li>
      <li>Личните данни не стоят в облака без парола и защита.</li>
      <li>Когато проектът свърши, махнете достъпа, който вече не е нужен.</li>
    </ol></div>
  </div>
</section>
'''
JS = r'''
/* отметки на задачите */
(()=>{const K='it10-u5-steps',st=JSON.parse(localStorage.getItem(K)||'[]'),lis=[...document.querySelectorAll('#steps>li')];
 lis.forEach((li,i)=>{const c=document.createElement('label');c.className='sw';c.style.marginTop='6px';c.innerHTML=`<input type="checkbox"${st[i]?' checked':''}> изпълнено`;li.append(c);c.querySelector('input').onchange=e=>{st[i]=e.target.checked;localStorage.setItem(K,JSON.stringify(st));upd()}});
 const upd=()=>{const n=st.filter(Boolean).length;document.getElementById('stepsN').textContent=`Изпълнени: ${n} от ${lis.length}`+(n==lis.length?' – браво!':'')};upd()})();
/* ---- мини облак ---- */
(()=>{const el=document.getElementById('drive'),G=document.getElementById('goals');
 const FILES=[["есе_гората.docx","d"],["снимка_гора.jpg","i"],["карта_парк.png","i"],["слайдове_гора.pptx","p"],["бележки.txt","d"]];
 const PEOPLE=["ivan.p@school.bg","maria.k@school.bg"],RN={v:"Преглед",c:"Коментиране",e:"Редактиране"};
 let root,path,sel,asView,flags;
 const reset=()=>{root={t:'f',name:'Моят диск',kids:[]};path=[root];sel=null;asView=null;flags={view:0,edit:0,unshare:0};draw()};
 const cur=()=>path[path.length-1];
 const norm=s=>s.trim().toLowerCase().replace(/[„“"]/g,'');
 const find=(f,n)=>f.kids.find(k=>k.t=='f'&&norm(k.name)==norm(n));
 const allDocs=f=>f.kids.flatMap(k=>k.t=='f'?allDocs(k):k.t=='o'?[k]:[]);
 const ic=t=>({f:'<svg width="20" height="20" viewBox="0 0 24 24" fill="#f6c343" stroke="#b7860b" stroke-width="1.2"><path d="M3 6h7l2 2h9v11H3z"/></svg>',o:'<svg width="20" height="20" viewBox="0 0 24 24" fill="#e8f0fe" stroke="#1a73e8" stroke-width="1.5"><path d="M6 3h9l4 4v14H6z"/><path d="M9 11h7M9 14h7M9 17h5"/></svg>',d:'<svg width="20" height="20" viewBox="0 0 24 24" fill="#fff" stroke="#2b579a" stroke-width="1.5"><path d="M6 3h9l4 4v14H6z"/></svg>',i:'<svg width="20" height="20" viewBox="0 0 24 24" fill="#fff" stroke="#0f9d58" stroke-width="1.5"><rect x="4" y="5" width="16" height="14" rx="2"/><path d="m4 16 5-5 4 4 3-3 4 4"/></svg>',p:'<svg width="20" height="20" viewBox="0 0 24 24" fill="#fff" stroke="#d24726" stroke-width="1.5"><rect x="4" y="5" width="16" height="12" rx="1"/><path d="M12 17v3"/></svg>'}[t]);
 function goals(){const up=find(root,'Учебен проект');const sub=up?['Текстове','Изображения','Презентация'].map(n=>find(up,n)):[];
  const fit={Текстове:'d',Изображения:'i',Презентация:'p'};
  const filled=up?['Текстове','Изображения','Презентация'].filter((n,i)=>sub[i]&&sub[i].kids.some(k=>k.t==fit[n])).length:0;
  const docs=up?allDocs(up):[],plan=docs.find(d=>norm(d.name)=='план на проекта');
  const sh=plan?Object.values(plan.share):[];
  const g=[[!!up,'Папка „Учебен проект“'],[sub.length&&sub.every(Boolean),'Подпапки Текстове, Изображения, Презентация'],[filled>=2,'Подходящ файл в две от папките (документ в Текстове, снимка в Изображения, слайдове в Презентация)'],[!!plan,'Онлайн документ „План на проекта“ в папката на проекта'],[plan&&plan.topic&&plan.who&&plan.tasks,'Тема, участници и задачи в документа'],[sh.length>=2&&new Set(sh).size>=2,'Споделен с двама участници с различни права'],[flags.view,'Проверено какво може потребител с право Преглед'],[flags.edit,'Проверено какво може потребител с право Редактиране'],[flags.unshare,'Прекратено споделяне']];
  G.innerHTML=g.map(x=>`<li class="${x[0]?'ok':''}">${x[1]}</li>`).join('')}
 function draw(){const f=cur();
  if(asView){const d=asView.doc,r=asView.r;el.innerHTML=`<div class="dbar"><b>Виждаш документа като ${asView.who}</b> · право: <b>${RN[r]}</b><span style="margin-left:auto"><button type="button" class="btn ghost" id="dBack">Назад</button></span></div><div class="dbody"><h3 style="margin-top:0">${d.name}</h3><p><b>Тема:</b> ${d.topic||'—'}<br><b>Участници:</b> ${d.who||'—'}<br><b>Задачи:</b> ${d.tasks||'—'}</p><table class="defs"><tr><th>Опит</th><th>Резултат</th></tr><tr><td>Отваряне</td><td>да</td></tr><tr><td>Коментар</td><td>${r=='v'?'не – бутонът е сив':'да'}</td></tr><tr><td>Промяна / изтриване</td><td>${r=='e'?'да':r=='c'?'не – само предложения':'не – документът е само за четене'}</td></tr><tr><td>Споделяне с други</td><td>${r=='e'?'да (ако собственикът позволява)':'не'}</td></tr></table></div>`;
   document.getElementById('dBack').onclick=()=>{asView=null;draw()};return}
  if(sel){const d=sel;el.innerHTML=`<div class="dbar"><b>${d.name}</b><span style="margin-left:auto"><button type="button" class="btn ghost" id="dClose">Затвори</button></span></div><div class="dbody"><div class="lab"><label>Тема на проекта<input type="text" id="eT" value="${d.topic||''}" style="max-width:none"></label><label>Участници<input type="text" id="eW" value="${d.who||''}" style="max-width:none"></label><label>Задачи<input type="text" id="eK" value="${d.tasks||''}" style="max-width:none"></label></div>
   <h4 style="margin:14px 0 6px">Споделяне</h4><div class="row"><select id="sP">${PEOPLE.map(p=>`<option>${p}</option>`).join('')}</select><select id="sR"><option value="v">Преглед</option><option value="c">Коментиране</option><option value="e">Редактиране</option></select><button type="button" class="btn" id="sAdd">Сподели</button></div>
   <div style="margin-top:8px">${Object.entries(d.share).map(([p,r])=>`<div class="it"><span class="nm">${p}</span><span class="who">${RN[r]}</span><button type="button" class="x" data-as="${p}">Виж като ${p.split('.')[0]}</button><button type="button" class="x" data-un="${p}">Спри споделянето</button></div>`).join('')||'<p class="note">Още не е споделен.</p>'}</div></div>`;
   ['eT','eW','eK'].forEach((id,i)=>document.getElementById(id).oninput=e=>{d[['topic','who','tasks'][i]]=e.target.value.trim();goals()});
   document.getElementById('dClose').onclick=()=>{sel=null;draw()};
   document.getElementById('sAdd').onclick=()=>{d.share[document.getElementById('sP').value]=document.getElementById('sR').value;draw()};
   el.querySelectorAll('[data-as]').forEach(b=>b.onclick=()=>{const r=d.share[b.dataset.as];if(r=='v')flags.view=1;if(r=='e')flags.edit=1;asView={doc:d,who:b.dataset.as,r};draw()});
   el.querySelectorAll('[data-un]').forEach(b=>b.onclick=()=>{delete d.share[b.dataset.un];flags.unshare=1;draw()});goals();return}
  el.innerHTML=`<div class="dbar"><span class="crumbs">${path.map((p,i)=>`<button type="button" data-p="${i}">${p.name}</button>`).join(' › ')}</span></div>
  <div class="dbar"><input type="text" id="dName" placeholder="Име на нова папка или документ"><button type="button" class="btn" id="dNf">Нова папка</button><button type="button" class="btn" id="dNd">Нов онлайн документ</button><select id="dFile"><option value="">Качи файл…</option>${FILES.map((x,i)=>`<option value="${i}">${x[0]}</option>`).join('')}</select></div>
  <div class="dbody">${f.kids.length?f.kids.map((k,i)=>`<div class="it">${ic(k.t)}<span class="nm" data-o="${i}">${k.name}</span>${k.t=='o'&&Object.keys(k.share).length?`<span class="who">споделен с ${Object.keys(k.share).length}</span>`:''}<button type="button" class="x" data-del="${i}" aria-label="Изтрий ${k.name}">Изтрий</button></div>`).join(''):'<p class="note">Папката е празна.</p>'}</div><div class="fbk" id="dF"></div>`;
  const msg=t=>{const m=document.getElementById('dF');m.className='fbk bad';m.textContent=t};
  el.querySelectorAll('[data-p]').forEach(b=>b.onclick=()=>{path=path.slice(0,+b.dataset.p+1);draw()});
  el.querySelectorAll('[data-o]').forEach(b=>b.onclick=()=>{const k=f.kids[+b.dataset.o];if(k.t=='f'){path.push(k);draw()}else if(k.t=='o'){sel=k;draw()}});
  el.querySelectorAll('[data-del]').forEach(b=>b.onclick=()=>{f.kids.splice(+b.dataset.del,1);draw()});
  const nm=()=>document.getElementById('dName').value.trim();
  document.getElementById('dNf').onclick=()=>{const n=nm();if(!n)return msg('Напиши име на папката.');if(find(f,n))return msg('Вече има папка с това име.');f.kids.push({t:'f',name:n,kids:[]});draw()};
  document.getElementById('dNd').onclick=()=>{const n=nm();if(!n)return msg('Напиши име на документа.');f.kids.push({t:'o',name:n,share:{}});draw()};
  document.getElementById('dFile').onchange=e=>{const x=FILES[+e.target.value];if(!x)return;f.kids.push({t:x[1],name:x[0]});draw()};
  goals()}
 document.getElementById('dRst').onclick=reset;reset()})();
/* стъпките за споделяне */
const doc=(o={})=>`<div class="app"><div class="bar"><i></i><i></i><i></i><span class="url">docs.google.com/document/d/…</span></div>
 <div class="tb2"><b style="font-size:15px">План на проекта</b><span class="muted">Файл · Редактиране · Преглед · Вмъкване · Формат</span><span style="margin-left:auto;display:flex;gap:8px;align-items:center"><span class="av" style="background:#e37400">М</span><span class="av" style="background:#1a73e8">И</span>${o.mode?`<span class="pill2 ${o.hm||''}">${o.mode} ▾</span>`:''}<span class="pri ${o.hs||''}">Споделяне</span></span></div>
 <div style="position:relative;background:#f8f9fa;min-height:330px;padding:1px">${`<div class="doc"><h3 style="margin-top:0">Тема: Горите в България</h3><p>${o.sel?'<span class="mark '+(o.selhot||'')+'">Участници: Мария, Иван, Петя</span>':'Участници: Мария, Иван, Петя'}.${o.sug?' <span class="sug">Отговорник: Петя.</span>':''}</p><p>Задачи: текст, снимки, слайдове.</p></div>`}${o.cm||''}${o.side||''}</div>${o.ov?`<div class="ov">${o.ov}</div>`:''}</div>`;
const share=(o={})=>`<div class="card2"><h4>Споделяне на „План на проекта“</h4><div class="inp ${o.hi||''}">${o.mail||'<span class="muted">Добавяне на хора и групи</span>'}</div>${o.mail?`<div class="row" style="justify-content:space-between;margin:6px 0"><span>${o.mail}</span><span class="pill2 ${o.hr||''}">${o.role||'Редактор'} ▾</span></div>`:''}<p style="margin:12px 0 4px"><b>Общ достъп</b></p><div class="row"><span class="pill2 ${o.hg||''}">${o.gen||'Ограничен'} ▾</span><span class="muted">${o.gen?'Всеки с връзката':'Само добавените хора могат да отварят'}</span></div><div class="row" style="justify-content:space-between;margin-top:14px"><span class="pill2">Копиране на връзката</span><span class="pri ${o.hd||''}">${o.mail?'Изпращане':'Готово'}</span></div></div>`;
MK.walk("docs",[
 {t:"„Споделяне“",m:doc({hs:'hot'}),c:"Отвори документа и натисни синия бутон <b>Споделяне</b> (Share) горе вдясно."},
 {t:"Участник – редактор",m:doc({ov:share({hi:'hot',mail:'ivan.p@school.bg'})}),c:"Напиши имейла на съотборника. Отдясно избери правото <b>Редактор</b> (Editor)."},
 {t:"Участник – зрител",m:doc({ov:share({mail:'maria.k@school.bg',role:'Зрител',hr:'hot'})}),c:"Добави втория участник и избери <b>Зрител</b> (Viewer) – това е правото „Преглед“. Има и <b>Коментиращ</b> (Commenter)."},
 {t:"Изпрати",m:doc({ov:share({mail:'maria.k@school.bg',role:'Зрител',hd:'hot'})}),c:"Натисни <b>Изпращане</b> (Send). Участниците получават имейл с връзка."},
 {t:"Коментар",m:doc({sel:1,selhot:'hot',cm:'<div class="cm" style="top:40px"><b>Мария К.</b><br>Да добавим ли и Петя?<div class="row" style="margin-top:6px"><span class="pri" style="padding:3px 10px">Коментар</span></div></div>'}),c:"Маркирай текст → <b>Вмъкване → Коментар</b> (Insert → Comment) или <kbd>Ctrl</kbd>+<kbd>Alt</kbd>+<kbd>M</kbd>."},
 {t:"Режим „Предлагане“",m:doc({mode:'Предлагане',hm:'hot',sug:1}),c:"Горе вдясно смени <b>Редактиране</b> на <b>Предлагане</b> (Suggesting). Новият текст е зелен – авторът го приема или отхвърля."},
 {t:"История на версиите",m:doc({side:'<div class="side2"><b>История на версиите</b><div class="src hot nohand" style="margin:10px 0;padding:8px">Днес, 10:42<br>Иван П.</div><div class="src" style="padding:8px;margin-bottom:8px">Днес, 10:15<br>Мария К.</div><div class="src" style="padding:8px">Вчера, 18:03<br>Ти</div></div>'}),c:"<b>Файл → История на версиите</b> (File → Version history). Виждаш кой кога какво е писал и можеш да възстановиш стара версия."},
 {t:"Прекратяване на споделянето",m:doc({ov:share({mail:'ivan.p@school.bg',role:'Премахване на достъпа',hr:'hot'})}),c:"След края на работата отвори <b>Споделяне</b>, до името избери <b>Премахване на достъпа</b> (Remove access) и натисни <b>Запазване</b>."}]);
'''
QUIZ = [
 ["Кое право даваш на човек, който само трябва да види готовия проект?",["Редактиране","Преглед","Коментиране","Собственик"],1,""],
 ["Какво НЕ може потребител с право „Преглед“?",["Да отвори документа","Да прочете текста","Да промени съдържанието","Да види заглавието"],2,""],
 ["Какъв е рискът от публична връзка с право „Редактиране“?",["Няма риск","Всеки с връзката може да промени или изтрие съдържанието","Файлът става по-малък","Документът не се отваря"],1,""],
 ["Какво правиш, след като съвместната работа приключи?",["Нищо","Прекратявам ненужния достъп","Давам на всички право редактиране","Изтривам профила си"],1,""],
 ["Кое е подходящо име на папка?",["Нова папка (3)","Учебен проект","ааа","123"],1,""],
 ["Интернетът прекъсва, преди промените да се запазят. Какво може да стане?",["Нищо","Промените може да не стигнат до облака или да се загубят","Файлът се изтрива","Документът се споделя с всички"],1,"Запази и изчакай синхронизирането."],
 ["Кое НЕ трябва да въвеждаш в учебния документ?",["Темата на проекта","Истински пароли и лични данни","Задачите","Имената на папките"],1,""],
 ["Популярността на една публикация доказва ли нейната достоверност?",["Да","Не","Само ако има снимка","Само ако е от днес"],1,""]]
