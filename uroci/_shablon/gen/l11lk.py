# Интерактивните елементи на урок 11 (анализ „Какво ще стане, ако…“): модел, сценарии, Goal Seek, Data Table.
# Стиловете са общи с уроци 6, 10 и 13 (l10lk.CSS) + CSS4 по-долу. Всеки елемент е <div class="lk" id="…"></div>,
# настройките са в LKW (id → настройки), рисува ги JS.
# Моделът е data – редове от клетки (колона A – надписи, колона B – числа и формули „=…“); формулите се смятат в браузъра
# (+ − * / скоби, SUM, AVERAGE, PMT). Щракване върху клетка показва формулата ѝ и от кои клетки зависи.
# k: model – промяна на входните клетки (edit) и преизчисляване; sc – сценарии (sc = [[име, {клетка: стойност}]], ch, rc);
#    gs – Goal Seek (a = set, to, by; models – няколко модела за избор); dt – Data Table (a = res, cv, rv, ci, ri);
#    pick – „Кой инструмент?“ (qs = [[въпрос, верен индекс, обяснение]]).
# Упражнение: ex=True и q; при gs/dt ученикът попълва полетата на прозореца, при sc – пише резултата (blank="=").
import json
from l10lk import CSS as CSS10

LKW = {}
def W(id, **cfg):
    LKW[id] = cfg
    return f'<div class="lk" id="{id}"></div>'

CSS4 = r"""
.lk-fb{display:flex;align-items:stretch;border:1px solid #e5e7eb;border-radius:10px 10px 0 0;border-bottom:0;background:#fff;font:600 14px "JetBrains Mono",Consolas,monospace;min-height:38px}
.lk-fb .nb{padding:8px 10px;border-right:1px solid #e5e7eb;min-width:52px;color:#374151}
.lk-fb .fs{padding:8px 8px;color:#9ca3af;font-style:italic;border-right:1px solid #e5e7eb}
.lk-fb .fv{padding:8px 10px;overflow-wrap:anywhere;flex:1}
.lk-fb .fv span{border-radius:4px;padding:0 3px;cursor:pointer}
.lk-fb+.lk-tw{border-radius:0 0 10px 10px}
.lk-t td[data-a]{cursor:pointer}
.lk-t td.f{color:#065f46}
.lk-t td.sel{box-shadow:inset 0 0 0 2px #15803d}
.lk-t td.chg{animation:lkchg 1.2s ease-out}
@keyframes lkchg{0%{background:#fde047}100%{background:inherit}}
.lk-t td.tmp{background:#fcd34d;font-weight:800;color:#7c2d12;box-shadow:inset 0 0 0 2px #ea580c}
.lk-t td.cor{background:#ecfdf5;color:#065f46;font-weight:700}
.lk-t td.dv{background:#fef3c7;font-weight:700}
.lk-scl{display:grid;gap:8px;margin:0 0 12px}
.lk-scl button{display:flex;justify-content:space-between;gap:10px;align-items:center;text-align:left;font:inherit;font-size:15px;border:1px solid #d1d5db;border-radius:10px;background:#fff;padding:9px 12px;cursor:pointer}
.lk-scl button small{color:#6b7280;font-size:13px}
.lk-scl button.on{border-color:var(--acc,#1d6f42);box-shadow:0 0 0 2px var(--acc,#1d6f42) inset;background:#f0fdf4}
.lk-row{display:flex;flex-wrap:wrap;gap:8px}.lk-row .lk-go{width:auto;flex:1}
.lk-go.gh{background:#fff;color:#374151;border:1px solid #d1d5db}
.lk-add{border:1px dashed #d1d5db;border-radius:12px;padding:10px 12px;margin:12px 0 0}
.lk-add summary{cursor:pointer;font-weight:700;color:#374151}
.lk-add .lk-grid3{display:grid;grid-template-columns:repeat(auto-fit,minmax(110px,1fr));gap:8px;margin-top:10px}
.lk-dlgt{background:#f3f4f6;border:1px solid #e5e7eb;border-radius:10px 10px 0 0;padding:6px 12px;font-weight:700;font-size:14px;color:#374151;margin:0}
.lk-dlgb{border:1px solid #e5e7eb;border-top:0;border-radius:0 0 10px 10px;padding:12px 12px 2px;margin:0 0 12px;background:#fff}
.lk-stat{border:1px solid #e5e7eb;border-radius:10px;background:#fff;padding:10px 12px;margin:0 0 10px;font-size:14.5px}
.lk-stat b{display:block;margin:0 0 4px}
.lk-sum td,.lk-sum th{text-align:right}.lk-sum td:first-child,.lk-sum th:first-child{text-align:left}
.lk-sum tr.g td{background:#f3f4f6;font-weight:700;color:#6b7280;font-size:13px}
.lk-pk{display:grid;gap:14px}
.lk-pk>div{background:#fff;border:1px solid #e5e7eb;border-radius:12px;padding:12px 14px}
.lk-pk p{margin:0 0 8px;font-weight:600;color:#1f2937}
.lk-pk .lk-row button{font:inherit;font-size:15px;border:1px solid #d1d5db;border-radius:9px;background:#f9fafb;padding:7px 12px;cursor:pointer}
.lk-pk .lk-row button.ok{background:#34d399;border-color:#059669;color:#064e3b;font-weight:700}
.lk-pk .lk-row button.no{background:#fee2e2;border-color:#fca5a5;color:#991b1b;text-decoration:line-through}
.lk-pk .lk-msg{margin:8px 0 0;font-weight:500}
.lk-box.one{grid-template-columns:1fr}
.lk-lg i.rg{background:#93c5fd}
"""
CSS = CSS10 + CSS4

