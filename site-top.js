/* Горната лента на сайта „IT Зона“ – същата като на началната страница (itzona.github.io), на всички страници.
   Зарежда се с <script src="…/site-top.js?v=…"></script> веднага след <body> (в уроците от модулите – и от lesson-bg.js,
   ако го няма в страницата). „Курсове“ е падащо меню с всички класове и модули (списъкът е в L).
   Видът ѝ е тук (CSS по-долу), за да е еднаква и на страници без общите стилове (игрите). */
(function(){
  const CSS=".itz-top{position:relative;z-index:50;background:rgba(250,249,246,.92);-webkit-backdrop-filter:saturate(1.4) blur(10px);backdrop-filter:saturate(1.4) blur(10px);border-bottom:1px solid #E5E7EB;font-family:Inter,system-ui,-apple-system,'Segoe UI',sans-serif}"+
    ".itz-top-in{box-sizing:border-box;width:min(1180px,100% - 48px);margin:0 auto;height:64px;display:flex;align-items:center;justify-content:space-between;gap:16px}"+
    ".itz-top a{text-decoration:none!important}"+
    ".itz-logo{display:inline-flex;align-items:center;gap:10px;color:#1A1A1A!important;font:700 17px/1 Inter,system-ui,sans-serif;letter-spacing:-.01em}"+
    ".itz-mark{display:inline-grid;place-items:center;width:34px;height:34px;border-radius:10px;background:var(--ua,#EA580C);color:#fff;box-shadow:0 4px 12px -4px color-mix(in srgb,var(--ua,#EA580C) 60%,transparent)}"+
    ".itz-mark svg{width:20px;height:20px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}"+
    ".itz-top-nav{display:flex;gap:4px}"+
    ".itz-top-nav a{color:#5F6368!important;font:500 15px/1 Inter,system-ui,sans-serif;padding:8px 12px;border-radius:8px;background:none;border:0}"+
    ".itz-top-nav a:hover{color:#1A1A1A!important;background:rgba(0,0,0,.05)}"+
    ".itz-top-in{position:relative}"+
    ".itz-dd-btn{display:inline-flex;align-items:center;gap:4px;cursor:pointer}"+
    ".itz-dd-btn svg{width:16px;height:16px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round;transition:transform .2s}"+
    ".itz-top-nav a.itz-dd-btn[aria-expanded=true]{color:#1A1A1A!important;background:rgba(0,0,0,.05)}"+
    ".itz-dd-btn[aria-expanded=true] svg{transform:rotate(180deg)}"+
    ".itz-dd{position:absolute;right:0;top:calc(100% + 6px);z-index:1000;box-sizing:border-box;width:min(360px,100%);max-height:calc(100vh - 90px);overflow:auto;background:#fff;border:1px solid #E5E7EB;border-radius:14px;box-shadow:0 2px 4px rgba(26,26,26,.05),0 18px 40px -14px rgba(26,26,26,.22);padding:8px;text-align:left}"+
    ".itz-dd[hidden]{display:none}"+
    ".itz-dd a.itz-di{display:flex;align-items:center;gap:12px;padding:9px 10px;border-radius:10px;color:#1A1A1A!important;font:500 15px/1.3 Inter,system-ui,sans-serif;background:none;border:0;margin:0}"+
    ".itz-dd a.itz-di:hover,.itz-dd a.itz-di:focus-visible{background:var(--cs);outline:none}"+
    ".itz-dd a.itz-di[aria-current]{background:var(--cs)}"+
    ".itz-dn{flex:none;display:inline-flex;flex-direction:column;align-items:center;justify-content:center;width:44px;height:40px;border-radius:10px;background:var(--cs);color:var(--c);font:700 15px/1 Inter,system-ui,sans-serif}"+
    ".itz-dn i{font-style:normal;font-size:10px;font-weight:600;margin-top:2px}"+
    ".itz-dd small{display:block;color:#5F6368;font-size:12.5px;font-weight:400}"+
    ".itz-dd a.itz-all{display:block;margin-top:4px;padding:10px;border-top:1px solid #E5E7EB;text-align:center;color:#C2410C!important;font:600 14px/1.3 Inter,system-ui,sans-serif;background:none}"+
    "@media(max-width:640px){.itz-dd{width:100%}}"+
    "body.theme-9klas .itz-top{zoom:.8}"+
    "@media(max-width:640px){.itz-top-in{width:calc(100% - 32px);height:56px}.itz-top-nav a{padding:8px;font-size:14px}}"+
    "@media print{.itz-top{display:none}}";
  // падащото меню „Курсове“ – всички класове и модули (същото като на itzona.github.io, там е в home.js)
  const U="https://itzona.github.io/uroci/";
  const L=[
    ["6","КМИТ","Работа с графични изображения","6-klas/","#C026D3","#FAE8FF"],
    ["7","КМИТ","Таблици и Python","7-klas/","#4F46E5","#E0E7FF"],
    ["9","Информационни технологии","Мрежи, Python, проект в екип","9-klas/","#2563EB","#DBEAFE"],
    ["10","Информационни технологии","Информация, програмиране и ИИ","10-klas/","#16A34A","#DCFCE7"],
    ["11","Обработка и анализ на данни","Модул 1","11-klas/danni/","#0D9488","#CCFBF1"],
    ["11","Мултимедия","Модул 2","11-klas/multimedia/","#EA580C","#FFEDD5"],
    ["11","Интерактивни презентации","ИУЧ","interaktivni/11-klas.html","#0284C7","#E0F2FE"],
    ["12","Уеб дизайн","Модул 3","12-klas/web/","#7C3AED","#EDE9FE"],
    ["12","Решаване на проблеми с ИКТ","Модул 4","12-klas/ikt/","#E11D48","#FFE4E6"],
    ["12","Интерактивни презентации","ИУЧ","interaktivni/","#4F46E5","#E0E7FF"]];
  // кой курс е отворен (по адреса): ip11-* са 11. клас, останалите в interaktivni/ – 12. клас
  function cur(){const p=location.pathname.replace(/^.*?\/uroci\//,"");
    if(/^interaktivni\//.test(p))return /11-klas\.html|ip11-/.test(p)?6:9;
    let b=-1,n=0;L.forEach((r,i)=>{if(p.indexOf(r[3])===0&&r[3].length>n){b=i;n=r[3].length}});return b}
  function dd(h){
    const btn=h.querySelector(".itz-dd-btn"),c=cur();
    const p=document.createElement("div");p.className="itz-dd";p.id="itz-dd";p.hidden=true;
    p.innerHTML=L.map((r,i)=>'<a class="itz-di" style="--c:'+r[4]+';--cs:'+r[5]+'" href="'+U+r[3]+'"'+(i===c?' aria-current="page"':'')+'><span class="itz-dn">'+r[0]+'<i>клас</i></span><span>'+r[1]+'<small>'+r[2]+'</small></span></a>').join("")+
      '<a class="itz-all" href="https://itzona.github.io/#uroci">Всички курсове</a>';
    h.querySelector(".itz-top-in").appendChild(p);
    const set=o=>{p.hidden=!o;btn.setAttribute("aria-expanded",o?"true":"false")};
    btn.addEventListener("click",e=>{e.preventDefault();set(p.hidden)});
    document.addEventListener("click",e=>{if(!p.hidden&&!p.contains(e.target)&&!btn.contains(e.target))set(false)});
    document.addEventListener("keydown",e=>{if(e.key==="Escape"&&!p.hidden){set(false);btn.focus()}});
  }
  function put(){
    if(!document.getElementById("itz-top-css")){const st=document.createElement("style");st.id="itz-top-css";st.textContent=CSS;document.head.appendChild(st)}
    if(document.querySelector(".itz-top"))return;
    const h=document.createElement("div");
    h.className="itz-top";h.setAttribute("role","banner");
    h.innerHTML='<div class="itz-top-in">'+
      '<a class="itz-logo" href="https://itzona.github.io/" aria-label="IT Зона – начало">'+
        '<span class="itz-mark" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="m8 7-5 5 5 5M16 7l5 5-5 5M13.5 4l-3 16"/></svg></span>'+
        '<span class="itz-name">IT Зона</span></a>'+
      '<div class="itz-top-nav" role="navigation" aria-label="Основна навигация">'+
        '<a class="itz-dd-btn" href="https://itzona.github.io/#uroci" aria-haspopup="true" aria-expanded="false" aria-controls="itz-dd">Курсове<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg></a><a href="https://itzona.github.io/#za-portala">За портала</a></div>'+
      '</div>';
    document.body.insertBefore(h,document.body.firstChild);
    dd(h);
    // страници, в които body е flex/grid (някои игри) – лентата е отгоре, без да размества съдържанието
    const bd=getComputedStyle(document.body).display;
    if(/flex|grid/.test(bd)){h.style.cssText="position:absolute;top:0;left:0;right:0;width:100%";document.body.style.position=document.body.style.position||"relative"}
    // заглавието на урока (lesson-hdr.js) и други скриптове се добавят по-късно в началото на страницата –
    // лентата на сайта остава винаги най-горе
    const keep=()=>{if(document.body.firstElementChild!==h)document.body.insertBefore(h,document.body.firstChild)};
    const mo=new MutationObserver(keep);mo.observe(document.body,{childList:true});
    setTimeout(()=>mo.disconnect(),8000);addEventListener("load",keep);
  }
  // менюто на 9. клас на телефон е един ред, който се плъзга – текущата страница да се вижда
  function showOn(){const a=document.querySelector("nav.top .nav-in a.on, nav.top .nav-in a[aria-current]");if(!a)return;const r=a.parentElement;if(r.scrollWidth>r.clientWidth)r.scrollLeft=a.offsetLeft-(r.clientWidth-a.offsetWidth)/2}
  if(document.readyState==="complete")showOn();else addEventListener("load",showOn);
  if(document.body)put();else document.addEventListener("DOMContentLoaded",put);
})();
