# Интерактивните елементи на урок 12 (данни от външни източници): внасяне на CSV/TXT, Text to Columns, Power Query,
# From Web, запис като CSV и „Кой инструмент?“. Стиловете са общи с уроци 6, 10, 11, 13 (l11lk.CSS) + CSS5.
# Всеки елемент е <div class="lk" id="…"></div>, настройките са в LKW (id → настройки), рисува ги JS.
# k: csv – text (съдържанието на файла), enc ("utf8" | "1251" – как е записан), a = {fo, del, ph} (File Origin, Delimiter,
#    тип на колоната phcol), goal = верните настройки; t2c – lines, a = {tab, semi, comma, space, other, cons}, goal;
#    pq – src (+ src2 за Refresh), steps (готови стъпки), goal (таблицата, която трябва да се получи);
#    web – tables [{name, cap, rows}]; save – sheets [{name, rows}] (клетка: текст или [показано, формула]); pick – qs, tools.
# ex=True – упражнение с „Провери отговора“.
import json
from l11lk import CSS as CSS11

LKW = {}
def W(id, **cfg):
    LKW[id] = cfg
    return f'<div class="lk" id="{id}"></div>'

CSS5 = r"""
.lk-np{border:1px solid #d1d5db;border-radius:10px;overflow:hidden;background:#fff;margin:0 0 12px}
.lk-np .t{background:#f3f4f6;border-bottom:1px solid #e5e7eb;padding:5px 10px;font-size:13px;font-weight:700;color:#374151}
.lk-np pre{margin:0;padding:10px 12px;font:14px/1.55 "JetBrains Mono",Consolas,monospace;font-variant-ligatures:none;white-space:pre;overflow-x:auto;color:#111827;background:#fff}
.lk-np pre i{font-style:normal;color:#2563eb;background:#dbeafe;border-radius:3px;padding:0 2px}
.lk-np pre u{text-decoration:none;color:#c2410c;background:#ffedd5;border-radius:3px}
.lk-t td.bad2{background:#fee2e2;color:#991b1b;font-weight:700}
.lk-t td.num{text-align:right}
.lk-t th.ty{font-size:11.5px;color:#6b7280;text-align:left}
.lk-t td.err{background:#fee2e2;color:#b91c1c;font-weight:700;font-style:italic}
.lk-t td.nul{color:#9ca3af;font-style:italic}
.lk-t td.hl{background:#fef3c7}
.lk-t tr.gone td{background:#fee2e2;color:#991b1b;text-decoration:line-through}
.lk-t td.sep{border-left:2px solid #2563eb}
.lk-pqs{border:1px solid #e5e7eb;border-radius:10px;background:#fff;margin:0 0 12px}
.lk-pqs .t{font-size:12.5px;font-weight:800;color:#6b7280;letter-spacing:.04em;padding:8px 12px 4px}
.lk-pqs ol{list-style:none;margin:0;padding:0 6px 6px}
.lk-pqs li{display:flex;justify-content:space-between;align-items:center;gap:6px;padding:5px 8px;border-radius:7px;font-size:14.5px;cursor:pointer}
.lk-pqs li.on{background:#dcfce7;font-weight:700}
.lk-pqs li button{border:0;background:none;color:#b91c1c;font-size:16px;cursor:pointer;padding:0 4px}
.lk-pqb{display:flex;flex-wrap:wrap;gap:6px;margin:0 0 10px}
.lk-pqb button{font:inherit;font-size:14px;border:1px solid #d1d5db;border-radius:8px;background:#f9fafb;padding:6px 10px;cursor:pointer}
.lk-pqb button:hover{background:#ecfdf5;border-color:#10b981}
.lk-ck2{display:flex;flex-wrap:wrap;gap:6px 14px;margin:0 0 12px}
.lk-ck2 label{display:flex;align-items:center;gap:6px;font-weight:600;font-size:15px;cursor:pointer}
.lk-ck2 input[type=checkbox]{width:18px;height:18px;accent-color:var(--acc,#1d6f42)}
.lk-ck2 input[type=text]{width:3em;font:700 15px "JetBrains Mono",monospace;padding:3px 6px;border:1px solid #d1d5db;border-radius:6px;text-align:center}
.lk-nav{display:grid;gap:6px;margin:0 0 12px}
.lk-nav button{text-align:left;font:inherit;font-size:15px;border:1px solid #d1d5db;border-radius:9px;background:#fff;padding:8px 12px;cursor:pointer}
.lk-nav button.on{border-color:var(--acc,#1d6f42);box-shadow:0 0 0 2px var(--acc,#1d6f42) inset;background:#f0fdf4}
.lk-nav button small{display:block;color:#6b7280;font-size:13px}
.lk-ls{margin:6px 0 0;padding-left:20px;font-size:14.5px}.lk-ls li{margin:3px 0}
"""
CSS = CSS11 + CSS5

