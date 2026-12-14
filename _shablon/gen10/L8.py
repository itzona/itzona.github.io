META = dict(file="urok-08-lineyni-algoritmi.html", cur=9, cls="s2",
 ttl="Урок 8: Линейни алгоритми",
 tag="Урок 8 · Програмиране и изкуствен интелект · 10 клас",
 title="Линейни алгоритми",
 desc="Алгоритми, при които действията се изпълняват едно след друго: входни данни, обработка и изход, въвеждане с input() и извеждане с print(), променливи и първата програма за лице на правоъгълник.",
 big="🧩", words=["Вход","Обработка","Изход","input()","print()","Променлива"],
 nav=[("ponyatia","Основни понятия"),("lineen","Линеен алгоритъм"),("vhod","Вход и изход"),("primer","Програма: лице"),("promenlivi","Променливи"),("zadachi","Практически задачи"),("obobshtenie","Обобщение"),("vaprosi","Въпроси и задачи")],
 prev=("urok-07-predstavyane-na-algoritmi.html","← Урок 7","Представяне на алгоритми"),
 next=("urok-09-razkloneni-algoritmi.html","Урок 9 →","Разклонени алгоритми"))
MAIN = r'''
<section class="band" id="ponyatia">
  <div class="wrap">
    <h2>Основни понятия</h2>
    <table class="defs" style="margin-top:12px"><tr><th>Понятие</th><th>Значение</th></tr>
      <tr><td>Линеен алгоритъм</td><td>Стъпките вървят една след друга, всяка точно веднъж – без избор и без повторение.</td></tr>
      <tr><td>Входни данни</td><td>Това, което програмата получава – например числото, написано от потребителя.</td></tr>
      <tr><td>Изходни данни</td><td>Това, което програмата показва накрая.</td></tr>
      <tr><td>Променлива</td><td>„Кутийка“ с име в паметта, в която програмата държи стойност.</td></tr>
    </table>
  </div>
</section>

<section class="band alt" id="lineen">
  <div class="wrap">
    <h2>1. Какво е линеен алгоритъм?</h2>
    <div class="grid2" style="margin-top:12px">
      <div><p><b>Линейният алгоритъм</b> е най-простият: стъпките вървят отгоре надолу, всяка се изпълнява веднъж. Няма разклонения и няма повторения.</p>
      <p>Повечето прости програми следват схемата:</p>
      <div class="flow"><div class="fs"><b>Вход</b><span>получаваме данни</span></div><div class="fa">→</div><div class="fs"><b>Обработка</b><span>изчисляваме</span></div><div class="fa">→</div><div class="fs"><b>Изход</b><span>показваме резултата</span></div></div>
      <div class="card"><h3>Примери от ежедневието</h3><ul><li>Пресмятане на цената на няколко еднакви продукта.</li><li>Превръщане на сантиметри в метри.</li><li>Изчисляване на лицето на правоъгълник.</li></ul></div></div>
      <div><h3>Изпълни блок-схемата</h3><div id="flLin"></div></div>
    </div>
  </div>
</section>

<section class="band" id="vhod">
  <div class="wrap">
    <h2>2. Вход и изход на данни</h2>
    <p>За да работи с данни, програмата трябва да може да ги получава и да показва резултата.</p>
    <div class="grid2" style="margin-top:12px">
      <div class="card"><h3>input() – въвеждане</h3><p>Функцията <code>input()</code> изчаква потребителят да въведе текст от клавиатурата и го връща на програмата. Текстът в скобите е подсказка, която се показва на екрана.</p>
      <pre class="pyc">name = input("Въведете име: ")</pre></div>
      <div class="card"><h3>print() – извеждане</h3><p>Функцията <code>print()</code> показва на екрана текст, числа или стойности на променливи. Отделните части се разделят със запетая – тогава между тях се поставя интервал.</p>
      <pre class="pyc">print("Здравей,", name)</pre></div>
    </div>
    <div class="py" data-title="Опитай – ще се появи прозорче за името" data-out="Въведете име: Мария
Здравей, Мария">
name = input("Въведете име: ")
print("Здравей,", name)
</div>
    <div class="note-box" style="margin-top:12px"><b>Важно:</b> <code>input()</code> винаги връща <b>текст</b>. Ако ще смятаме с въведеното, го превръщаме в число: <code>int(input())</code> за цели числа и <code>float(input())</code> за дробни.</div>
  </div>
</section>

<section class="band alt" id="primer">
  <div class="wrap">
    <h2>3. Програма за лице на правоъгълник</h2>
    <div class="grid2" style="margin-top:12px">
      <div><p>Програмата получава дължината и ширината, изчислява лицето и го извежда. Всеки ред се изпълнява точно веднъж, отгоре надолу.</p>
      <pre class="pyc" data-title="Лице на правоъгълник">length = int(input("Дължина: "))
width = int(input("Ширина: "))
area = length * width
print("Лице =", area)</pre>
      <table class="defs"><tr><th>Етап</th><th>Какво става</th></tr><tr><td>Вход</td><td>5 и 4</td></tr><tr><td>Обработка</td><td>5 × 4</td></tr><tr><td>Резултат</td><td>20</td></tr><tr><td>Изход</td><td>Лице = 20</td></tr></table></div>
      <div id="trArea"></div>
    </div>
    <div class="py" data-title="Пусни програмата с твои числа" data-out="Дължина: 5
Ширина: 4
Лице = 20">
length = int(input("Дължина: "))
width = int(input("Ширина: "))
area = length * width
print("Лице =", area)
</div>
  </div>
</section>

<section class="band" id="promenlivi">
  <div class="wrap">
    <h2>4. Променливи – кутийки с имена</h2>
    <div class="grid2" style="margin-top:12px">
      <div><p><b>Променливата</b> е име, под което програмата запомня стойност. Записът <code>a = 8</code> означава „сложи 8 в кутийката с име a“. Знакът <code>=</code> тук не е „равно“, а <b>присвояване</b>.</p>
      <p>Когато в променлива се запише нова стойност, старата изчезва.</p>
      <div class="tip">Имената на променливите се пишат на латиница, без интервали, и е добре да подсказват какво съхраняват: <code>price</code>, <code>width</code>, <code>name</code>.</div></div>
      <div class="card"><h3>Симулатор: кутийките в паметта</h3>
        <div class="row lab"><label>Цена на тетрадка (лв.)<input type="number" id="pP" value="2.5" step="0.1"></label><label>Брой<input type="number" id="pQ" value="4"></label></div>
        <div class="stepper" id="mem" style="margin-top:10px"></div>
        <div class="row" style="margin-top:8px"><button type="button" class="btn" id="memN">Стъпка ▶</button><button type="button" class="btn ghost" id="memR">↺ Отначало</button></div>
        <div class="cons"><div class="ch">Изход</div><pre id="memO"></pre></div></div>
    </div>
  </div>
</section>

<section class="band alt" id="zadachi">
  <div class="wrap">
    <h2>Практически задачи</h2>
    <div class="task"><div class="num">1</div><div class="b"><h3>Подредете етапите</h3><p>Подредете етапите на линеен алгоритъм.</p><div id="ordLin"></div></div></div>
    <div class="task"><div class="num">2</div><div class="b"><h3>Проследете програмата</h3><pre class="pyc">a = 8
b = 5
result = a + b
print(result)</pre><p>Какво ще изведе програмата?</p><button class="btn ghost tg" type="button" aria-expanded="false">Покажи отговора</button><div class="ans" hidden><p><b>13</b>. В <code>a</code> се записва 8, в <code>b</code> – 5, в <code>result</code> – 8 + 5 = 13, след което <code>print</code> показва 13.</p><div id="trAb"></div></div></div></div>
    <div class="task"><div class="num">3</div><div class="b"><h3>Входни и изходни данни</h3><p>В програмата за лице на правоъгълник определете кои са входните и кои – изходните данни.</p><div id="clsIO"></div></div></div>
  </div>
</section>

<section class="band" id="obobshtenie">
  <div class="wrap">
    <div class="remember"><h3>Обобщение</h3><ul>
      <li>В линейния алгоритъм няма избор и повторение – стъпките са една след друга.</li>
      <li>Схемата е винаги една и съща: вход → обработка → изход.</li>
      <li><code>input()</code> въвежда данни, а <code>print()</code> извежда резултат.</li>
      <li><code>input()</code> връща текст – за изчисления се използват <code>int()</code> и <code>float()</code>.</li>
      <li>В променливите програмата пази данните, с които смята.</li>
    </ul></div>
  </div>
</section>

<section class="band alt" id="vaprosi">
  <div class="wrap">
    <h2>Въпроси и задачи</h2>
    <ol class="qs" style="margin-top:12px">
      <li>Кога един алгоритъм е линеен?<details><summary>Покажи отговора</summary><p>Алгоритъм, при който действията се изпълняват последователно, без условия и без повторения.</p></details></li>
      <li>Дайте пример за входни и изходни данни в програма.<details><summary>Покажи отговора</summary><p>Входните данни програмата получава (например от клавиатурата), а изходните са резултатът, който тя показва.</p></details></li>
      <li>Коя функция „пита“ потребителя и коя му „отговаря“?<details><summary>Покажи отговора</summary><p><code>input()</code> въвежда данни от потребителя, а <code>print()</code> показва текст и стойности на екрана.</p></details></li>
      <li>Обяснете със свои думи какво е променлива.<details><summary>Покажи отговора</summary><p>Именувано място в паметта, в което програмата съхранява стойност.</p></details></li>
      <li>Измислете задача, която се решава с линеен алгоритъм.<details><summary>Покажи отговора</summary><p>Например: цена на няколко еднакви продукта; превръщане на километри в метри; обиколка на квадрат; средно аритметично на три числа.</p></details></li>
    </ol>
  </div>
</section>
'''
JS = r'''
IT.flow("flLin",{vb:"0 0 520 480",title:"Лице на правоъгълник",
 nodes:{st:[260,40,'o','Начало'],a:[260,120,'p','Въведи дължина',200],b:[260,200,'p','Въведи ширина',200],c:[260,280,'r','Лице ← дължина × ширина',270],o:[260,360,'p','Изведи лице',200],en:[260,440,'o','Край']},
 arrows:["M260 64v30","M260 144v30","M260 224v30","M260 304v30","M260 384v30"],
 inputs:[["d","Дължина",5],["w","Ширина",4]],
 build:({d,w})=>[["st","Начало."],["a",`Въвеждаме дължина = ${d}.`,{"дължина":d}],["b",`Въвеждаме ширина = ${w}.`,{"ширина":w}],["c",`Изчисляваме: ${d} × ${w} = ${d*w}.`,{"Лице":d*w}],["o","Извеждаме резултата.",{},`Лице = ${d*w}`],["en","Край. Всяка фигура се изпълни точно веднъж – алгоритъмът е линеен."]]});
IT.trace("trArea",{title:"Проследи програмата",code:['length = int(input("Дължина: "))','width = int(input("Ширина: "))','area = length * width','print("Лице =", area)'],steps:[
 {l:1,v:{length:5},o:"Дължина: 5",t:"вход – въвеждаме 5"},{l:2,v:{length:5,width:4},o:"Ширина: 4",t:"вход – въвеждаме 4"},
 {l:3,v:{length:5,width:4,area:20},t:"обработка – 5 * 4 = 20"},{l:4,v:{length:5,width:4,area:20},o:"Лице = 20",t:"изход"}]});
(()=>{const $=i=>document.getElementById(i);let k=-1;
 const L=['price = float(input())','quantity = int(input())','total = price * quantity','print("Сума:", total)'];
 const draw=()=>{const p=+$('pP').value||0,q=Math.trunc(+$('pQ').value||0),t0=Math.round(p*q*100)/100,t=Number.isInteger(t0)?t0+'.0':t0;
  const box=(n,v,i)=>i<=k?`<span class="note">→ кутийка <b>${n}</b> = ${v}</span>`:'';
  const det=[box('price',p,0),box('quantity',q,1),box('total',`${p} * ${q} = ${t}`,2),k>=3?'<span class="note">→ на екрана</span>':''];
  $('mem').innerHTML=L.map((l,i)=>`<div class="stp ${i==k?'on':i<k?'done':''}"><b class="n">${i+1}</b><span><code>${IT.esc(l)}</code> ${det[i]}</span></div>`).join('');
  $('memO').textContent=k>=3?`Сума: ${t}`:'';$('memN').disabled=k>=3};
 $('memN').onclick=()=>{k++;draw()};$('memR').onclick=()=>{k=-1;draw()};['pP','pQ'].forEach(i=>$(i).oninput=()=>{k=-1;draw()});draw()})();
IT.order("ordLin",{items:["Начало","Вход","Изчисление","Изход","Край"],ok:"Линейният алгоритъм минава през всеки етап точно веднъж."});
IT.trace("trAb",{title:"Проследяване",code:["a = 8","b = 5","result = a + b","print(result)"],steps:[{l:1,v:{a:8}},{l:2,v:{a:8,b:5}},{l:3,v:{a:8,b:5,result:13},t:"8 + 5 = 13"},{l:4,v:{a:8,b:5,result:13},o:"13"}]});
IT.classify("clsIO",{cats:["Входни данни","Обработка","Изходни данни"],items:[["Дължината (5)",0,""],["Ширината (4)",0,""],["Умножаване: length * width",1,""],["Лицето – „Лице = 20“ на екрана",2,""]]});
'''
QUIZ = [
 ["Кое е вярно за линейния алгоритъм?",["Действията се изпълняват едно след друго","Има проверка на условие","Действията се повтарят","Изпълнява се само част от стъпките"],0,""],
 ["Коя функция въвежда данни от клавиатурата?",["print()","input()","int()","len()"],1,""],
 ["Коя функция показва резултат на екрана?",["input()","show()","print()","float()"],2,""],
 ["Какъв тип данни връща input()?",["Цяло число","Дробно число","Текст","Логическа стойност"],2,"Затова за изчисления използваме int() или float()."],
 ["Какво ще изведе програмата: a = 8, b = 5, result = a + b, print(result)?",["85","13","a + b","3"],1,""],
 ["Обяснете със свои думи какво е променлива.",["Именувано място в паметта, в което се съхранява стойност","Вид цикъл","Функция за извеждане","Грешка в програмата"],0,""],
 ["Какво означава знакът = в length = 5?",["Сравнение","Присвояване на стойност","Край на програмата","Умножение"],1,""],
 ["Коя е правилната последователност?",["Изход → Обработка → Вход","Вход → Обработка → Изход","Обработка → Вход → Изход","Вход → Изход → Обработка"],1,""],
 ["Кое е изходни данни в програмата за лице на правоъгълник?",["Дължината","Ширината","Лицето, показано на екрана","Функцията input()"],2,""],
 ["Какво ще изведе print(\"Здравей,\", \"Иван\")?",["Здравей,Иван","Здравей, Иван","\"Здравей,\" \"Иван\"","Грешка"],1,"Запетаята в print поставя интервал между частите."]]
