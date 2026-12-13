# Интерактивните елементи на урок 7 (защита на данните): Data Validation, заключени клетки + Protect Sheet,
# нивата на защита и „Коя защита?“. Стиловете са общи с уроци 6, 10–13 (l12lk.CSS) + CSS7.
# Всеки елемент е <div class="lk" id="…"></div>, настройките са в LKW (id → настройки), рисува ги JS.
# k: val – col (заглавие), L (буквата на колоната), rows (въведените стойности), a = {allow, op, v1, v2, src, cf, inp, style, msg},
#        cfs = [[формула, вид]] за Custom (вид: dup, duprel, num, len10); ex + goal (верните настройки) + tests (стойности за проверка);
#    prot – data (редовете), f = {"r,c": формула}, yellow (клетките за попълване), goal = {unl, hid, prot};
#    lvl – a = {sheet, book, enc, fin}, goal; pick – qs, tools.
import json
from l12lk import CSS as CSS12

LKW = {}
def W(id, **cfg):
    LKW[id] = cfg
    return f'<div class="lk" id="{id}"></div>'

CSS7 = r"""
.lk-tabs{display:flex;gap:2px;margin:0;border-bottom:1px solid #e5e7eb;background:#f3f4f6;padding:4px 6px 0}
.lk-tabs button{font:inherit;font-size:13.5px;font-weight:700;border:1px solid transparent;border-bottom:0;border-radius:7px 7px 0 0;background:none;padding:5px 10px;cursor:pointer;color:#6b7280}
.lk-tabs button.on{background:#fff;border-color:#e5e7eb;color:#111827;margin-bottom:-1px}
.lk-dlgb .pn{display:none}.lk-dlgb .pn.on{display:block}
.lk-t td.circ{box-shadow:inset 0 0 0 2px #dc2626;border-radius:40%/60%;background:#fff1f2}
.lk-t td.new{background:#dcfce7;transition:background .6s}
.lk-t td.inv{color:#b91c1c;font-weight:700}
.lk-t td.unl{background:#fef9c3}
.lk-t td.sel{box-shadow:inset 0 0 0 2px #2563eb}
.lk-t td.pick{cursor:pointer}
.lk-t td .hb{font-size:10px;font-weight:800;color:#7c3aed;margin-left:4px;vertical-align:super}
.lk-fb{display:flex;align-items:center;gap:8px;font:600 14px "JetBrains Mono",Consolas,monospace;border:1px solid #d1d5db;border-radius:8px;background:#fff;padding:6px 10px;margin:0 0 8px;min-height:20px}
.lk-fb b{font-family:Inter,sans-serif;color:#6b7280;min-width:28px}.lk-fb i{font-style:italic;color:#9ca3af}
.lk-tip{position:relative;background:#fffbeb;border:1px solid #fcd34d;border-radius:8px;padding:7px 10px;font-size:13.5px;margin:6px 0 8px;color:#78350f}
.lk-tip b{display:block}
.lk-al{border:1px solid #d1d5db;border-radius:10px;background:#fff;box-shadow:0 6px 20px rgba(0,0,0,.12);padding:12px 14px;margin:10px 0;font-size:14.5px}
.lk-al .h{display:flex;gap:8px;align-items:center;font-weight:800;margin:0 0 6px}
.lk-al .ic{display:inline-grid;place-items:center;width:24px;height:24px;border-radius:50%;color:#fff;font-weight:900;font-size:14px}
.lk-al .ic.stop{background:#dc2626}.lk-al .ic.warning{background:#f59e0b}.lk-al .ic.information{background:#2563eb}
.lk-al .bt{display:flex;gap:6px;justify-content:flex-end;margin-top:10px}
.lk-al .bt button{font:inherit;font-size:14px;border:1px solid #d1d5db;border-radius:7px;background:#f9fafb;padding:5px 14px;cursor:pointer}
.lk-al .bt button:first-child{border-color:#2563eb;background:#eff6ff}
.lk-al small{display:block;color:#6b7280;margin-top:4px}
.lk-mx{width:100%;border-collapse:collapse;font-size:14.5px}
.lk-mx td{border-bottom:1px solid #e5e7eb;padding:7px 8px;vertical-align:top}
.lk-mx td:first-child{font-weight:700;width:40%}
.lk-mx .y{color:#065f46}.lk-mx .n{color:#991b1b}.lk-mx .w{color:#92400e}
.lk-mx .m{display:inline-block;min-width:22px;text-align:center;font-weight:900;border-radius:5px;margin-right:6px}
.lk-mx .y .m{background:#dcfce7}.lk-mx .n .m{background:#fee2e2}.lk-mx .w .m{background:#fef3c7}
.lk-ck2.col{flex-direction:column;gap:6px}
.lk-ck2 input[type=checkbox]{flex-shrink:0}
.lk-ck2 input[disabled]+span{color:#9ca3af}
.lk-ent{display:flex;flex-wrap:wrap;gap:6px;margin:0 0 8px}.lk-ent input{flex:1 1 170px;font:inherit;font-size:16px;padding:8px 10px;border:1px solid #d1d5db;border-radius:8px;min-width:0}
.lk-ent button{font:inherit;min-height:40px;font-weight:700;border:1px solid #d1d5db;border-radius:8px;background:#f9fafb;padding:0 12px;cursor:pointer}
.lk-tt{width:100%;border-collapse:collapse;font-size:14px;margin:8px 0}.lk-tt th,.lk-tt td{border:1px solid #e5e7eb;padding:5px 8px;text-align:center}
.lk-tt th{background:#f3f4f6}.lk-tt td.ok{background:#dcfce7}.lk-tt td.no{background:#fee2e2}
"""
CSS = CSS12 + CSS7