JS = r"""
/* Урок 12: внасяне на данни */
(function(){
const E=s=>String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/"/g,"&quot;"),COL=c=>String.fromCharCode(65+c),NUM=/^-?\d+([.,]\d+)?$/;
const wait=ms=>new Promise(r=>setTimeout(r,ms));
const steps=L=>`<ol class="lk-st">${L.map(s=>`<li>${s}</li>`).join("")}</ol>`;
const sel=(id,k,label,opts,v,cls)=>`<div class="lk-f ${cls||""}"><label for="${id}-${k}">${label}</label><select id="${id}-${k}" data-a="${k}">${opts.map(([a,t])=>`<option value="${E(a)}"${String(a)===String(v)?" selected":""}>${E(t)}</option>`).join("")}</select></div>`;
const shell=(el,W,h,right)=>{el.innerHTML=`<div class="lk-box${W.ex?" ex":""}"><div><div class="lk-hd">${E(W.title||"")}<small${W.ex?' class="e"':""}>${W.ex?"Упражнение":"Опитай"}</small></div><div class="lk-l"></div></div><div class="lk-p">${W.q?`<p class="q">${W.q}</p>`:""}${h?`<h4>${E(h)}</h4>`:""}${right}<div class="lk-out" aria-live="polite"></div></div></div>`;
  return{lf:el.querySelector(".lk-l"),out:el.querySelector(".lk-out")}};
/* таблица: h – заглавия на колоните (или null), rows, cls(r,c) → клас */
function grid(rows,o){o=o||{};const n=Math.max(1,...rows.map(r=>r.length));let h='<div class="lk-tw"><table class="lk-t"><tr><th></th>';
  for(let c=0;c<n;c++)h+=`<th>${COL(c)}</th>`;h+="</tr>";
  if(o.ty)h+='<tr><th></th>'+Array.from({length:n},(_,c)=>`<th class="ty">${o.ty[c]||""}</th>`).join("")+"</tr>";
  rows.forEach((r,i)=>{h+=`<tr class="${o.rcls?o.rcls(i)||"":""}"><th>${i+1}</th>`;for(let c=0;c<n;c++){const v=r[c]==null?"":r[c],k=o.cls?o.cls(i,c,v)||"":"";h+=`<td class="${i===0&&o.head!==false?"h ":""}${k}">${E(v)}</td>`}h+="</tr>"});
  return h+"</table></div>"}
const np=(name,txt)=>`<div class="lk-np"><div class="t">${E(name)} – Notepad</div><pre>${E(txt).replace(/\t/g,"<i>⇥</i>").replace(/\n/g,"\n")}</pre></div>`;

/* ---------- кодировки ---------- */
const CYR="АБВГДЕЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯабвгдежзийклмнопрстуфхцчшщъыьэюя";
function bytes(s,enc){if(enc!=="1251")return new TextEncoder().encode(s);const b=[];for(const ch of s){const i=CYR.indexOf(ch);b.push(i>=0?0xC0+i:ch==="Ё"?0xA8:ch==="ё"?0xB8:ch.charCodeAt(0)<128?ch.charCodeAt(0):63)}return new Uint8Array(b)}
const LBL={"65001":"utf-8","1251":"windows-1251","1252":"windows-1252"};
function decode(W,fo){let t;try{t=new TextDecoder(LBL[fo]).decode(bytes(W.text,W.enc))}catch(e){t=W.text}return t.replace(/^﻿/,"")}
const DEL={";":"Semicolon (точка и запетая)",",":"Comma (запетая)","\t":"Tab (табулация)"," ":"Space (интервал)"};
function parse(W,a){const t=decode(W,a.fo),rows=t.split(/\r?\n/).filter(x=>x!=="").map(l=>l.split(a.del));
  const ph=rows[0].indexOf(W.phcol);return rows.map((r,i)=>r.map((v,c)=>i>0&&(c!==ph||a.ph!=="text")&&/^-?\d+$/.test(v)?String(+v):v))}
function csv(el,W){const id=el.id,a=Object.assign({},W.a),good=W.goal||{fo:W.enc==="1251"?"1251":"65001",del:W.del,ph:"text"},ref=parse(W,good);
  const right=`<div class="lk-dlgt">${E(W.file)} – прозорецът за внасяне</div><div class="lk-dlgb">`+
    sel(id,"fo","File Origin (кодировка)",[["65001","65001: Unicode (UTF-8)"],["1251","1251: Cyrillic (Windows)"],["1252","1252: Western European (Windows)"]],a.fo,"v")+
    sel(id,"del","Delimiter (разделител)",Object.entries(DEL),a.del,"r")+
    (W.phcol?sel(id,"ph",`Тип на колона „${W.phcol}“ (в Transform Data)`,[["auto","автоматично (Based on first 200 rows)"],["text","Text (текст)"]],a.ph,"i"):"")+
    `</div><button class="lk-go" type="button">${W.ex?"Провери отговора":"Load (Зареди)"}</button>`;
  const {lf,out}=shell(el,W,W.h||"",right);
  const draw=(done)=>{const rows=parse(W,a),same=rows.length===ref.length&&rows[0].length===ref[0].length,ph=ref[0].indexOf(W.phcol);
    const cls=(i,c,v)=>{if(!same)return rows[0].length===1&&ref[0].length>1?"bad2":"";return v!==ref[i][c]?"bad2":/^-?\d+$/.test(v)&&i>0?"num":""};
    lf.innerHTML=np(W.file,W.text)+`<div class="lk-sub">${done?"В листа на Excel":"Преглед в прозореца за внасяне"}</div>`+grid(rows,{cls})+'<div class="lk-lg"><span><i style="background:#fee2e2"></i>проблем</span><span><i style="background:#dbeafe"></i>⇥ – табулация във файла</span></div>'};
  const probs=()=>{const rows=parse(W,a),P=[],ph=ref[0].indexOf(W.phcol);
    if(a.fo!==good.fo)P.push(`Буквите са <b>нечетими</b> – File Origin е грешен. Файлът е записан в ${good.fo==="65001"?"UTF-8":"1251: Cyrillic"}, а Excel го чете като ${a.fo==="65001"?"UTF-8":a.fo==="1251"?"1251: Cyrillic":"1252: Western European"}.`);
    if(rows[0].length===1&&ref[0].length>1)P.push(`Всичко е в <b>една колона</b> – разделителят е грешен. Вижте в Notepad какво стои между стойностите.`);
    else if(a.del!==good.del)P.push(`Колоните не излизат правилно – разделителят е грешен.`);
    if(W.phcol&&a.ph!=="text")P.push(`В колона „${E(W.phcol)}“ е изчезнала <b>нулата</b> в началото (0888… → 888…) – Excel я е приел за число. Задайте тип <b>Text</b>.`);return P};
  el.querySelectorAll("[data-a]").forEach(x=>x.addEventListener("change",()=>{a[x.dataset.a]=x.value;draw();out.innerHTML=""}));
  el.querySelector(".lk-p>.lk-go").addEventListener("click",()=>{const P=probs();draw(!W.ex||!P.length);
    out.innerHTML=(P.length?`<div class="lk-msg no">${W.ex?"✘ Не е вярно. ":"Има проблем: "}${P.length===1?"":"("+P.length+")"}</div>`+steps(P):`<div class="lk-msg ok">${W.ex?"✔ Вярно! ":""}Данните са внесени правилно: ${ref.length-1} реда и ${ref[0].length} колони.</div>`+(W.okmsg?`<p>${W.okmsg}</p>`:""))});
  draw()}

/* ---------- Text to Columns ---------- */
function split(W,a){const D=[];if(a.tab)D.push("\t");if(a.semi)D.push(";");if(a.comma)D.push(",");if(a.space)D.push(" ");if(a.other)D.push(a.other);
  return W.lines.map(l=>{if(!D.length)return[l];let p=[l];D.forEach(d=>{p=p.flatMap(x=>x.split(d))});return a.cons?p.filter((x,i)=>x!==""||i===0):p})}
function t2c(el,W){const id=el.id,a=Object.assign({tab:false,semi:false,comma:false,space:false,other:"",cons:false},W.a),ref=W.goal?split(W,W.goal):null;
  const ck=(k,t)=>`<label><input type="checkbox" data-a="${k}"${a[k]?" checked":""}> ${t}</label>`;
  const right=`<div class="lk-dlgt">Convert Text to Columns Wizard – Step 2 of 3</div><div class="lk-dlgb"><p style="margin:0 0 6px;font-weight:700;font-size:13.5px;color:#4b5563">Delimiters (разделители)</p><div class="lk-ck2">${ck("tab","Tab")}${ck("semi","Semicolon")}${ck("comma","Comma")}${ck("space","Space")}<label>Other: <input type="text" data-a="other" maxlength="1" value="${E(a.other)}"></label></div><div class="lk-ck2">${ck("cons","Treat consecutive delimiters as one (няколко поредни разделителя – като един)")}</div></div><button class="lk-go" type="button">${W.ex?"Провери отговора":"Finish (Готово)"}</button>`;
  const {lf,out}=shell(el,W,W.h||"",right);
  const draw=fin=>{const rows=split(W,a);lf.innerHTML=(fin?"":`<div class="lk-sub">Преди: всичко е в колона A</div>`+grid(W.lines.map(l=>[l]),{head:false}))+`<div class="lk-sub">${fin?"След Finish":"Data preview – така ще се раздели"}</div>`+grid(rows,{head:false,cls:(i,c,v)=>(c?"sep ":"")+(v===""?"hl":"")})};
  el.querySelectorAll("[data-a]").forEach(x=>x.addEventListener(x.type==="checkbox"?"change":"input",()=>{a[x.dataset.a]=x.type==="checkbox"?x.checked:x.value;draw();out.innerHTML=""}));
  el.querySelector(".lk-p>.lk-go").addEventListener("click",()=>{const rows=split(W,a);draw(true);const n=Math.max(...rows.map(r=>r.length)),emp=rows.some(r=>r.some(v=>v===""));
    if(W.ex){const ok=JSON.stringify(rows)===JSON.stringify(ref);out.innerHTML=ok?`<div class="lk-msg ok">✔ Вярно! ${W.okmsg||""}</div>`:`<div class="lk-msg no">✘ Не е вярно. `+(n===1?"Данните са още в една колона – изберете знака, който стои между стойностите.":emp?"Има празни клетки (жълто) – между стойностите има по няколко разделителя.":"Частите не са както трябва – вижте кой знак разделя стойностите.")+"</div>";return}
    out.innerHTML=steps([`Получават се <b>${n}</b> ${n===1?"колона":"колони"}.`].concat(emp?["Жълто – празни клетки: на тези места има два разделителя един до друг. Помага отметката „Treat consecutive delimiters as one“."]:[]))});
  draw()}

/* ---------- Power Query ---------- */
const PROPER=s=>s.toLowerCase().replace(/(^|[\s\-])(\S)/g,(m,a,b)=>a+b.toUpperCase());
function run(src,ops){let h=src[0].slice(),r=src.slice(1).map(x=>x.slice()),ty={},info="";
  for(const op of ops){const [k,c,x,y]=op,i=h.indexOf(c);info="";
    if(k==="rmcol"&&i>=0){h.splice(i,1);r.forEach(z=>z.splice(i,1));const t={};Object.keys(ty).forEach(q=>{if(q!==c)t[q]=ty[q]});ty=t}
    else if(k==="dedup"){const s=new Set(),n0=r.length;r=r.filter(z=>{const q=JSON.stringify(z);if(s.has(q))return false;s.add(q);return true});info=`махнати ${n0-r.length} повтарящи се реда`}
    else if(k==="blank"){const n0=r.length;r=r.filter(z=>z.some(v=>v!==""&&v!=null));info=`махнати ${n0-r.length} празни реда`}
    else if(k==="trim"&&i>=0)r.forEach(z=>z[i]=String(z[i]).trim());
    else if(k==="proper"&&i>=0)r.forEach(z=>z[i]=PROPER(String(z[i])));
    else if(k==="replace"&&i>=0)r.forEach(z=>{if(String(z[i])===x)z[i]=y});
    else if(k==="type"&&i>=0){ty[c]=x;if(x==="num")r.forEach(z=>{const v=String(z[i]).replace(",",".");z[i]=v===""?"null":NUM.test(v)?String(+v):"Error"})}
    else if(k==="filter"&&i>=0){const n0=r.length;r=r.filter(z=>String(z[i])===x);info=`останаха ${r.length} от ${n0} реда`}
    else if(k==="split"&&i>=0){const P=r.map(z=>String(z[i]).split(x)),n=Math.max(...P.map(p=>p.length));h.splice(i,1,...Array.from({length:n},(_,j)=>c+"."+(j+1)));r.forEach((z,j)=>z.splice(i,1,...Array.from({length:n},(_,q)=>P[j][q]==null?"":P[j][q])))}}
  return{h,r,ty,info}}
const OPN={rmcol:"Removed Columns",dedup:"Removed Duplicates",blank:"Removed Blank Rows",trim:"Trimmed Text",proper:"Capitalized Each Word",replace:"Replaced Value",type:"Changed Type",filter:"Filtered Rows",split:"Split Column by Delimiter"};
const opTxt=o=>OPN[o[0]]+(o[1]?` („${o[1]}“${o[0]==="replace"?`: „${o[2]}“ → „${o[3]}“`:o[0]==="filter"?` = „${o[2]}“`:o[0]==="type"?`: ${o[2]==="num"?"Number":"Text"}`:o[0]==="split"?` по „${o[2]}“`:""})`:"");
function pq(el,W){const id=el.id;let ops=(W.steps||[]).map(x=>x.slice()),cur=ops.length,src=W.src,ref=0,col=null;
  const right=`<div class="lk-dlgt">Power Query Editor</div><div class="lk-dlgb"><div class="lk-f"><label for="${id}-c">Колона</label><select id="${id}-c"></select></div>
    <div class="lk-pqb"><button data-o="rmcol">Remove Columns</button><button data-o="dedup">Remove Duplicates</button><button data-o="blank">Remove Blank Rows</button><button data-o="trim">Trim</button><button data-o="proper">Capitalize Each Word</button><button data-o="tnum">Data Type: Number</button><button data-o="ttext">Data Type: Text</button></div>
    <div class="lk-grid2"><div class="lk-f"><label for="${id}-x">Replace Values: стойност / Filter: равно на / Split: разделител</label><input id="${id}-x" autocomplete="off"></div><div class="lk-f"><label for="${id}-y">Replace with (с какво)</label><input id="${id}-y" autocomplete="off"></div></div>
    <div class="lk-pqb"><button data-o="replace">Replace Values</button><button data-o="filter">Filter Rows</button><button data-o="split">Split Column</button></div></div>
    <div class="lk-pqs"><div class="t">APPLIED STEPS (приложени стъпки)</div><ol></ol></div>
    <div class="lk-row">${W.ex?'<button class="lk-go" type="button" data-b="chk">Провери резултата</button>':'<button class="lk-go" type="button" data-b="load">Close &amp; Load</button>'+(W.src2?'<button class="lk-go gh" type="button" data-b="ref">Refresh – новият файл</button>':"")}</div>`;
  const {lf,out}=shell(el,W,W.h||"",right),ol=el.querySelector(".lk-pqs ol"),cs=el.querySelector(`#${id}-c`);
  const draw=(flash)=>{const st=run(src,ops.slice(0,cur)),prev=cur?run(src,ops.slice(0,cur-1)):null,last=cur?ops[cur-1]:null;
    cs.innerHTML=st.h.map(c=>`<option${c===col?" selected":""}>${E(c)}</option>`).join("");col=cs.value;
    ol.innerHTML=["Source","Promoted Headers"].map(t=>`<li class="${cur===0&&t==="Promoted Headers"?"on":""}" data-i="0"><span>${t}</span></li>`).join("")+ops.map((o,i)=>`<li class="${i+1===cur?"on":""}" data-i="${i+1}"><span>${E(opTxt(o))}</span><button type="button" title="Изтрий стъпката" data-x="${i}">×</button></li>`).join("");
    ol.querySelectorAll("li").forEach(li=>li.addEventListener("click",e=>{if(e.target.dataset.x!=null){ops.splice(+e.target.dataset.x,1);cur=ops.length;draw();out.innerHTML="";return}cur=+li.dataset.i;draw();out.innerHTML=""}));
    const ci=last&&last[1]?st.h.indexOf(last[1]):-1,ty=st.h.map(c=>st.ty[c]==="num"?"1²3":"ABC");
    lf.innerHTML=(ref?`<div class="lk-sub">Източник: ${E(W.file2||"новият файл")}</div>`:`<div class="lk-sub">${E(W.file||"Източникът")} – ${src.length-1} реда</div>`)+
      `<div class="lk-sub" style="margin-top:6px">Преглед след стъпка ${cur?`„${E(OPN[last[0]])}“`:"Promoted Headers"} – ${st.r.length} реда</div>`+
      grid([st.h].concat(st.r),{ty,cls:(i,c,v)=>i===0?"":v==="Error"?"err":v==="null"?"nul":(c===ci&&flash?"hl ":"")+(st.ty[st.h[c]]==="num"?"num":"")})+
      (W.goal?`<div class="lk-sub">Трябва да се получи (${W.goal.length-1} реда)</div>`+grid(W.goal):"");
    if(st.info&&flash)out.innerHTML=`<div class="lk-msg ok">${E(OPN[last[0]])}: ${st.info}.</div>`};
  cs.addEventListener("change",()=>{col=cs.value});
  el.querySelectorAll(".lk-pqb button").forEach(b=>b.addEventListener("click",()=>{const o=b.dataset.o,x=el.querySelector(`#${id}-x`).value,y=el.querySelector(`#${id}-y`).value;let op;
    if(o==="dedup"||o==="blank")op=[o];else if(o==="tnum")op=["type",col,"num"];else if(o==="ttext")op=["type",col,"text"];
    else if(o==="replace"||o==="filter"||o==="split"){if(o!=="replace"&&x===""){out.innerHTML='<div class="lk-msg er">Напишете стойността в полето вляво.</div>';return}op=o==="replace"?[o,col,x,y]:[o,col,x]}else op=[o,col];
    ops.splice(cur,ops.length-cur,op);cur=ops.length;out.innerHTML="";draw(true);
    const st=run(src,ops);if(st.r.some(r=>r.includes("Error")))out.innerHTML='<div class="lk-msg er">Има клетки „Error“ – текст, който не може да стане число (напр. „н/а“). Първо Replace Values, после Data Type: Number – или изтрийте стъпката (×).</div>'}));
  const chk=el.querySelector('[data-b="chk"]'),ld=el.querySelector('[data-b="load"]'),rf=el.querySelector('[data-b="ref"]');
  if(chk)chk.addEventListener("click",()=>{const st=run(src,ops),key=r=>JSON.stringify(r),A=st.r.map(key).sort(),B=W.goal.slice(1).map(key).sort(),hOk=key(st.h)===key(W.goal[0]);
    const ok=hOk&&key(A)===key(B);cur=ops.length;draw();const P=[];if(!hOk)P.push(`Колоните не са същите: имате ${st.h.map(E).join(", ")}, а трябва ${W.goal[0].map(E).join(", ")}.`);
    else if(st.r.length!==W.goal.length-1)P.push(`Редовете са ${st.r.length}, а трябва да са ${W.goal.length-1}.`);else if(!ok)P.push("Броят е верен, но някои стойности се различават – сравнете с таблицата долу.");
    out.innerHTML=ok?`<div class="lk-msg ok">✔ Вярно! ${W.okmsg||""}</div>`:`<div class="lk-msg no">✘ Още не е готово.</div>`+steps(P)});
  if(ld)ld.addEventListener("click",()=>{const st=run(src,ops);out.innerHTML=`<div class="lk-msg ok">Close &amp; Load: в листа влизат ${st.r.length} реда и ${st.h.length} колони.</div>`+steps(["Стъпките остават записани в заявката – в листа влиза само резултатът.","Когато следващия месец файлът се смени, натиснете <b>Refresh</b> – стъпките се изпълняват отново върху новите данни."])});
  if(rf)rf.addEventListener("click",()=>{ref=1-ref;src=ref?W.src2:W.src;cur=ops.length;draw();const st=run(src,ops);
    out.innerHTML=`<div class="lk-msg ok">Refresh: взети са данните от ${E(ref?W.file2:W.file)} (${src.length-1} реда) и всички ${ops.length} стъпки са изпълнени отново → ${st.r.length} реда.</div>`+(st.r.some(r=>r.includes("Error"))?'<div class="lk-msg er">В новите данни има стойности, които стъпките не очакват (Error) – добавете стъпка за тях.</div>':"")});
  draw()}

/* ---------- From Web ---------- */
function web(el,W){let n=0,on=-1,loaded=false;
  const right=`<div class="lk-dlgt">From Web</div><div class="lk-dlgb"><div class="lk-f"><label for="${el.id}-u">URL</label><input id="${el.id}-u" value="${E(W.url)}" readonly></div><button class="lk-go gh" type="button" data-b="ok" style="margin:0 0 12px">OK</button><div class="lk-nav"></div></div>
    <div class="lk-row"><button class="lk-go" type="button" data-b="load">Load (Зареди)</button><button class="lk-go gh" type="button" data-b="ref">Refresh – на следващия ден</button></div>`;
  const {lf,out}=shell(el,W,W.h||"",right),nav=el.querySelector(".lk-nav");
  const vals=t=>t.rows.map((r,i)=>r.map((v,c)=>i&&NUM.test(v)&&t.vary?String(+(+v*(1+0.004*Math.sin(n*3+i*2+c))).toFixed(t.dec||4)):v));
  const draw=()=>{const t=W.tables[on];lf.innerHTML=`<div class="lk-np"><div class="t">${E(W.url)} – браузър</div><div style="padding:10px 12px;font-size:14px">${W.tables.map(t=>`<p style="margin:6px 0 4px;font-weight:700">${E(t.cap)}</p>`+grid(vals(t))).join("")}</div></div>`+
    (loaded&&t?`<div class="lk-sub">В листа на Excel (обновено: ден ${n+1})</div>`+grid(vals(t),{cls:(i,c,v)=>i&&n&&NUM.test(v)?"hl":""}):"")};
  el.querySelector('[data-b="ok"]').addEventListener("click",()=>{nav.innerHTML='<p style="margin:0;font-size:13.5px;font-weight:700;color:#4b5563">Navigator – таблиците на страницата:</p>'+W.tables.map((t,i)=>`<button type="button" data-i="${i}"><b>${E(t.name)}</b><small>${E(t.cap)}</small></button>`).join("");
    nav.querySelectorAll("button").forEach(b=>b.addEventListener("click",()=>{on=+b.dataset.i;nav.querySelectorAll("button").forEach(x=>x.classList.toggle("on",x===b));out.innerHTML=`<p>Избрана е <b>${E(W.tables[on].name)}</b> – ${E(W.tables[on].cap)}. Натиснете Load.</p>`}));
    out.innerHTML="<p>Excel намери таблиците на страницата. Изберете една.</p>"});
  el.querySelector('[data-b="load"]').addEventListener("click",()=>{if(on<0){out.innerHTML='<div class="lk-msg er">Първо OK и изберете таблица в Navigator.</div>';return}loaded=true;draw();out.innerHTML=`<div class="lk-msg ok">Таблицата е в листа.</div>`});
  el.querySelector('[data-b="ref"]').addEventListener("click",()=>{if(!loaded){out.innerHTML='<div class="lk-msg er">Първо заредете таблица (Load).</div>';return}n++;draw();out.innerHTML=`<div class="lk-msg ok">Refresh: Excel отвори страницата отново и взе новите стойности (жълто) – без копиране на ръка.</div>`});
  draw()}

/* ---------- Save As CSV ---------- */
function save(el,W){const id=el.id,a={sh:"0",f:"csv8",rg:"bg"};const fv=v=>a.rg==="bg"&&/^-?\d+\.\d+$/.test(v)?v.replace(".",","):v;
  const right=`<div class="lk-dlgt">File → Save As</div><div class="lk-dlgb">`+sel(id,"sh","Активен лист",W.sheets.map((s,i)=>[i,s.name]),0,"r")+
    sel(id,"f","Save as type (тип на файла)",[["csv8","CSV UTF-8 (Comma delimited) (*.csv)"],["txt","Text (Tab delimited) (*.txt)"]],"csv8","v")+
    sel(id,"rg","Регионални настройки на компютъра",[["bg","български – разделител на списъци „;“"],["en","английски (САЩ) – разделител „,“"]],"bg","i")+`</div><button class="lk-go" type="button">Save (Запиши)</button>`;
  const {lf,out}=shell(el,W,W.h||"",right);
  const draw=()=>{const s=W.sheets[+a.sh];lf.innerHTML=W.sheets.map((x,i)=>`<div class="lk-sub">Лист „${E(x.name)}“${i===+a.sh?" (активен)":""}</div>`+grid(x.rows.map(r=>r.map(c=>fv(Array.isArray(c)?c[0]:c))),{cls:(r,c,v)=>Array.isArray(x.rows[r][c])?"hl":""})).join("")+'<div class="lk-lg"><span><i style="background:#fef3c7"></i>клетка с формула</span></div>'};
  el.querySelectorAll("[data-a]").forEach(x=>x.addEventListener("change",()=>{a[x.dataset.a]=x.value;draw();out.innerHTML=""}));
  el.querySelector(".lk-p>.lk-go").addEventListener("click",()=>{const s=W.sheets[+a.sh],d=a.f==="txt"?"\t":a.rg==="bg"?";":",",ext=a.f==="txt"?".txt":".csv";
    const t=s.rows.map(r=>r.map(c=>{const v=fv(Array.isArray(c)?c[0]:String(c));return d!=="\t"&&v.includes(d)?`"${v}"`:v}).join(d)).join("\n"),fs=s.rows.flat().filter(Array.isArray);
    lf.innerHTML+=np(W.base+ext,t);
    out.innerHTML=`<div class="lk-msg er">Excel предупреждава: „Some features in your workbook might be lost if you save it as ${a.f==="txt"?"Text (Tab delimited)":"CSV UTF-8"}“ (някои неща ще се загубят).</div>`+
      steps([`Записва се само активният лист „${E(s.name)}“`+(W.sheets.length>1?` – ${W.sheets.filter((x,i)=>i!==+a.sh).map(x=>"„"+E(x.name)+"“").join(", ")} не влиза${W.sheets.length>2?"т":""} във файла.`:"."),
        fs.length?`Формулите се заменят със стойностите си: ${fs.map(c=>`<code>${E(c[1])}</code> → ${E(fv(c[0]))}`).join(", ")}.`:"Във файла има само стойности.",
        `Между стойностите стои <b>${d==="\t"?"табулация (⇥)":"„"+d+"“"}</b>`+(a.f==="txt"?".":a.rg==="bg"?" – при българските настройки запетаята е десетичен знак, затова Excel слага точка и запетая.":" – разделителят на списъци при английските настройки."),
        "Форматирането (удебеляване, цветове, ширина на колоните), диаграмите и картинките изчезват."])});
  draw()}

/* ---------- Кой инструмент? ---------- */
function pick(el,W){const T=W.tools;
  el.innerHTML=`<div class="lk-box ex one"><div><div class="lk-hd">${E(W.title||"Кой инструмент?")}<small class="e">Упражнение</small></div><p class="q" style="font-weight:700;color:#1e3a8a">${W.q||""}</p><div class="lk-pk">`+
    W.qs.map(([q],i)=>`<div data-i="${i}"><p>${i+1}. ${q}</p><div class="lk-row">${T.map((t,j)=>`<button type="button" data-j="${j}">${E(t)}</button>`).join("")}</div><div class="o"></div></div>`).join("")+"</div></div></div>";
  el.querySelectorAll(".lk-pk>div").forEach(d=>{const [,k,why]=W.qs[+d.dataset.i];d.querySelectorAll("button").forEach(b=>b.addEventListener("click",()=>{const j=+b.dataset.j;
    d.querySelectorAll("button").forEach(x=>x.className="");b.className=j===k?"ok":"no";
    d.querySelector(".o").innerHTML=j===k?`<div class="lk-msg ok">✔ Вярно! ${why}</div>`:`<div class="lk-msg no">✘ Не е вярно. Опитайте пак.</div>`}))})}

const K={csv,t2c,pq,web,save,pick},C=window.LKW||{};
for(const id in C){const el=document.getElementById(id);if(el&&K[C[id].k])K[C[id].k](el,C[id])}
})();
"""

def js():
    return "window.LKW=" + json.dumps(LKW, ensure_ascii=False) + ";\n" + JS
