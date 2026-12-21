META = dict(file="urok-10-ciklichni-algoritmi.html", cur=11, cls="s2",
 ttl="Урок 10: Циклични алгоритми",
 tag="Урок 10 · Програмиране и изкуствен интелект · 10 клас",
 title="Циклични алгоритми",
 desc="Алгоритми, при които група действия се повтаря: цикъл for с range(), брояч, цикъл while с условие за край и как да избегнем безкраен цикъл.",
 big="🧩", words=["Цикъл","for","while","range()","Брояч","Условие за край"],
 nav=[("ponyatia","Основни понятия"),("povtorenie","Повторение"),("broyach","Брояч"),("uslovie","Условие за край"),("sravnenie","for или while"),("zadachi","Практически задачи"),("obobshtenie","Обобщение"),("vaprosi","Въпроси и задачи")],
 prev=("urok-09-razkloneni-algoritmi.html","← Урок 9","Разклонени алгоритми"),
 next=("urok-11-danni-v-programa.html","Урок 11 →","Работа с данни в програма"))
MAIN = r'''
<section class="band" id="ponyatia">
  <div class="wrap">
    <h2>Основни понятия</h2>
    <table class="defs" style="margin-top:12px"><tr><th>Понятие</th><th>Значение</th></tr>
      <tr><td>Цикъл</td><td>Част от програмата, която повтаря едни и същи действия много пъти.</td></tr>
      <tr><td>Брояч</td><td>Променлива, която „брои“ повторенията.</td></tr>
      <tr><td>Условие за край</td><td>Проверката, която казва кога да спрем да повтаряме.</td></tr>
    </table>
  </div>
</section>

<section class="band alt" id="povtorenie">
  <div class="wrap">
    <h2>1. Повторение на действия</h2>
    <div class="grid2" style="margin-top:12px">
      <div><p>Често едно действие трябва да стане много пъти – да поздравим всеки ученик, да преброим оценките, да покажем надпис 5 пъти. Вместо да пишем един ред пет пъти, пишем го веднъж в <b>цикъл</b>.</p>
      <p>Алгоритъм с повтарящи се стъпки наричаме <b>цикличен</b>.</p>
      <pre class="pyc" data-title="Пет поздрава">for number in range(5):
    print("Здравей!")</pre>
      <p><code>range(5)</code> създава поредицата 0, 1, 2, 3, 4 – пет стойности, затова съобщението се извежда 5 пъти. Действията, които се повтарят, се пишат <b>с отстъп</b>.</p>
      <div class="py" data-title="Смени 5 на 3 и пусни пак" data-out="Здравей!
Здравей!
Здравей!
Здравей!
Здравей!">
for number in range(5):
    print("Здравей!")
</div></div>
      <div><h3>Блок-схема на цикъл</h3><div id="flLoop"></div></div>
    </div>
  </div>
</section>

<section class="band" id="broyach">
  <div class="wrap">
    <h2>2. Брояч</h2>
    <div class="grid2" style="margin-top:12px">
      <div><p><b>Броячът</b> е променлива, която при всяко повторение получава нова стойност. В цикъла <code>for</code> броячът се променя автоматично.</p>
      <pre class="pyc">for counter in range(1, 4):
    print(counter)</pre>
      <p><code>range(1, 4)</code> започва от <b>1</b> и спира <b>преди 4</b>, затова се извежда 1, 2, 3.</p>
      <table class="defs"><tr><th>Запис</th><th>Стойности</th></tr><tr><td><code>range(5)</code></td><td>0, 1, 2, 3, 4</td></tr><tr><td><code>range(1, 4)</code></td><td>1, 2, 3</td></tr><tr><td><code>range(1, 11)</code></td><td>1, 2, …, 10</td></tr><tr><td><code>range(2, 10, 2)</code></td><td>2, 4, 6, 8</td></tr></table></div>
      <div class="card"><h3>Конструктор на range()</h3><p class="note">Задай начало, край и стъпка – виж кои стойности ще получи броячът.</p>
        <div class="row lab"><label>начало<input type="number" id="rA" value="1"></label><label>край<input type="number" id="rB" value="4"></label><label>стъпка<input type="number" id="rS" value="1"></label></div>
        <p style="margin-top:10px"><code id="rC"></code></p><div class="race"><div class="nums" id="rN"></div></div><p class="note" id="rM"></p></div>
    </div>
  </div>
</section>

<section class="band alt" id="uslovie">
  <div class="wrap">
    <h2>3. Условие за край – цикъл while</h2>
    <div class="grid2" style="margin-top:12px">
      <div><p>Цикълът <code>while</code> (докато) повтаря действията, <b>докато условието е вярно</b>. Когато условието стане невярно, цикълът спира. Затова то се нарича <b>условие за край</b>.</p>
      <pre class="pyc" data-title="От 1 до 5">counter = 1
while counter &lt;= 5:
    print(counter)
    counter = counter + 1</pre>
      <p>Редът <code>counter = counter + 1</code> е много важен: той променя брояча, така че условието някога да стане невярно.</p>
      <div class="note-box"><b>Безкраен цикъл.</b> Ако забравим да променим брояча, условието <code>counter &lt;= 5</code> винаги ще е вярно и програмата ще повтаря действията безкрайно.</div></div>
      <div id="trWhile"></div>
    </div>
    <div class="card" style="margin-top:16px"><h3>Симулатор: спира ли цикълът?</h3><p class="note">Избери как се променя броячът и пусни цикъла <code>while counter &lt;= 5</code>.</p>
      <div class="row" id="infB" style="margin:8px 0"></div>
      <div class="cons"><div class="ch">Изход</div><pre id="infO"></pre></div><div class="lamp" id="infL">Избери вариант</div></div>
  </div>
</section>

<section class="band" id="sravnenie">
  <div class="wrap">
    <h2>4. for или while?</h2>
    <table class="defs" style="margin-top:12px"><tr><th></th><th>for</th><th>while</th></tr>
      <tr><td>Кога се използва</td><td>Когато броят на повторенията е известен предварително.</td><td>Когато повторението зависи от условие и не знаем колко пъти ще се изпълни.</td></tr>
      <tr><td>Брояч</td><td>Променя се автоматично.</td><td>Трябва да се промени в тялото на цикъла.</td></tr>
      <tr><td>Пример</td><td><code>for i in range(5):</code></td><td><code>while counter &lt;= 5:</code></td></tr>
    </table>
    <h3 style="margin-top:18px">Кой цикъл е по-подходящ?</h3><div id="clsLoop"></div>
  </div>
</section>

<section class="band alt" id="zadachi">
  <div class="wrap">
    <h2>Практически задачи</h2>
    <div class="task"><div class="num">1</div><div class="b"><h3>Какво ще се изведе?</h3><pre class="pyc">for counter in range(1, 4):
    print("Повторение", counter)</pre><button class="btn ghost tg" type="button" aria-expanded="false">Покажи отговора</button><div class="ans" hidden><pre>Повторение 1
Повторение 2
Повторение 3</pre><p>Броячът получава стойностите 1, 2 и 3; 4 не се включва.</p></div></div></div>
    <div class="task"><div class="num">2</div><div class="b"><h3>Проследете цикъла</h3><pre class="pyc">number = 2
while number &lt;= 8:
    print(number)
    number += 2</pre><p>Какво ще изведе програмата? (<code>number += 2</code> е кратък запис на <code>number = number + 2</code>.)</p><button class="btn ghost tg" type="button" aria-expanded="false">Покажи отговора</button><div class="ans" hidden><p><b>2, 4, 6, 8</b> – всяко на нов ред. Когато <code>number</code> стане 10, условието 10 ≤ 8 е невярно и цикълът спира.</p><div id="trEven"></div></div></div></div>
    <div class="task"><div class="num">3</div><div class="b"><h3>Открийте грешката</h3><pre class="pyc">counter = 1
while counter &lt;= 5:
    print(counter)</pre><button class="btn ghost tg" type="button" aria-expanded="false">Покажи отговора</button><div class="ans" hidden><p>Броячът не се променя, затова <code>counter</code> винаги е 1, условието винаги е вярно и цикълът е <b>безкраен</b> – програмата извежда 1 отново и отново. Поправка: след <code>print</code> се добавя ред <code>counter = counter + 1</code> (с отстъп).</p></div></div></div>
  </div>
</section>

<section class="band" id="obobshtenie">
  <div class="wrap">
    <div class="remember"><h3>Обобщение</h3><ul>
      <li>Цикълът спестява писане – едни и същи стъпки се повтарят.</li>
      <li>Цикълът <code>for</code> с <code>range()</code> се използва, когато броят на повторенията е известен.</li>
      <li>Броячът отчита повторенията; <code>range(1, 4)</code> дава 1, 2, 3.</li>
      <li>Цикълът <code>while</code> повтаря действията, докато условието е вярно.</li>
      <li>Ако условието за край никога не стане невярно, се получава безкраен цикъл.</li>
    </ul></div>
  </div>
</section>

<section class="band alt" id="vaprosi">
  <div class="wrap">
    <h2>Въпроси и задачи</h2>
    <ol class="qs" style="margin-top:12px">
      <li>Кога ни трябва цикличен алгоритъм?<details><summary>Покажи отговора</summary><p>Алгоритъм, при който група действия се изпълнява многократно.</p></details></li>
      <li>За какво служи броячът?<details><summary>Покажи отговора</summary><p>Променлива, която „брои“ повторенията.</p></details></li>
      <li>Кои стойности дава range(1, 6)?<details><summary>Покажи отговора</summary><p>1, 2, 3, 4, 5 – крайната стойност 6 не се включва.</p></details></li>
      <li>Кога избираме for и кога while?<details><summary>Покажи отговора</summary><p><code>for</code> се използва при известен брой повторения и броячът се променя автоматично. <code>while</code> повтаря, докато условието е вярно, и броячът трябва да се променя в тялото на цикъла.</p></details></li>
      <li>Как се получава безкраен цикъл и как да го избегнем?<details><summary>Покажи отговора</summary><p>Цикъл, чието условие за край никога не става невярно. Избягва се, като стойността в условието се променя при всяко повторение (например <code>counter = counter + 1</code>).</p></details></li>
    </ol>
  </div>
</section>
'''
JS = r'''
IT.flow("flLoop",{vb:"0 0 560 520",title:"Цикъл с брояч",
 nodes:{st:[280,40,'o','Начало'],i:[280,120,'r','брояч ← 1'],if:[280,225,'d','брояч ≤ n ?'],o:[280,345,'p','Изведи брояч'],inc:[280,430,'r','брояч ← брояч + 1',230],en:[480,345,'o','Край',110]},
 arrows:["M280 64v30","M280 144v27","M280 275v46","M280 369v37","M165 430H60V225h118","M380 225h100v96"],
 labels:[[290,305,'да','#15803d'],[392,215,'не','#b91c1c']],
 inputs:[["n","n (до 8)",3]],
 build:({n})=>{n=Math.max(0,Math.min(8,Math.trunc(n)));const s=[["st","Начало."],["i","Броячът започва от 1.",{"брояч":1}]];
  for(let c=1;c<=n;c++){s.push(["if",`${c} ≤ ${n}? True – повтаряме.`,{"брояч":c}]);s.push(["o","Извеждаме брояча.",{},String(c)]);s.push(["inc",`Броячът става ${c+1}.`,{"брояч":c+1}])}
  s.push(["if",`${n+1} ≤ ${n}? False – цикълът спира.`]);s.push(["en",`Край. Тялото на цикъла се изпълни ${n} пъти.`]);return s}});
(()=>{const $=i=>document.getElementById(i);const draw=()=>{const a=Math.trunc(+$('rA').value||0),b=Math.trunc(+$('rB').value||0),st=Math.trunc(+$('rS').value||0);
  $('rC').textContent=st==1?`range(${a}, ${b})`:`range(${a}, ${b}, ${st})`;
  if(st==0){$('rN').innerHTML='';$('rM').textContent='Стъпката не може да е 0 – Python ще покаже грешка.';return}
  const v=[];for(let x=a;st>0?x<b:x>b;x+=st){v.push(x);if(v.length>30)break}
  $('rN').innerHTML=v.slice(0,30).map(x=>`<span class="m">${x}</span>`).join('')+`<span class="b">${b}</span>`;
  $('rM').textContent=v.length?`Броячът ще получи ${v.length>30?'над 30':v.length} стойности. Жълтото ${b} е краят – той не се включва.`:'Няма нито една стойност – цикълът няма да се изпълни.'};
 ['rA','rB','rS'].forEach(i=>$(i).oninput=draw);draw()})();
IT.trace("trWhile",{title:"Проследи while",code:["counter = 1","while counter <= 5:","    print(counter)","    counter = counter + 1"],steps:(()=>{const s=[{l:1,v:{counter:1}}];for(let c=1;c<=5;c++){s.push({l:2,v:{counter:c,"условие":"True"},t:`${c} <= 5 – вярно`});s.push({l:3,v:{counter:c},o:String(c)});s.push({l:4,v:{counter:c+1}})}s.push({l:2,v:{counter:6,"условие":"False"},t:"6 <= 5 – невярно, цикълът спира"});return s})()});
(()=>{const $=i=>document.getElementById(i);const V=[["counter = counter + 1",1],["counter = counter + 2",2],["без промяна на брояча",0],["counter = counter - 1",-1]];
 $('infB').innerHTML=V.map((v,i)=>`<button type="button" class="btn ghost" data-i="${i}">${IT.esc(v[0])}</button>`).join('');
 $('infB').querySelectorAll('button').forEach(b=>b.onclick=()=>{$('infB').querySelectorAll('button').forEach(x=>x.className='btn ghost');b.className='btn';
  const d=V[+b.dataset.i][1];let c=1,o=[],n=0;while(c<=5&&n<12){o.push(c);c+=d;n++}
  const inf=c<=5;$('infO').textContent=o.join('\n')+(inf?'\n…':'');const l=$('infL');l.className='lamp '+(inf?'bad':'ok');
  l.textContent=inf?`Безкраен цикъл: counter е ${d==0?'винаги 1':'все по-малко'} и условието counter <= 5 никога не става невярно. (Показани са първите 12 повторения.)`:`Цикълът спира: counter стана ${c}, а ${c} <= 5 е невярно. Повторения: ${n}.`})})();
IT.classify("clsLoop",{cats:["for","while"],items:[
 ["Изведи числата от 1 до 100.",0,"Броят е известен."],["Покажи „Здравей!“ 10 пъти.",0,""],["Изведи таблицата за умножение по 7.",0,"10 реда – известен брой."],
 ["Питай за парола, докато не бъде въведена вярната.",1,"Не знаем колко опита ще са нужни."],["Въвеждай числа, докато потребителят не въведе 0.",1,"Зависи от условие."],["Удвоявай сумата, докато надмине 1000.",1,""]]});
IT.trace("trEven",{title:"Проследяване",code:["number = 2","while number <= 8:","    print(number)","    number += 2"],steps:(()=>{const s=[{l:1,v:{number:2}}];for(let c=2;c<=8;c+=2){s.push({l:2,v:{number:c},t:`${c} <= 8 – вярно`});s.push({l:3,v:{number:c},o:String(c)});s.push({l:4,v:{number:c+2}})}s.push({l:2,v:{number:10},t:"10 <= 8 – невярно, край"});return s})()});
'''
QUIZ = [
 ["Какво е цикъл?",["Конструкция за многократно изпълнение на група действия","Проверка на условие","Вид променлива","Функция за въвеждане"],0,""],
 ["Колко пъти ще се изведе „Здравей!“: for number in range(5): print(\"Здравей!\")",["4","5","6","Безкрайно"],1,""],
 ["Кои стойности дава range(1, 4)?",["1, 2, 3, 4","0, 1, 2, 3","1, 2, 3","2, 3, 4"],2,"Крайната стойност не се включва."],
 ["Какво е брояч?",["Променлива, която отчита броя на повторенията","Условие за край","Вид грешка","Команда за извеждане"],0,""],
 ["Докога се изпълнява цикълът while?",["Точно 10 пъти","Докато условието е вярно","Докато условието е невярно","Само веднъж"],1,""],
 ["Какво ще изведе: number = 2; while number <= 8: print(number); number += 2",["2 4 6 8","2 4 6 8 10","2 4 6","0 2 4 6 8"],0,""],
 ["Защо цикълът counter = 1; while counter <= 5: print(counter) е безкраен?",["Липсва print","Броячът не се променя","Условието е грешно написано","range е грешен"],1,""],
 ["Кой цикъл е подходящ, когато броят на повторенията е известен?",["for","while","if","else"],0,""],
 ["Кой цикъл е подходящ за „питай за парола, докато не е вярна“?",["for с range(3)","while","if","print"],1,""],
 ["Какво означава number += 2?",["number = 2","number = number + 2","number == 2","number = number * 2"],1,""]]