JS = r"""
/* Урок 7: проверка на данните и защита */
(function(){
const E=s=>String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/"/g,"&quot;"),COL=c=>String.fromCharCode(65+c),NUM=/^-?\d+([.,]\d+)?$/;
const steps=L=>`<ol class="lk-st">${L.map(s=>`<li>${s}</li>`).join("")}</ol>`;
const sel=(id,k,label,opts,v,cls)=>`<div class="lk-f ${cls||""}"><label for="${id}-${k}">${label}</label><select id="${id}-${k}" data-a="${k}">${opts.map(([a,t])=>`<option value="${E(a)}"${String(a)===String(v)?" selected":""}>${E(t)}</option>`).join("")}</select></div>`;
const inp=(id,k,label,v,cls)=>`<div class="lk-f ${cls||""}"><label for="${id}-${k}">${label}</label><input id="${id}-${k}" data-a="${k}" value="${E(v==null?"":v)}" autocomplete="off" spellcheck="false"></div>`;
const shell=(el,W,h,right)=>{el.innerHTML=`<div class="lk-box${W.ex?" ex":""}"><div><div class="lk-hd">${E(W.title||"")}<small${W.ex?' class="e"':""}>${W.ex?"Упражнение":"Опитай"}</small></div><div class="lk-l"></div></div><div class="lk-p">${W.q?`<p class="q">${W.q}</p>`:""}${h?`<h4>${E(h)}</h4>`:""}${right}<div class="lk-out" aria-live="polite"></div></div></div>`;
  return{lf:el.querySelector(".lk-l"),out:el.querySelector(".lk-out")}};
const num=v=>+String(v).replace(",",".");

/* ---------- Data Validation ---------- */
const ALLOW=[["any","Any value (всяка стойност)"],["whole","Whole number (цяло число)"],["dec","Decimal (десетично число)"],["list","List (списък)"],["len","Text length (дължина на текста)"],["custom","Custom (по формула)"]];
const OPS=[["between","between (между)"],["equal","equal to (равно на)"],["ge","greater than or equal to (≥)"],["le","less than or equal to (≤)"]];
const STY=[["stop","Stop (спри)"],["warning","Warning (предупреждение)"],["information","Information (информация)"]];
const opOk=(x,a)=>{const p=num(a.v1),q=num(a.v2);return a.op==="between"?x>=p&&x<=q:a.op==="equal"?x===p:a.op==="ge"?x>=p:x<=p};
const opTxt=a=>a.op==="between"?`между ${a.v1} и ${a.v2}`:a.op==="equal"?`равно на ${a.v1}`:a.op==="ge"?`≥ ${a.v1}`:`≤ ${a.v1}`;
/* valid: стойността v на ред i (0 = първият ред с данни) при всички стойности A */
function valid(W,a,v,i,A){v=String(v);if(v==="")return true;
  if(a.allow==="any")return true;
  if(a.allow==="whole")return NUM.test(v)&&Number.isInteger(num(v))&&opOk(num(v),a);
  if(a.allow==="dec")return NUM.test(v)&&opOk(num(v),a);
  if(a.allow==="list")return String(a.src||"").split(/[;,]/).map(x=>x.trim()).filter(Boolean).includes(v.trim());
  if(a.allow==="len")return opOk(v.length,a);
  const k=(W.cfs[+a.cf]||[])[1];
  if(k==="dup")return A.filter(x=>String(x)===v).length===1;
  if(k==="duprel")return A.slice(i).filter(x=>String(x)===v).length===1;
  if(k==="num")return NUM.test(v);
  if(k==="len10")return v.length===10;return true}
function why(W,a){if(a.allow==="any")return"всяка стойност е позволена";if(a.allow==="list")return`само от списъка: ${E(a.src)}`;
  if(a.allow==="custom")return`само ако формулата <code class="fnl">${E((W.cfs[+a.cf]||[""])[0])}</code> дава TRUE`;
  return({whole:"цяло число",dec:"число",len:"дължина на текста"})[a.allow]+" "+opTxt(a)}
function val(el,W){const id=el.id,a=Object.assign({allow:"any",op:"between",v1:"",v2:"",src:"",cf:"0",inp:"",style:"stop",msg:"",ttl:""},W.a);
  let A=W.rows.slice(),tab=0,circ=false,flash=-1,pend=null;const n0=W.rows.length;
  const right=`<div class="lk-dlgt">Data Validation (Проверка на данните)</div><div class="lk-tabs">${["Settings","Input Message","Error Alert"].map((t,i)=>`<button type="button" data-t="${i}">${t}</button>`).join("")}</div><div class="lk-dlgb">
    <div class="pn" data-p="0">${sel(id,"allow","Allow (разреши)",ALLOW.filter(x=>!W.allows||W.allows.includes(x[0])),a.allow,"v")}<div class="fs"></div></div>
    <div class="pn" data-p="1">${inp(id,"inp","Input message (подсказка, когато клетката е избрана)",a.inp,"i")}</div>
    <div class="pn" data-p="2">${sel(id,"style","Style (вид)",STY,a.style,"m")}${inp(id,"ttl","Title (заглавие)",a.ttl,"")}${inp(id,"msg","Error message (съобщение)",a.msg,"i")}</div></div>
    ${W.ex?'<button class="lk-go" type="button" data-b="chk">Провери отговора</button>':""}`;
  const {lf,out}=shell(el,W,W.h||"",right);
  const fs=el.querySelector(".fs");
  const fields=()=>{fs.innerHTML=a.allow==="list"?inp(id,"src","Source (източник – стойностите с ;)",a.src,"r")
      :a.allow==="custom"?sel(id,"cf","Formula (формула)",W.cfs.map((c,i)=>[i,c[0]]),a.cf,"r")
      :a.allow==="any"?'<p class="lk-hint">Без ограничение.</p>'
      :sel(id,"op","Data (условие)",OPS,a.op,"m")+(a.op==="between"?'<div class="lk-grid2">'+inp(id,"v1","Minimum",a.v1,"r")+inp(id,"v2","Maximum",a.v2,"r")+"</div>":inp(id,"v1",a.allow==="len"?"Length (дължина)":"Value (стойност)",a.v1,"r"));
    bind(fs)};
  const bind=root=>root.querySelectorAll("[data-a]").forEach(x=>{if(x._b)return;x._b=1;x.addEventListener(x.tagName==="SELECT"?"change":"input",()=>{a[x.dataset.a]=x.value;if(x.tagName==="SELECT"&&(x.dataset.a==="allow"||x.dataset.a==="op"))fields();draw()})});
  const tabs=()=>{el.querySelectorAll(".lk-tabs button").forEach(b=>b.classList.toggle("on",+b.dataset.t===tab));el.querySelectorAll(".pn").forEach(p=>p.classList.toggle("on",+p.dataset.p===tab))};
  el.querySelectorAll(".lk-tabs button").forEach(b=>b.addEventListener("click",()=>{tab=+b.dataset.t;tabs()}));
  const draw=()=>{const rows=[[W.col]].concat(A.map(v=>[v]));
    let h=`<div class="lk-tw"><table class="lk-t"><tr><th></th><th>${W.L}</th></tr>`+rows.map((r,i)=>`<tr><th>${i+1}</th><td class="${i===0?"h":""}${i>0&&circ&&!valid(W,a,A[i-1],i-1,A)?" circ":""}${i-1===flash?" new":""}${i>n0&&!valid(W,a,A[i-1],i-1,A)?" inv":""}${i>0&&NUM.test(r[0])?" n":""}">${E(r[0])}</td></tr>`).join("")+
      `<tr><th>${rows.length+1}</th><td class="sel"></td></tr></table></div>`;
    h+=(a.inp?`<div class="lk-tip"><b>${E(W.col)}</b>${E(a.inp)}</div>`:"")+
      `<div class="lk-ent"><input id="${id}-e" placeholder="Напишете в ${W.L}${rows.length+1} и Enter" autocomplete="off" spellcheck="false" aria-label="Стойност за клетка ${W.L}${rows.length+1}"><button type="button" data-b="ent">Enter</button></div>`+
      `<div class="lk-row" style="margin:0 0 6px"><button class="lk-go gh" type="button" data-b="circ">${circ?"Clear Validation Circles (махни кръговете)":"Circle Invalid Data (огради невалидните)"}</button></div><div class="lk-alw"></div>`;
    lf.innerHTML=h;const e=lf.querySelector("input");
    const enter=()=>{const v=e.value.trim();if(v==="")return;const i=A.length,T=A.concat([v]);
      if(valid(W,a,v,i,T)){A=T;flash=i;draw();out.innerHTML=`<div class="lk-msg ok">„${E(v)}“ е приета – отговаря на правилото (${why(W,a)}).</div>`;return}
      const m=a.msg||"This value doesn't match the data validation restrictions defined for this cell.",t=a.ttl||"Microsoft Excel";
      const B=a.style==="stop"?[["Retry","retry"],["Cancel","cancel"]]:a.style==="warning"?[["Yes","yes"],["No","retry"],["Cancel","cancel"]]:[["OK","yes"],["Cancel","cancel"]];
      lf.querySelector(".lk-alw").innerHTML=`<div class="lk-al" role="alertdialog"><div class="h"><span class="ic ${a.style}">${a.style==="stop"?"✕":a.style==="warning"?"!":"i"}</span>${E(t)}</div>${E(m)}${a.style==="warning"?"<br>Continue?":""}
        <small>${a.style==="stop"?"Stop – стойността не може да се въведе: Retry (опитай пак) или Cancel (откажи).":a.style==="warning"?"Warning – „Продължаване?“: Yes я въвежда въпреки грешката, No – поправяте, Cancel – отказвате.":"Information – само съобщава: OK я въвежда, Cancel – отказвате."}</small>
        <div class="bt">${B.map(([x,k])=>`<button type="button" data-r="${k}">${x}</button>`).join("")}</div></div>`;
      lf.querySelectorAll(".lk-al button").forEach(b=>b.addEventListener("click",()=>{const r=b.dataset.r;
        if(r==="yes"){A=T;flash=i;draw();out.innerHTML=`<div class="lk-msg er">„${E(v)}“ е въведена, въпреки че е невалидна (червено) – ${a.style==="warning"?"Warning":"Information"} не спира грешката. Circle Invalid Data ще я огради.</div>`}
        else if(r==="retry"){lf.querySelector(".lk-alw").innerHTML="";e.select();e.focus()}
        else{e.value="";lf.querySelector(".lk-alw").innerHTML="";out.innerHTML=`<div class="lk-msg ok">Въвеждането е отказано – клетката остава празна.</div>`}}));
      out.innerHTML=`<div class="lk-msg no">„${E(v)}“ не отговаря на правилото (${why(W,a)}).</div>`};
    e.addEventListener("keydown",ev=>{if(ev.key==="Enter")enter()});lf.querySelector('[data-b="ent"]').addEventListener("click",enter);
    lf.querySelector('[data-b="circ"]').addEventListener("click",()=>{circ=!circ;draw();const k=A.filter((v,i)=>!valid(W,a,v,i,A)).length;
      out.innerHTML=circ?`<div class="lk-msg ${k?"er":"ok"}">${k?`Оградени са <b>${k}</b> стойности, които не отговарят на правилото – въведени са преди него (или с Warning/Information).`:"Няма невалидни стойности."}</div>`:""})};
  const chk=el.querySelector('[data-b="chk"]');
  if(chk)chk.addEventListener("click",()=>{const G=Object.assign({op:"between",v1:"",v2:"",src:"",cf:"0"},W.goal),T=W.tests;
    const n=W.rows.length,r=T.map(v=>{const X=W.rows.concat([v]);return [v,valid(W,a,v,n,X),valid(W,G,v,n,X)]}),okR=r.every(x=>x[1]===x[2]),okS=!G.style||a.style===G.style,okM=!G.msg||a.msg.trim()!=="";
    const P=[];if(!okR)P.push("Правилото пропуска или спира не тези стойности, които трябва – вижте червените клетки в таблицата.");if(!okS)P.push(`Видът на съобщението (Style) трябва да е <b>${STY.find(x=>x[0]===G.style)[1]}</b>.`);if(!okM)P.push("Напишете съобщение за грешка (Error Alert → Error message).");
    out.innerHTML=(okR&&okS&&okM?`<div class="lk-msg ok">✔ Вярно! ${W.okmsg||""}</div>`:`<div class="lk-msg no">✘ Още не е вярно.</div>`+steps(P))+
      `<table class="lk-tt"><tr><th>Стойност</th><th>Вашето правило</th><th>Трябва</th></tr>${r.map(([v,x,y])=>`<tr><td>${E(v)}</td><td class="${x===y?"ok":"no"}">${x?"приема":"спира"}</td><td>${y?"приема":"спира"}</td></tr>`).join("")}</table>`});
  fields();bind(el);tabs();draw()}

/* ---------- заключени клетки и Protect Sheet ---------- */
function evalF(f,V){let s=f.slice(1).toUpperCase();
  s=s.replace(/SUM\(([A-Z])(\d+):([A-Z])(\d+)\)/g,(m,c1,r1,c2,r2)=>{let t=0;for(let r=+r1;r<=+r2;r++)for(let c=c1.charCodeAt(0);c<=c2.charCodeAt(0);c++)t+=num(V(r-1,c-65))||0;return String(t)});
  s=s.replace(/([A-Z])(\d+)/g,(m,c,r)=>String(num(V(+r-1,c.charCodeAt(0)-65))||0));
  if(!/^[\d.+\-*/() ]+$/.test(s))return"";try{const x=Function("return "+s)();return x.toFixed(2)}catch(e){return""}}
function prot(el,W){const id=el.id,D=W.data.map(r=>r.slice()),F=Object.assign({},W.f||{}),nR=D.length,nC=D[0].length;
  const key=(r,c)=>r+","+c,unl=new Set(W.unl||[]),hid=new Set(W.hid||[]),A={selL:true,selU:true,fmt:false,ins:false,del:false};let P=false,S=new Set(),cur=null;
  const V=(r,c)=>F[key(r,c)]?evalF(F[key(r,c)],V):D[r][c];
  const right=`<div class="lk-dlgt">Format Cells → Protection (Ctrl+1)</div><div class="lk-dlgb"><p class="lk-hint" style="margin:0 0 8px">Щракнете клетки в таблицата (всяко щракване маркира или размаркира), после задайте отметките.</p>
      <div class="lk-ck2 col"><label><input type="checkbox" data-c="L"><span>Locked (заключена)</span></label><label><input type="checkbox" data-c="H"><span>Hidden (скрита формула)</span></label></div></div>
    <div class="lk-dlgt">Review → Protect Sheet</div><div class="lk-dlgb"><div class="lk-ck2 col">
      <label><input type="checkbox" data-o="selL" checked><span>Select locked cells (избиране на заключени)</span></label><label><input type="checkbox" data-o="selU" checked><span>Select unlocked cells (избиране на отключени)</span></label>
      <label><input type="checkbox" data-o="fmt"><span>Format cells (форматиране)</span></label><label><input type="checkbox" data-o="del"><span>Delete rows (изтриване на редове)</span></label></div>
      <button class="lk-go" type="button" data-b="p" style="margin:6px 0 10px">Protect Sheet (защити листа)</button></div>
    ${W.ex?'<button class="lk-go" type="button" data-b="chk">Провери отговора</button>':""}`;
  const {lf,out}=shell(el,W,W.h||"",right);
  const msgP='<div class="lk-al" role="alertdialog"><div class="h"><span class="ic warning">!</span>Microsoft Excel</div>The cell or chart you\'re trying to change is on a protected sheet. To make a change, unprotect the sheet. You might be requested to enter a password.<small>Клетката е на защитен лист. За да я промените, махнете защитата (Unprotect Sheet) – може да се иска парола.</small></div>';
  const canSel=(r,c)=>!P||(unl.has(key(r,c))?A.selU:A.selL);
  const draw=()=>{let h=`<div class="lk-fb"><b>${cur?COL(cur[1])+(cur[0]+1):""}</b>${cur?(F[key(...cur)]?(P&&hid.has(key(...cur))?'<i>(формулата е скрита – Hidden)</i>':E(F[key(...cur)])):E(D[cur[0]][cur[1]])):""}</div>`;
    h+='<div class="lk-tw"><table class="lk-t"><tr><th></th>'+Array.from({length:nC},(_,c)=>`<th>${COL(c)}</th>`).join("")+"</tr>";
    for(let r=0;r<nR;r++){h+=`<tr><th>${r+1}</th>`;for(let c=0;c<nC;c++){const k=key(r,c),v=V(r,c);
      h+=`<td data-k="${k}" class="pick${r===0?" h":""}${unl.has(k)?" unl":""}${S.has(k)?" sel":""}${NUM.test(v)?" n":""}">${E(v)}${hid.has(k)?'<span class="hb">H</span>':""}</td>`}h+="</tr>"}
    h+='</table></div><div class="lk-lg"><span><i style="background:#fef9c3"></i>отключена (без Locked)</span><span><i style="background:#fff;box-shadow:inset 0 0 0 2px #2563eb"></i>маркирана</span><span><b style="color:#7c3aed;font-size:11px">H</b> Hidden</span></div>';
    h+=`<div class="lk-sub">Листът е ${P?'<b style="color:#b91c1c">защитен</b>':'<b style="color:#065f46">незащитен</b>'}${cur?` · действие с ${COL(cur[1])}${cur[0]+1}`:""}</div><div class="lk-ent"><input id="${id}-w" placeholder="Напишете нова стойност" autocomplete="off" aria-label="Нова стойност"><button type="button" data-b="w">Enter</button><button type="button" data-b="d">Delete</button><button type="button" data-b="tab">Tab ⇥</button></div><div class="lk-alw"></div>`;
    lf.innerHTML=h;
    lf.querySelectorAll("td[data-k]").forEach(td=>td.addEventListener("click",()=>{const [r,c]=td.dataset.k.split(",").map(Number);
      if(!canSel(r,c)){out.innerHTML='<div class="lk-msg er">При защитения лист тази клетка не може да се избере (махнато е „Select locked cells“).</div>';return}
      const k=td.dataset.k;if(P){S=new Set([k])}else if(S.has(k))S.delete(k);else S.add(k);cur=[r,c];out.innerHTML="";draw();sync()}));
    const act=d=>{if(!cur){out.innerHTML='<div class="lk-msg er">Първо щракнете клетка.</div>';return}const k=key(...cur),al=lf.querySelector(".lk-alw");
      if(P&&!unl.has(k)){al.innerHTML=msgP;out.innerHTML=`<div class="lk-msg ok">Защитата работи: ${COL(cur[1])}${cur[0]+1} е заключена${F[k]?" – формулата е запазена":""}.</div>`;return}
      const nv=d?"":lf.querySelector(`#${id}-w`).value.trim();const had=F[k];delete F[k];D[cur[0]][cur[1]]=nv;draw();
      out.innerHTML=had?`<div class="lk-msg no">Формулата <code class="fnl">${E(had)}</code> е ${d?"изтрита":"заменена"} – ${P?"":"листът не е защитен, затова нищо не я пази. "}Сумите, които зависят от нея, вече са грешни.</div>`:`<div class="lk-msg ok">В ${COL(cur[1])}${cur[0]+1} е записано „${E(nv)}“${P?" – клетката е отключена, затова може":""}.</div>`};
    lf.querySelector('[data-b="w"]').addEventListener("click",()=>act(false));lf.querySelector(`#${id}-w`).addEventListener("keydown",e=>{if(e.key==="Enter")act(false)});
    lf.querySelector('[data-b="d"]').addEventListener("click",()=>act(true));
    lf.querySelector('[data-b="tab"]').addEventListener("click",()=>{const L=[];for(let r=0;r<nR;r++)for(let c=0;c<nC;c++)if(canSel(r,c))L.push([r,c]);
      const i=cur?L.findIndex(x=>x[0]===cur[0]&&x[1]===cur[1]):-1;cur=L[(i+1)%L.length];S=new Set([key(...cur)]);draw();sync();
      out.innerHTML=P&&!A.selL?'<div class="lk-msg ok">Tab прескача само между отключените клетки – удобно за попълване на бланка.</div>':""})};
  const cbs=el.querySelectorAll("[data-c]");
  const sync=()=>{const L=[...S];cbs.forEach(x=>{const set=x.dataset.c==="L"?L.map(k=>!unl.has(k)):L.map(k=>hid.has(k));x.disabled=P||!L.length;x.checked=set.length&&set.every(Boolean);x.indeterminate=set.some(Boolean)&&!set.every(Boolean)})};
  cbs.forEach(x=>x.addEventListener("change",()=>{S.forEach(k=>{if(x.dataset.c==="L"){if(x.checked)unl.delete(k);else unl.add(k)}else{if(x.checked)hid.add(k);else hid.delete(k)}});draw();sync()}));
  el.querySelectorAll("[data-o]").forEach(x=>x.addEventListener("change",()=>{A[x.dataset.o]=x.checked}));
  const pb=el.querySelector('[data-b="p"]');
  pb.addEventListener("click",()=>{P=!P;pb.textContent=P?"Unprotect Sheet (махни защитата)":"Protect Sheet (защити листа)";el.querySelectorAll("[data-o]").forEach(x=>x.disabled=P);
    if(P){S=cur?new Set([key(...cur)]):new Set();if(cur&&!canSel(...cur)){cur=null;S=new Set()}}draw();sync();
    out.innerHTML=P?`<div class="lk-msg ok">Листът е защитен. Опитайте да промените клетка с формула и жълта клетка.</div>`+steps([`Заключени клетки: ${nR*nC-unl.size} – не могат да се променят.`,`Отключени (жълти): ${unl.size} – там може да се пише.`].concat(hid.size?[`Скрити формули: ${hid.size} – в лентата за формули не се виждат.`]:[])):'<div class="lk-msg er">Защитата е махната – всички клетки могат да се променят.</div>'});
  const chk=el.querySelector('[data-b="chk"]');
  if(chk)chk.addEventListener("click",()=>{const G=W.goal,eq=(s,L)=>s.size===L.length&&L.every(k=>s.has(k)),Q=[];
    if(!eq(unl,G.unl))Q.push(`Отключени трябва да са точно клетките за попълване (${G.unl.length}). Сега са отключени ${unl.size}${[...unl].some(k=>!G.unl.includes(k))?" – между тях има и клетки, които трябва да останат заключени":""}.`);
    if(G.hid&&!G.hid.every(k=>hid.has(k)))Q.push("Не на всички клетки с формули е сложено Hidden.");
    if(G.prot&&!P)Q.push("Листът не е защитен – Locked и Hidden действат едва след Protect Sheet.");
    if(G.selL===false&&A.selL)Q.push("Махнете „Select locked cells“, за да не може да се избират заключените клетки.");
    out.innerHTML=Q.length?`<div class="lk-msg no">✘ Още не е вярно.</div>`+steps(Q):`<div class="lk-msg ok">✔ Вярно! ${W.okmsg||""}</div>`});
  draw();sync()}

/* ---------- нивата на защита ---------- */
const LV=[["sheet","Protect Sheet – защита на листа (жълтите клетки са отключени)"],["book","Protect Workbook – структурата (листовете)"],["enc","Encrypt with Password – парола за отваряне"],["fin","Mark as Final – отбелязан като окончателен"]];
const ACT=[["Да отвори файла без паролата","open"],["Да пише в жълта клетка (за попълване)","write"],["Да промени клетка с формула","formula"],["Да изтрие или преименува лист","sheetop"],["Да запише промени във файла","save"]];
function res(t,k){if(k==="open")return t.enc?["n","Excel иска паролата – без нея файлът не се отваря (шифрован е)."]:["y","Отваря се."];
  const f=t.fin?["w","Отваря се само за четене, но има бутон „Edit Anyway“ (редактирай все пак) – само предупреждение."]:null;
  if(k==="write")return f||["y","Може – клетката е отключена"+(t.sheet?"":" (листът и без това не е защитен)")+"."];
  if(k==="formula")return t.sheet?["n","Не може – клетката е заключена, а листът е защитен."]:f||["y","Може – нищо не я пази (формулата може да се изтрие по погрешка)."];
  if(k==="sheetop")return t.book?["n","Не може – командите Delete и Rename са сиви (защитена структура)."]:f||["y","Може."];
  return f||["y","Може."]}
function lvl(el,W){const id=el.id,a=Object.assign({sheet:false,book:false,enc:false,fin:false},W.a);
  const right=`<div class="lk-dlgt">Включени защити</div><div class="lk-dlgb"><div class="lk-ck2 col">${LV.map(([k,t])=>`<label><input type="checkbox" data-a="${k}"${a[k]?" checked":""}><span>${t}</span></label>`).join("")}</div></div>
    ${W.ex?'<button class="lk-go" type="button" data-b="chk">Провери отговора</button>':""}`;
  const {lf,out}=shell(el,W,W.h||"",right);
  const draw=()=>{lf.innerHTML=`<div class="lk-sub">Какво може друг човек, който получи файла?</div><table class="lk-mx">${ACT.map(([t,k])=>{const [c,x]=res(a,k);return `<tr class="${c}"><td>${t}</td><td class="${c}"><span class="m">${c==="y"?"✔":c==="n"?"✘":"!"}</span>${x}</td></tr>`}).join("")}</table>`};
  el.querySelectorAll("[data-a]").forEach(x=>x.addEventListener("change",()=>{a[x.dataset.a]=x.checked;draw();out.innerHTML=""}));
  const chk=el.querySelector('[data-b="chk"]');
  if(chk)chk.addEventListener("click",()=>{const G=W.goal,bad=LV.filter(([k])=>!!a[k]!==!!G[k]);
    out.innerHTML=bad.length?`<div class="lk-msg no">✘ Още не е вярно.</div>`+steps(ACT.filter(([t,k])=>res(a,k)[0]!==res(G,k)[0]).map(([t,k])=>`<b>${t}</b>: при вашия избор – ${res(a,k)[1]} А трябва: ${res(G,k)[1]}`).concat(bad.some(([k])=>a[k]&&!G[k])&&ACT.every(([t,k])=>res(a,k)[0]===res(G,k)[0])?["Има излишна защита – махнете това, което не се иска."]:[]))
      :`<div class="lk-msg ok">✔ Вярно! ${W.okmsg||""}</div>`});
  draw()}

/* ---------- Коя защита? ---------- */
function pick(el,W){const T=W.tools;
  el.innerHTML=`<div class="lk-box ex one"><div><div class="lk-hd">${E(W.title||"Коя защита?")}<small class="e">Упражнение</small></div><p class="q" style="font-weight:700;color:#1e3a8a">${W.q||""}</p><div class="lk-pk">`+
    W.qs.map(([q],i)=>`<div data-i="${i}"><p>${i+1}. ${q}</p><div class="lk-row">${T.map((t,j)=>`<button type="button" data-j="${j}">${E(t)}</button>`).join("")}</div><div class="o"></div></div>`).join("")+"</div></div></div>";
  el.querySelectorAll(".lk-pk>div").forEach(d=>{const [,k,why]=W.qs[+d.dataset.i];d.querySelectorAll("button").forEach(b=>b.addEventListener("click",()=>{const j=+b.dataset.j;
    d.querySelectorAll("button").forEach(x=>x.className="");b.className=j===k?"ok":"no";
    d.querySelector(".o").innerHTML=j===k?`<div class="lk-msg ok">✔ Вярно! ${why}</div>`:`<div class="lk-msg no">✘ Не е вярно. Опитайте пак.</div>`}))})}

const K={val,prot,lvl,pick},C=window.LKW||{};
for(const id in C){const el=document.getElementById(id);if(el&&K[C[id].k])K[C[id].k](el,C[id])}
})();
"""

def js():
    return "window.LKW=" + json.dumps(LKW, ensure_ascii=False) + ";\n" + JS