JS = r"""
/* Урок 11: модел, сценарии, Goal Seek, Data Table */
(function(){
const NUM=/^-?\d+([.,]\d+)?$/,E=s=>String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/"/g,"&quot;");
const COL=c=>String.fromCharCode(65+c),RC=a=>{const m=String(a).match(/^([A-Z])(\d+)$/);return m?[+m[2]-1,m[1].charCodeAt(0)-65]:null};
const fmt=x=>typeof x!=="number"?String(x):!isFinite(x)?"#NUM!":String(+x.toFixed(2)),fmt3=x=>typeof x==="number"?String(+x.toFixed(3)):String(x);
const raw=(W,a)=>{const p=RC(a);if(!p)return"";const v=W.data[p[0]]&&W.data[p[0]][p[1]];return v==null?"":String(v)};
const isF=(W,a)=>raw(W,a).startsWith("=");
const lab=(W,a)=>{const p=RC(a);const t=p&&W.data[p[0]]&&W.data[p[0]][0];return t?String(t):""};
const L=(W,a)=>`${a}${lab(W,a)?" – "+lab(W,a):""}`;
/* ---------- изчисляване на модела ---------- */
function calc(W,over){over=over||{};const memo={},busy={};
  const val=a=>{if(a in over)return over[a];if(a in memo)return memo[a];const s=raw(W,a);let v;
    if(s.startsWith("=")){if(busy[a])return NaN;busy[a]=1;v=ev(s.slice(1));busy[a]=0}else v=NUM.test(s)?+s.replace(",","."):s===""?0:s;return memo[a]=v};
  const rng=(x,y)=>{const p=RC(x),q=RC(y),out=[];for(let r=p[0];r<=q[0];r++)for(let c=p[1];c<=q[1];c++){const k=COL(c)+(r+1);if(!(k in over)&&raw(W,k)==="")continue;const v=val(k);if(typeof v==="number")out.push(v)}return out};
  const F={SUM:(...a)=>a.flat().reduce((p,q)=>p+q,0),AVERAGE:(...a)=>{const l=a.flat();return l.length?l.reduce((p,q)=>p+q,0)/l.length:NaN},
    PMT:(r,n,pv)=>r?-pv*r/(1-Math.pow(1+r,-n)):-pv/n};
  function ev(s){const js=s.replace(/\$/g,"").replace(/([A-Z])(\d+):([A-Z])(\d+)/g,'R("$1$2","$3$4")').replace(/(?<![A-Z"])([A-Z])(\d+)(?![\d"])/g,'V("$1$2")')
      .replace(/;/g,",").replace(/\b(SUM|AVERAGE|PMT)\(/g,"F.$1(");
    if(!/^[\d\s.+\-*/(),]*$/.test(js.replace(/F\.(SUM|AVERAGE|PMT)|[RV]\("[A-Z]\d+"(,"[A-Z]\d+")?\)/g,"")))return NaN;
    try{const v=new Function("V","R","F","return ("+js+")")(val,rng,F);return typeof v==="number"?v:NaN}catch(e){return NaN}}
  return val}
const refs=s=>{const o=[];String(s).replace(/\$/g,"").replace(/([A-Z])(\d+)(?::([A-Z])(\d+))?/g,(m,a,b,c,d)=>{if(!c){o.push(a+b);return m}
  for(let r=+b;r<=+d;r++)for(let k=a.charCodeAt(0);k<=c.charCodeAt(0);k++)o.push(String.fromCharCode(k)+r);return m});return o};
function dep(W,a,b,seen){seen=seen||{};if(seen[a])return false;seen[a]=1;if(!isF(W,a))return false;return refs(raw(W,a)).some(x=>x===b||dep(W,x,b,seen))}
const cellsB=W=>{const o=[];W.data.forEach((r,i)=>{if(i>0&&r[1]!=null&&String(r[1])!=="")o.push("B"+(i+1))});return o};

/* ---------- рисуване ---------- */
function fbar(W,a){if(!a)return '<div class="lk-fb"><span class="nb"></span><span class="fs">fx</span><span class="fv"></span></div>';
  const s=raw(W,a),f=s.startsWith("=")?E(s).replace(/([A-Z])(\d+)/g,'<span class="lk-r" data-ref="$1$2">$1$2</span>'):E(s);
  return `<div class="lk-fb"><span class="nb">${a}</span><span class="fs">fx</span><span class="fv">${f}</span></div>`}
function tbl(W,st){const v=calc(W,st.over),n=Math.max(...W.data.map(r=>r.length));let h='<div class="lk-tw"><table class="lk-t"><tr><th></th>';
  for(let c=0;c<n;c++)h+=`<th>${COL(c)}</th>`;h+="</tr>";
  W.data.forEach((row,r)=>{h+=`<tr><th>${r+1}</th>`;for(let c=0;c<n;c++){const a=COL(c)+(r+1),s=row[c]==null?"":String(row[c]),f=s.startsWith("="),x=(a in (st.over||{}))||f?v(a):s;
      const cl=[r===0?"h":"",f?"f":"",typeof x==="number"||NUM.test(x)?"n":""].concat((st.cls&&st.cls[a])||[]);if(st.sel===a)cl.push("sel");
      const ed=W.edit&&W.edit.includes(a)&&!(a in (st.over||{}));
      h+=`<td data-a="${a}" class="${cl.join(" ")}"${ed?' contenteditable="true" spellcheck="false" inputmode="decimal"':""}>${E(typeof x==="number"?fmt(x):x)}</td>`}h+="</tr>"});
  return h+"</table></div>"}
const LEGM='<div class="lk-lg"><span><i class="key"></i>входна клетка, която се сменя</span><span><i class="res"></i>резултатна клетка (формула)</span><span><i class="rg"></i>от тези клетки зависи</span></div>';
function bindCells(el,W,st,redraw){el.querySelectorAll(".lk-t td[data-a]").forEach(td=>td.addEventListener("click",()=>{if(td.isContentEditable&&st.sel===td.dataset.a)return;st.sel=td.dataset.a;st.cls={};
    const a=st.sel;if(isF(W,a)){refs(raw(W,a)).forEach(x=>(st.cls[x]=st.cls[x]||[]).push("rg"));(st.cls[a]=st.cls[a]||[]).push("res")}
    redraw();const ed=el.querySelector(`td[data-a="${a}"][contenteditable]`);if(ed){ed.focus();const r=document.createRange();r.selectNodeContents(ed);const s=getSelection();s.removeAllRanges();s.addRange(r)}}));
  el.querySelectorAll(".lk-fb [data-ref]").forEach(sp=>sp.addEventListener("click",()=>{const td=el.querySelector(`td[data-a="${sp.dataset.ref}"]`);if(td){td.classList.remove("chg");void td.offsetWidth;td.classList.add("chg")}}))}
const steps=(L)=>`<ol class="lk-st">${L.map(s=>`<li>${s}</li>`).join("")}</ol>`;
const sel=(id,k,label,opts,v,cls)=>`<div class="lk-f ${cls||""}"><label for="${id}-${k}">${label}</label><select id="${id}-${k}" data-a="${k}">${opts.map(([a,t])=>`<option value="${E(a)}"${String(a)===String(v)?" selected":""}>${E(t)}</option>`).join("")}</select></div>`;
const inp=(id,k,label,v,cls)=>`<div class="lk-f ${cls||""}"><label for="${id}-${k}">${label}</label><input id="${id}-${k}" data-a="${k}" value="${E(v==null?"":v)}" autocomplete="off" spellcheck="false" inputmode="decimal"></div>`;
const shell=(el,W,h,right)=>{el.innerHTML=`<div class="lk-box${W.ex?" ex":""}"><div><div class="lk-hd">${E(W.title||"")}<small${W.ex?' class="e"':""}>${W.ex?"Упражнение":"Опитай"}</small></div><div class="lk-l"></div></div><div class="lk-p">${W.q?`<p class="q">${W.q}</p>`:""}${h?`<h4>${E(h)}</h4>`:""}${right}<div class="lk-out" aria-live="polite"></div></div></div>`;
  return{lf:el.querySelector(".lk-l"),out:el.querySelector(".lk-out")}};
const wait=ms=>new Promise(r=>setTimeout(r,ms));

/* ---------- 1. модел ---------- */
function model(el,W){const st={over:{},cls:{},sel:null},{lf,out}=shell(el,W,W.h||"Моделът",`<p>${W.intro||""}</p>`);
  const draw=keep=>{lf.innerHTML=fbar(W,st.sel)+tbl(W,st)+LEGM+'<p class="lk-note">Щракнете върху клетка – горе се вижда какво има в нея. Жълтите числа може да се променят.</p>';bindCells(el,W,st,draw);
    lf.querySelectorAll("td[contenteditable]").forEach(td=>{td.addEventListener("blur",()=>commit(td));td.addEventListener("keydown",e=>{if(e.key==="Enter"){e.preventDefault();td.blur()}})});
    if(!keep)explain()};
  const explain=()=>{const a=st.sel;if(!a){out.innerHTML="";return}const v=calc(W,st.over);
    if(isF(W,a)){const s=raw(W,a),sub=s.replace(/\$/g,"").replace(/([A-Z])(\d+)/g,(m,c,r)=>fmt(v(c+r)));
      out.innerHTML=steps([`<b>${L(W,a)}</b> е формула: <code>${E(s)}</code>`,`Синьо – клетките, от които зависи: ${refs(s).map(x=>`<b class="lk-r">${x}</b>`).join(", ")}.`,`Сметката: ${E(sub.slice(1))} = <b class="lk-res">${fmt(v(a))}</b>`])}
    else{const d=cellsB(W).filter(x=>dep(W,x,a));out.innerHTML=steps([`<b>${L(W,a)}</b> е входна клетка (число): ${E(raw(W,a))}.`,d.length?`От нея зависят: ${d.map(x=>`<b class="lk-i">${L(W,x)}</b>`).join(", ")}. Сменете числото и вижте как се променят.`:"От нея не зависи нито една формула."])}};
  const commit=td=>{const a=td.dataset.a,t=td.textContent.trim().replace(",",".");if(!NUM.test(t)||t===raw(W,a)){draw(true);return}
    const snap=()=>{const v=calc(W,{}),o={};cellsB(W).forEach(x=>o[x]=v(x));return o},b0=snap(),p=RC(a);W.data[p[0]][p[1]]=t;const b1=snap(),before=x=>b0[x],after=x=>b1[x],ch=cellsB(W).filter(x=>isF(W,x)&&before(x)!==after(x));
    st.sel=a;st.cls={[a]:["key"]};ch.forEach(x=>st.cls[x]=["res"]);draw(true);ch.forEach(x=>{const c=el.querySelector(`td[data-a="${x}"]`);c&&c.classList.add("chg")});
    out.innerHTML=steps([`Сменихте <b class="lk-v">${L(W,a)}</b> на ${t}.`,ch.length?`Excel преизчисли веднага: `+ch.map(x=>`${L(W,x)}: ${fmt(before(x))} → <b class="lk-res">${fmt(after(x))}</b>`).join("; ")+".":"Нито една формула не зависи от тази клетка."])};
  draw()}

/* ---------- 2. сценарии ---------- */
function scen(el,W){const st={over:{},cls:{},sel:null,on:-1},id=el.id;
  const right=`<div class="lk-dlgt">Scenario Manager (Диспечер на сценарии)</div><div class="lk-dlgb"><div class="lk-scl"></div>
    <div class="lk-row"><button class="lk-go" type="button" data-b="show">Show (Покажи)</button><button class="lk-go gh" type="button" data-b="sum">Summary (Обобщение)</button></div>
    <details class="lk-add"><summary>Add (Добави) – свой сценарий</summary><div class="lk-grid3">${inp(id,"nm","Име","Мой")}${W.ch.map(a=>inp(id,a,L(W,a),raw(W,a))).join("")}</div><button class="lk-go gh" type="button" data-b="add" style="margin:4px 0 10px">Добави сценария</button></details></div>`;
  const {lf,out}=shell(el,W,W.h||"Симулатор: сценарии",right),list=el.querySelector(".lk-scl");
  const draw=()=>{lf.innerHTML=fbar(W,st.sel)+tbl(W,st)+LEGM;bindCells(el,W,st,draw)};
  const drawList=()=>{list.innerHTML=W.sc.map(([n,o],i)=>`<button type="button" data-i="${i}" class="${i===st.on?"on":""}"><span><b>${E(n)}</b></span><small>${W.ch.map(a=>`${a} = ${o[a]}`).join(", ")}</small></button>`).join("");
    list.querySelectorAll("button").forEach(b=>b.addEventListener("click",()=>{st.on=+b.dataset.i;drawList()}))};
  const show=()=>{if(st.on<0){out.innerHTML='<div class="lk-msg er">Изберете сценарий от списъка.</div>';return}const [n,o]=W.sc[st.on],v0=calc(W,st.over);
    st.over=Object.assign({},o);const v=calc(W,st.over);st.cls={};W.ch.forEach(a=>st.cls[a]=["key"]);W.rc.forEach(a=>st.cls[a]=["res"]);st.sel=W.rc[0];draw();
    out.innerHTML=steps([`Show слага стойностите на сценария „${E(n)}“ във входните клетки: `+W.ch.map(a=>`<b class="lk-v">${a} = ${o[a]}</b>`).join(", ")+".",
      "Формулите се преизчисляват: "+W.rc.map(a=>`${L(W,a)}: ${fmt(v0(a))} → <b class="lk-res">${fmt(v(a))}</b>`).join("; ")+"."])};
  const sum=()=>{const cur=calc(W,st.over),vs=W.sc.map(([,o])=>calc(W,o));
    let h='<div class="lk-sub">Нов лист „Scenario Summary“</div><div class="lk-tw"><table class="lk-t lk-sum"><tr><th></th><th>Текущи</th>'+W.sc.map(([n])=>`<th>${E(n)}</th>`).join("")+"</tr>";
    h+=`<tr class="g"><td colspan="${W.sc.length+2}">Changing Cells (променящи се клетки)</td></tr>`+W.ch.map(a=>`<tr><td>${E(lab(W,a)||a)}</td><td>${fmt(cur(a))}</td>`+W.sc.map(([,o])=>`<td class="sc">${o[a]}</td>`).join("")+"</tr>").join("");
    h+=`<tr class="g"><td colspan="${W.sc.length+2}">Result Cells (резултатни клетки)</td></tr>`+W.rc.map(a=>{const xs=vs.map(v=>v(a)),mn=Math.min(...xs),mx=Math.max(...xs);
      return `<tr><td><b>${E(lab(W,a)||a)}</b></td><td>${fmt(cur(a))}</td>`+xs.map(x=>`<td class="${x===mn?"res":x===mx?"bad":"pt"}">${fmt(x)}</td>`).join("")+"</tr>"}).join("");
    out.innerHTML=h+'</table></div><p class="lk-note">Зелено – най-малката, червено – най-голямата стойност на резултата. Summary не променя листа – прави нов лист с таблица за сравнение.</p>'};
  el.querySelector('[data-b="show"]').addEventListener("click",show);el.querySelector('[data-b="sum"]').addEventListener("click",sum);
  el.querySelector('[data-b="add"]').addEventListener("click",()=>{const g=k=>el.querySelector(`[data-a="${k}"]`).value.trim().replace(",","."),o={},nm=g("nm")||"Мой";
    for(const a of W.ch){if(!NUM.test(g(a))){out.innerHTML=`<div class="lk-msg er">Стойността за ${a} трябва да е число.</div>`;return}o[a]=+g(a)}
    W.sc.push([nm,o]);st.on=W.sc.length-1;drawList();out.innerHTML=`<div class="lk-msg ok">Сценарият „${E(nm)}“ е добавен – натиснете Show или Summary.</div>`});
  drawList();draw()}

/* ---------- 3. Goal Seek ---------- */
function seek(W,base,set,by,t){const f=x=>calc(W,Object.assign({},base,{[by]:x}))(set)-t,tries=[];let x0=+calc(W,base)(by),y0=f(x0);tries.push([x0,y0+t]);
  if(Math.abs(y0)<1e-9)return{ok:true,x:x0,tries};let x1=x0?x0*1.1:1,y1=f(x1);tries.push([x1,y1+t]);
  for(let i=0;i<60&&Math.abs(y1)>1e-9;i++){if(y1===y0||!isFinite(y1))break;const x2=x1-y1*(x1-x0)/(y1-y0);x0=x1;y0=y1;x1=x2;y1=f(x1);tries.push([x1,y1+t])}
  return{ok:isFinite(y1)&&Math.abs(y1)<1e-6,x:x1,tries}}
function gs(el,W){const id=el.id,M=W.models||[{name:"",data:W.data}],st={over:{},cls:{},sel:null,m:0};let run=0;
  const opts=(pre)=>(pre?[["","?"]]:[]).concat(cellsB(W).map(a=>[a,L(W,a)]));const a=W.ex?{set:"",to:"",by:""}:Object.assign({},W.a||M[0].a);
  const right=(M.length>1?sel(id,"m","Модел",M.map((m,i)=>[i,m.name]),0):"")+`<div class="lk-dlgt">Goal Seek (Търсене на цел)</div><div class="lk-dlgb"><div class="lk-fs"></div></div>
    <button class="lk-go" type="button">${W.ex?"Провери отговора":"OK – търси"}</button>`;
  const {lf,out}=shell(el,W,W.h||"Симулатор: Goal Seek",right),fs=el.querySelector(".lk-fs");
  const fields=()=>{fs.innerHTML=sel(id,"set","Set cell (клетката с резултата – формула)",opts(W.ex),a.set,"i")+inp(id,"to","To value (желаният резултат)",a.to,"v")+sel(id,"by","By changing cell (коя входна клетка да се смени)",opts(W.ex),a.by,"r");
    fs.querySelectorAll("[data-a]").forEach(x=>x.addEventListener(x.tagName==="SELECT"?"change":"input",()=>{a[x.dataset.a]=x.value;run++;st.over={};st.cls={};draw();out.innerHTML=""}))};
  const draw=()=>{lf.innerHTML=fbar(W,st.sel)+tbl(W,st)+'<div class="lk-lg"><span><i class="key"></i>By changing cell – сменя се</span><span><i class="res"></i>Set cell – резултатът</span><span><i class="rg"></i>от тези клетки зависи</span></div>';bindCells(el,W,st,draw)};
  if(M.length>1)el.querySelector(`[data-a="m"]`).addEventListener("change",e=>{W.data=M[+e.target.value].data;st.m=+e.target.value;W.a=M[st.m].a||{};Object.assign(a,W.ex?{}:W.a);run++;st.over={};st.cls={};st.sel=null;fields();draw();out.innerHTML=""});
  if(M.length>1){W.data=M[0].data}
  const go=async()=>{const my=++run,to=String(a.to).trim().replace(",","."),bad=m=>{out.innerHTML=`<div class="lk-msg no">${m}</div>`};
    if(!a.set||!a.by||to===""){bad("Попълнете трите полета.");return}
    if(!isF(W,a.set)){bad(`Excel: „Cell must contain a formula.“ (Клетката трябва да съдържа формула.) – ${a.set} е число, а в Set cell се посочва клетката с <b>резултата</b>.`);st.cls={[a.set]:["bad"]};draw();return}
    if(isF(W,a.by)){bad(`Excel: „Cell must contain a value.“ (Клетката трябва да съдържа стойност.) – ${a.by} е формула, а By changing cell трябва да е <b>входна</b> клетка с число.`);st.cls={[a.by]:["bad"]};draw();return}
    if(!NUM.test(to)){bad("Excel: „Invalid value.“ – в To value се пише число.");return}
    const T=+to,r=seek(W,{},a.set,a.by,T),orig=raw(W,a.by),L0=[`Set cell <b class="lk-i">${L(W,a.set)}</b> трябва да стане <b class="lk-v">${fmt(T)}</b>, като се сменя само <b class="lk-r">${L(W,a.by)}</b>.`];
    if(!dep(W,a.set,a.by))L0.push(`Формулата в ${a.set} не зависи от ${a.by} – каквото и да се сложи там, резултатът не се променя.`);
    out.innerHTML=steps(L0.concat(["Excel пробва стойности една след друга:"]));const ol=out.querySelector("ol");
    for(let i=0;i<r.tries.length&&i<8;i++){if(run!==my)return;const [x,y]=r.tries[i];st.over={[a.by]:x};st.cls={[a.by]:["tmp"],[a.set]:[Math.abs(y-T)<1e-6?"res":"dv"]};st.sel=a.set;draw();
      ol.insertAdjacentHTML("beforeend",`<li>Опит ${i+1}: ${a.by} = <b>${fmt3(x)}</b> → ${a.set} = <b>${fmt(y)}</b> ${Math.abs(y-T)<1e-6?"✔":y>T?"(повече от "+fmt(T)+")":"(по-малко от "+fmt(T)+")"}</li>`);await wait(450)}
    if(run!==my)return;
    const v=calc(W,{[a.by]:r.x});const stat=r.ok?`<div class="lk-stat"><b>Goal Seek Status</b>Goal Seeking with Cell ${a.set} found a solution. (Намерено е решение.)<br>Target value: ${fmt(T)} · Current value: ${fmt(v(a.set))}</div>`
      :`<div class="lk-stat"><b>Goal Seek Status</b>Goal Seeking with Cell ${a.set} may not have found a solution. (Може да не е намерено решение.)</div>`;
    st.over=r.ok?{[a.by]:r.x}:{};st.cls=r.ok?{[a.by]:["key"],[a.set]:["res"]}:{};draw();
    let msg="";if(W.ex){const ok=a.set===W.a.set&&a.by===W.a.by&&Math.abs(T-+W.a.to)<1e-9;
      msg=ok?`<div class="lk-msg ok">✔ Вярно! ${W.okmsg||""}</div>`:`<div class="lk-msg no">✘ Не е вярно. `+(a.set!==W.a.set?"Set cell трябва да е клетката с резултата, за който е въпросът. ":"")+(Math.abs(T-+W.a.to)>1e-9?"To value е числото, което искаме да получим. ":"")+(a.by!==W.a.by?"By changing cell трябва да е входната клетка, която търсим. ":"")+"</div>"}
    out.insertAdjacentHTML("afterbegin",msg);out.insertAdjacentHTML("beforeend",stat+(r.ok?`<p>Excel записва в <b class="lk-r">${a.by}</b> стойността <b class="lk-res">${fmt3(r.x)}</b>`+".</p>":"")+(!W.ex&&r.ok?'<div class="lk-row"><button class="lk-go" type="button" data-b="ok">OK – запази</button><button class="lk-go gh" type="button" data-b="cn">Cancel – върни '+E(orig)+"</button></div>":""));
    const bo=out.querySelector('[data-b="ok"]'),bc=out.querySelector('[data-b="cn"]');
    if(bo)bo.addEventListener("click",()=>{const p=RC(a.by);W.data[p[0]][p[1]]=String(+r.x.toFixed(6));st.over={};draw();bo.parentNode.outerHTML=`<p class="lk-note">Стойността е записана в ${a.by}.</p>`});
    if(bc)bc.addEventListener("click",()=>{st.over={};st.cls={};draw();bc.parentNode.outerHTML=`<p class="lk-note">Нищо не е променено – в ${a.by} остава ${E(orig)}.</p>`})};
  el.querySelector(".lk-p>.lk-go").addEventListener("click",go);fields();draw()}

/* ---------- 4. Data Table ---------- */
const list=s=>String(s).split(/[;\s]+/).map(x=>x.replace(",",".")).filter(x=>NUM.test(x)).map(Number);
function dt(el,W){const id=el.id,a=Object.assign({},W.a);if(W.ex){if(W.blank.includes("ci"))a.ci="";if(W.blank.includes("ri"))a.ri=""}
  const inps=[["","(празно)"]].concat(cellsB(W).filter(x=>!isF(W,x)).map(x=>[x,L(W,x)]));let run=0;
  const right=(W.ex?"":sel(id,"two","Вид",[["0","с една променлива (стойности в колона)"],["1","с две променливи (колона и ред)"]],a.two||"0")+inp(id,"cv","Стойности в колона D (през ;)",a.cv,"v")+`<div data-w="two">${inp(id,"rv","Стойности в ред 2 (през ;)",a.rv,"v")}</div>`+sel(id,"res","В ъгъла D2 – връзка към резултата",cellsB(W).filter(x=>isF(W,x)).map(x=>["="+x,"="+x+" ("+lab(W,x)+")"]),a.res,"i"))+
    `<div class="lk-dlgt">Data Table (Таблица с данни)</div><div class="lk-dlgb">${sel(id,"ri","Row input cell (стойностите от реда отиват в…)",inps,a.ri,"m")}${sel(id,"ci","Column input cell (стойностите от колоната отиват в…)",inps,a.ci,"r")}</div>
    <button class="lk-go" type="button">${W.ex?"Провери отговора":"OK – попълни таблицата"}</button>`;
  const {lf,out}=shell(el,W,W.h||"Симулатор: Data Table",right),st={over:{},cls:{},sel:null};let D=null;
  const vis=()=>{const w=el.querySelector('[data-w="two"]');if(w)w.hidden=String(a.two)!=="1"};
  const dtab=()=>{const cv=list(a.cv),rv=String(a.two)==="1"?list(a.rv):[],nc=Math.max(1,rv.length),Lr=COL(3);let h=`<div class="lk-sub">Таблицата с данни (D2:${COL(3+nc)}${cv.length+2})</div><div class="lk-tw"><table class="lk-t"><tr><th></th>`;
    for(let c=0;c<=nc;c++)h+=`<th>${COL(3+c)}</th>`;h+="</tr>";const v=calc(W,{}),res=String(a.res).slice(1);
    h+=`<tr><th>2</th><td class="cor" title="${E(a.res)}">${E(a.res)} → ${fmt(v(res))}</td>`+(rv.length?rv.map((x,j)=>`<td class="n sc" data-d="h,${j}">${fmt(x)}</td>`).join(""):`<td class="h">${E(lab(W,res))}</td>`)+"</tr>";
    cv.forEach((x,i)=>{h+=`<tr><th>${i+3}</th><td class="n sc">${fmt(x)}</td>`;for(let j=0;j<nc;j++){const k=D&&D[i]&&D[i][j];h+=`<td class="n ${k?k[1]:""}" data-d="${i},${j}">${k?E(k[0]):""}</td>`}h+="</tr>"});
    return h+"</table></div>"};
  const draw=()=>{lf.innerHTML=fbar(W,st.sel)+tbl(W,st)+dtab()+'<div class="lk-lg"><span><i class="sc"></i>стойностите, които се пробват</span><span><i class="key"></i>input cell – там се слагат временно</span><span><i class="res"></i>резултатът</span></div>';bindCells(el,W,st,draw)};
  el.querySelectorAll(".lk-p [data-a]").forEach(x=>x.addEventListener(x.tagName==="SELECT"?"change":"input",()=>{a[x.dataset.a]=x.value;run++;D=null;st.over={};st.cls={};vis();draw();out.innerHTML=""}));
  el.querySelector(".lk-p>.lk-go").addEventListener("click",async()=>{const my=++run,two=String(a.two)==="1",cv=list(a.cv),rv=two?list(a.rv):[],res=String(a.res).slice(1),no=m=>{out.innerHTML=`<div class="lk-msg no">${m}</div>`};
    if(!cv.length||(two&&!rv.length)){no("Напишете стойностите, разделени с ;.");return}
    if(!two&&!a.ci){no(a.ri?"✘ Стойностите са в <b>колона</b> D – попълва се <b>Column input cell</b>. Row input cell е за стойности, подредени в ред.":"Попълнете Column input cell – клетката, в която Excel да слага стойностите от колоната.");return}
    if(!two&&a.ri){no("✘ За таблица с една променлива се попълва само едното поле – Column input cell. Row input cell остава празно.");return}
    if(two&&(!a.ri||!a.ci)){no("За таблица с две променливи се попълват и двете полета: Row input cell – за стойностите в ред 2, Column input cell – за стойностите в колона D.");return}
    const want=W.ex?(two?(a.ri===W.a.ri&&a.ci===W.a.ci):(a.ci===W.a.ci)):true;
    D=cv.map(()=>[]);const L0=[`Excel взима всяка стойност от колона D и я слага <b>временно</b> в Column input cell <b class="lk-r">${L(W,a.ci)}</b>`+(two?`, а стойността от ред 2 – в Row input cell <b class="lk-m">${L(W,a.ri)}</b>`:"")+`. После записва какво става в <b class="lk-i">${L(W,res)}</b>.`];
    out.innerHTML=steps(L0);const ol=out.querySelector("ol");let n=0;
    for(let i=0;i<cv.length;i++)for(let j=0;j<(two?rv.length:1);j++){if(run!==my)return;const o={[a.ci]:cv[i]};if(two)o[a.ri]=rv[j];const y=calc(W,o)(res);
      st.over=o;st.cls={[a.ci]:["tmp"],[res]:["res"]};if(two)st.cls[a.ri]=["tmp"];st.sel=res;D[i][j]=[fmt(y),"res"];if(i||j)D.forEach(r=>r.forEach(c=>{if(c&&c!==D[i][j])c[1]="pt"}));draw();
      if(n<2)ol.insertAdjacentHTML("beforeend",`<li>${a.ci} = <b>${fmt(cv[i])}</b>${two?`, ${a.ri} = <b>${fmt(rv[j])}</b>`:""} → ${res} = <b>${fmt(y)}</b> – записва се в ${COL(4+j)}${i+3}.</li>`);
      else if(n===2)ol.insertAdjacentHTML("beforeend","<li>…и така за всяка стойност.</li>");n++;await wait(two?260:380)}
    if(run!==my)return;st.over={};st.cls={};D.forEach(r=>r.forEach(c=>c&&(c[1]=want?"pt":"bad")));draw();
    ol.insertAdjacentHTML("beforeend",`<li>Накрая входните клетки са <b>както преди</b> – Excel не ги променя. В таблицата е формулата <code>{=TABLE(${two?a.ri:""};${a.ci})}</code>.</li>`);
    if(W.ex)out.insertAdjacentHTML("afterbegin",want?`<div class="lk-msg ok">✔ Вярно! ${W.okmsg||""}</div>`:`<div class="lk-msg no">✘ Не е вярно. Стойностите от ${two?"реда и колоната":"колоната"} се слагат в грешна клетка – затова числата в таблицата (червено) не отговарят на въпроса.</div>`)});
  vis();draw()}

/* ---------- 5. упражнение: какво ще покаже сценарият ---------- */
function scx(el,W){const st={over:{},cls:{},sel:null},[n,o]=W.sc,want=calc(W,o)(W.rc);
  const {lf,out}=shell(el,W,"",`<p>Сценарий „${E(n)}“: ${Object.keys(o).map(a=>`<b class="lk-v">${a} = ${o[a]}</b>`).join(", ")}</p><div class="lk-f"><label for="${el.id}-r">Колко ще бъде ${E(L(W,W.rc))}?</label><input id="${el.id}-r" class="lk-in res" style="width:100%" autocomplete="off" inputmode="decimal"></div><button class="lk-go" type="button">Провери отговора</button>`);
  const draw=()=>{lf.innerHTML=fbar(W,st.sel)+tbl(W,st)+LEGM;bindCells(el,W,st,draw)};const i=el.querySelector("input");
  const go=()=>{const u=i.value.trim().replace(",",".");if(!NUM.test(u)){out.innerHTML='<div class="lk-msg er">Напишете число.</div>';return}
    const ok=Math.abs(+u-want)<0.01;st.over=o;st.cls={};Object.keys(o).forEach(a=>st.cls[a]=["key"]);st.cls[W.rc]=[ok?"res":"bad"];st.sel=W.rc;draw();const v=calc(W,o);
    out.innerHTML=(ok?`<div class="lk-msg ok">✔ Вярно!</div>`:`<div class="lk-msg no">✘ Не е вярно – вижте сметката.</div>`)+steps(cellsB(W).filter(a=>isF(W,a)).map(a=>`${L(W,a)}: <code>${E(raw(W,a))}</code> = ${E(raw(W,a).slice(1).replace(/\$/g,"").replace(/([A-Z])(\d+)/g,(m,c,r)=>fmt(v(c+r))))} = <b${a===W.rc?' class="lk-res"':""}>${fmt(v(a))}</b>`))};
  el.querySelector(".lk-go").addEventListener("click",go);i.addEventListener("keydown",e=>{if(e.key==="Enter")go()});draw()}

/* ---------- 6. Кой инструмент? ---------- */
function pick(el,W){const T=W.tools||["Scenario Manager","Goal Seek","Data Table"];
  el.innerHTML=`<div class="lk-box ex one"><div><div class="lk-hd">${E(W.title||"Кой инструмент?")}<small class="e">Упражнение</small></div><p class="q" style="font-weight:700;color:#1e3a8a">${W.q||""}</p><div class="lk-pk">`+
    W.qs.map(([q],i)=>`<div data-i="${i}"><p>${i+1}. ${q}</p><div class="lk-row">${T.map((t,j)=>`<button type="button" data-j="${j}">${E(t)}</button>`).join("")}</div><div class="o"></div></div>`).join("")+"</div></div></div>";
  el.querySelectorAll(".lk-pk>div").forEach(d=>{const [,k,why]=W.qs[+d.dataset.i];d.querySelectorAll("button").forEach(b=>b.addEventListener("click",()=>{const j=+b.dataset.j;
    d.querySelectorAll("button").forEach(x=>x.className="");b.className=j===k?"ok":"no";
    d.querySelector(".o").innerHTML=j===k?`<div class="lk-msg ok">✔ Вярно! ${why}</div>`:`<div class="lk-msg no">✘ Не е вярно. Опитайте пак.</div>`}))})}

const K={model,sc:scen,gs,dt,scx,pick},C=window.LKW||{};
for(const id in C){const el=document.getElementById(id);if(el&&K[C[id].k])K[C[id].k](el,C[id])}
})();
"""

def js():
    return "window.LKW=" + json.dumps(LKW, ensure_ascii=False) + ";\n" + JS
