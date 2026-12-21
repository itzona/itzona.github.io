/* Уроци 7–10 „Векторна графика“: общи помощници.
   Зарежда се след ../../interaktivni/ip-urok.js (той рисува теста от QUIZ). */
(function(){
const $$=s=>[...document.querySelectorAll(s)];
/* „Покажи отговора“ в задачите */
document.addEventListener("click",e=>{const b=e.target.closest(".task .tg");if(!b)return;const a=b.nextElementSibling;a.hidden=!a.hidden;b.textContent=a.hidden?"Покажи отговора":"Скрий отговора";b.setAttribute("aria-expanded",!a.hidden)});
/* бутони „+“ */
document.addEventListener("click",e=>{const b=e.target.closest(".plus");if(!b)return;const x=b.nextElementSibling;x.hidden=!x.hidden;b.setAttribute("aria-expanded",!x.hidden)});
/* „Покажи образец“ */
$$(".vk-show").forEach(b=>b.addEventListener("click",()=>{const x=b.nextElementSibling;x.hidden=!x.hidden;b.textContent=x.hidden?(b.dataset.t||"Покажи образец"):"Скрий";b.setAttribute("aria-expanded",!x.hidden)}));
/* самопроверка – помни се на устройството */
$$(".vk-check label").forEach(l=>{const i=l.querySelector("input");if(!i||l.querySelector("span"))return;const s=document.createElement("span");while(i.nextSibling)s.appendChild(i.nextSibling);l.appendChild(s)});
$$(".vk-check").forEach(box=>{const k=box.dataset.k,cb=[...box.querySelectorAll("input")],out=box.querySelector(".vk-score");
  let saved=[];try{saved=JSON.parse(localStorage.getItem(k)||"[]")}catch(e){}
  cb.forEach((c,i)=>c.checked=!!saved[i]);
  const upd=()=>{const n=cb.filter(c=>c.checked).length;if(out)out.textContent=n==cb.length?`Всичко е изпълнено (${n} от ${n}) – браво!`:`Изпълнени: ${n} от ${cb.length}`;try{localStorage.setItem(k,JSON.stringify(cb.map(c=>c.checked)))}catch(e){}};
  cb.forEach(c=>c.addEventListener("change",upd));upd()});
/* тест: верен или грешен отговор и обяснение веднага след избора */
const form=document.getElementById("quiz"),sc=document.getElementById("score");
if(form&&typeof QUIZ!="undefined"){
  const upd=()=>{const n=form.querySelectorAll(".qz.answered").length,ok=form.querySelectorAll(".qz.right").length;
    sc.textContent=n?`Верни: ${ok} от ${n} отговорени (общо ${QUIZ.length})`:""};
  form.addEventListener("change",e=>{const inp=e.target;if(inp.type!=="radio")return;
    const i=+inp.name.slice(1),q=QUIZ[i],box=inp.closest(".qz"),j=+inp.value,ok=j===q[2];
    box.querySelectorAll("input").forEach(x=>x.disabled=true);
    document.getElementById(`l${i}_${q[2]}`).classList.add("ok");if(!ok)document.getElementById(`l${i}_${j}`).classList.add("bad");
    const v=document.createElement("p");v.className="verdict "+(ok?"yes":"no");
    v.innerHTML=ok?"✔ Вярно!":`✘ Грешно. Верният отговор е: <b>${q[1][q[2]]}</b>`;
    box.querySelector(".why").before(v);box.classList.add("answered");if(ok)box.classList.add("right");upd()});
  const ag=document.getElementById("again");if(ag)ag.addEventListener("click",()=>{sc.textContent=""});
}
})();
/* Общи функции за демонстрациите */
const VK={
  /* точка от събитие в координатите на SVG */
  pt(svg,e){const p=svg.createSVGPoint();p.x=e.clientX;p.y=e.clientY;return p.matrixTransform(svg.getScreenCTM().inverse())},
  /* влачене: el – елемент, на който се хваща; move(x,y) */
  drag(svg,el,move,start,end){el.addEventListener("pointerdown",e=>{e.preventDefault();el.setPointerCapture(e.pointerId);const p0=VK.pt(svg,e);if(start)start(p0);
    const mv=ev=>{const p=VK.pt(svg,ev);move(p.x,p.y,p0)};const up=()=>{el.removeEventListener("pointermove",mv);el.removeEventListener("pointerup",up);el.removeEventListener("pointercancel",up);if(end)end()};
    el.addEventListener("pointermove",mv);el.addEventListener("pointerup",up);el.addEventListener("pointercancel",up)})},
  /* бутони с data-v в група; fn(стойност) */
  btns(box,fn,first){const bs=[...box.querySelectorAll("button[data-v]")];const set=v=>{bs.forEach(b=>b.classList.toggle("on",b.dataset.v==v));fn(v)};
    box.addEventListener("click",e=>{const b=e.target.closest("button[data-v]");if(b&&!b.disabled)set(b.dataset.v)});if(first!=null)set(first);return set},
  /* файл за изтегляне, нарисуван в браузъра */
  file(img,a,canvas,type,q){const u=canvas.toDataURL(type||"image/png",q);img.src=u;a.href=u}
};
