META = dict(file="urok-09-razkloneni-algoritmi.html", cur=10, cls="s2",
 ttl="Урок 9: Разклонени алгоритми",
 tag="Урок 9 · Програмиране и изкуствен интелект · 10 клас",
 title="Разклонени алгоритми",
 desc="Алгоритми, при които следващото действие зависи от условие: условия със стойност True или False, разклонение с if и if…else, сравнения и примери с възраст, оценка и парола.",
 big="🧩", words=["Условие","True","False","if","else","Разклонение"],
 nav=[("ponyatia","Основни понятия"),("razkl","Разклонен алгоритъм"),("uslovie","Условие"),("ifelse","if…else"),("primer","Практически пример"),("zadachi","Практически задачи"),("obobshtenie","Обобщение"),("vaprosi","Въпроси и задачи")],
 prev=("urok-08-lineyni-algoritmi.html","← Урок 8","Линейни алгоритми"),
 next=("urok-10-ciklichni-algoritmi.html","Урок 10 →","Циклични алгоритми"))
MAIN = r'''
<section class="band" id="ponyatia">
  <div class="wrap">
    <h2>Основни понятия</h2>
    <table class="defs" style="margin-top:12px"><tr><th>Понятие</th><th>Значение</th></tr>
      <tr><td>Разклонен алгоритъм</td><td>Алгоритъм с избор: кои стъпки ще се изпълнят, зависи от отговора на въпрос.</td></tr>
      <tr><td>Условие</td><td>Въпрос, на който програмата отговаря с „да“ (<code>True</code>) или „не“ (<code>False</code>).</td></tr>
      <tr><td>Разклонение</td><td>Точката, в която пътят се разделя и програмата тръгва само по единия клон.</td></tr>
    </table>
  </div>
</section>

<section class="band alt" id="razkl">
  <div class="wrap">
    <h2>1. Какво е разклонен алгоритъм?</h2>
    <div class="grid2" style="margin-top:12px">
      <div><p>Всеки ден решаваме според обстоятелствата: <i>вали ли – вземам чадър</i>; <i>зелено ли е – пресичам, ако не – чакам</i>.</p>
      <p>И програмите избират. <b>Разклоненият алгоритъм</b> проверява условие и според отговора тръгва по един или по друг път – затова при различни входни данни може да се изпълнят различни стъпки.</p>
      <div class="vs"><div class="side g"><b>Линеен алгоритъм</b><span>всички стъпки, винаги в един и същ ред</span></div><div class="neq">≠</div><div class="side b"><b>Разклонен алгоритъм</b><span>избор на път според условие</span></div></div></div>
      <div><h3>Кой алгоритъм е разклонен?</h3><div id="clsKind"></div></div>
    </div>
  </div>
</section>

<section class="band" id="uslovie">
  <div class="wrap">
    <h2>2. Условие</h2>
    <p><b>Условието</b> е въпрос с отговор „да“ или „не“ – в Python <b>True</b> или <b>False</b>. Пишем го със знаци за сравнение:</p>
    <table class="defs" style="margin-top:12px"><tr><th>Оператор</th><th>Значение</th><th>Пример</th><th>Резултат</th></tr>
      <tr><td><code>&gt;</code></td><td>по-голямо</td><td><code>28 &gt; 25</code></td><td>True</td></tr>
      <tr><td><code>&lt;</code></td><td>по-малко</td><td><code>3 &lt; 2</code></td><td>False</td></tr>
      <tr><td><code>&gt;=</code></td><td>по-голямо или равно</td><td><code>18 &gt;= 18</code></td><td>True</td></tr>
      <tr><td><code>&lt;=</code></td><td>по-малко или равно</td><td><code>7 &lt;= 5</code></td><td>False</td></tr>
      <tr><td><code>==</code></td><td>равно</td><td><code>5 == 5</code></td><td>True</td></tr>
      <tr><td><code>!=</code></td><td>различно</td><td><code>5 != 5</code></td><td>False</td></tr>
    </table>
    <div class="note-box" style="margin-top:12px">Внимание: <code>=</code> записва стойност в променлива, а <code>==</code> проверява дали две стойности са равни.</div>
    <div class="grid2" style="margin-top:16px">
      <div><p>С командата <code>if</code> (ако) програмата изпълнява действие само когато условието е вярно. Действията, които зависят от условието, се пишат <b>с отстъп</b> (4 интервала) след двоеточието.</p>
      <div class="py" data-title="Пробвай с 20 и с 30" data-out="Топло е.">
temperature = 28
if temperature &gt; 25:
    print("Топло е.")
</div></div>
      <div class="card"><h3>Вярно или невярно?</h3><p class="note">Промени числото и виж стойността на всяко условие.</p>
        <div class="row lab"><label>x =<input type="number" id="cx" value="7"></label></div>
        <div id="condT" style="margin-top:10px"></div></div>
    </div>
  </div>
</section>

<section class="band alt" id="ifelse">
  <div class="wrap">
    <h2>3. Разклонение if…else</h2>
    <div class="grid2" style="margin-top:12px">
      <div><p>Често има две възможности: ако условието е вярно, се изпълнява едно действие, а ако е невярно – друго. Тогава използваме <code>if…else</code> (ако…иначе).</p>
      <pre class="pyc" data-title="Изпит">score = 75
if score &gt;= 60:
    print("Успешно положен изпит.")
else:
    print("Неуспешен изпит.")</pre>
      <p>Тъй като 75 ≥ 60 е вярно, ще се изпълни само първият клон. Клонът след <code>else</code> се пропуска.</p></div>
      <div id="trScore"></div>
    </div>
    <div class="py" data-title="Смени точките на 45 и пусни пак" data-out="Успешно положен изпит.">
score = 75
if score &gt;= 60:
    print("Успешно положен изпит.")
else:
    print("Неуспешен изпит.")
</div>
  </div>
</section>

<section class="band" id="primer">
  <div class="wrap">
    <h2>4. Практически пример</h2>
    <p>Програмата проверява дали човек е пълнолетен.</p>
    <div class="grid2" style="margin-top:12px">
      <div><pre class="pyc" data-title="Пълнолетие">age = int(input("Въведете възраст: "))
if age &gt;= 18:
    print("Пълнолетен")
else:
    print("Непълнолетен")</pre>
      <div class="py" data-title="Пусни програмата" data-out="Въведете възраст: 16
Непълнолетен">
age = int(input("Въведете възраст: "))
if age &gt;= 18:
    print("Пълнолетен")
else:
    print("Непълнолетен")
</div></div>
      <div><h3>Блок-схема</h3><div id="flAge"></div></div>
    </div>
    <h3 style="margin-top:22px">Още един пример: проверка на парола</h3>
    <div class="grid2" style="margin-top:12px">
      <pre class="pyc" data-title="Парола">password = input("Парола: ")
if password == "zona2026":
    print("Достъп разрешен")
else:
    print("Грешна парола")</pre>
      <div class="card"><h3>Изпробвай</h3><div class="row lab"><label>Парола<input type="text" id="pw" value="zona" autocomplete="off"></label><button type="button" class="btn" id="pwB">Провери</button></div><p style="margin-top:10px"><code id="pwC"></code></p><div class="lamp" id="pwL">Въведи парола</div><p class="note">Правилната парола е <code>zona2026</code>. Пробвай и с главни букви – за компютъра „Zona2026“ е различен текст.</p></div>
    </div>
  </div>
</section>

<section class="band alt" id="zadachi">
  <div class="wrap">
    <h2>Практически задачи</h2>
    <div class="task"><div class="num">1</div><div class="b"><h3>Какво ще се изведе?</h3><pre class="pyc">number = 9
if number &gt; 5:
    print("Да")</pre><button class="btn ghost tg" type="button" aria-expanded="false">Покажи отговора</button><div class="ans" hidden><p>Ще се изведе <b>Да</b>, защото 9 &gt; 5 е вярно (True). Ако <code>number</code> беше 3, програмата нямаше да изведе нищо.</p></div></div></div>
    <div class="task"><div class="num">2</div><div class="b"><h3>Кой клон ще се изпълни?</h3><p>За програмата за пълнолетие определете какво ще се изведе при възраст 12, 18 и 21.</p><div id="clsAge"></div></div></div>
  </div>
</section>

<section class="band" id="obobshtenie">
  <div class="wrap">
    <div class="remember"><h3>Обобщение</h3><ul>
      <li>В разклонения алгоритъм програмата избира какво да направи според условие.</li>
      <li>Условието има стойност True (вярно) или False (невярно).</li>
      <li>С <code>if</code> действие се изпълнява само при вярно условие; с <code>if…else</code> се избира едно от две действия.</li>
      <li>Действията вътре в <code>if</code> и <code>else</code> се пишат с отстъп.</li>
      <li>В блок-схемата условието се изобразява с ромб с два изхода – „да“ и „не“.</li>
    </ul></div>
  </div>
</section>

<section class="band alt" id="vaprosi">
  <div class="wrap">
    <h2>Въпроси и задачи</h2>
    <ol class="qs" style="margin-top:12px">
      <li>Кога един алгоритъм е разклонен?<details><summary>Покажи отговора</summary><p>Алгоритъм, при който изпълнението на дадени действия зависи от условие.</p></details></li>
      <li>Какъв е резултатът от проверката на условие?<details><summary>Покажи отговора</summary><p>True (вярно) или False (невярно).</p></details></li>
      <li>Кога е достатъчно if и кога ни трябва if…else?<details><summary>Покажи отговора</summary><p>При <code>if</code> действието се изпълнява само ако условието е вярно, иначе не се прави нищо. При <code>if…else</code> винаги се изпълнява едно от двете действия.</p></details></li>
      <li>Каква е разликата между = и ==?<details><summary>Покажи отговора</summary><p><code>=</code> записва стойност в променлива, а <code>==</code> проверява дали две стойности са равни.</p></details></li>
      <li>Измислете ситуация от деня си, в която правите избор „ако…, иначе…“.<details><summary>Покажи отговора</summary><p>Например: ако е студено, облечи яке, иначе – тениска; ако батерията е под 20 %, включи режим за пестене.</p></details></li>
    </ol>
  </div>
</section>
'''
JS = r'''
IT.classify("clsKind",{cats:["Линеен","Разклонен"],items:[
 ["Изчисли обиколката на квадрат по дадена страна.",0,"Без избор."],["Превърни минути в секунди.",0,"Една формула."],
 ["Ако вали, вземи чадър.",1,"Има условие."],["Ако паролата е вярна, отвори профила, иначе покажи грешка.",1,"Избор между два пътя."],["Ако оценката е поне 3, изведи „Издържал“.",1,""]]});
(()=>{const $=i=>document.getElementById(i);const C=[["x > 5",x=>x>5],["x < 0",x=>x<0],["x >= 10",x=>x>=10],["x == 7",x=>x==7],["x != 7",x=>x!=7]];
 const draw=()=>{const x=+$('cx').value||0;$('condT').innerHTML=C.map(([t,f])=>{const r=f(x);return`<div class="lamp ${r?'ok':'bad'}" style="margin:6px 0"><code>${IT.esc(t)}</code> → ${r?'True':'False'}</div>`}).join('')};$('cx').oninput=draw;draw()})();
IT.trace("trScore",{title:"Проследи",code:["score = 75","if score >= 60:",'    print("Успешно положен изпит.")',"else:",'    print("Неуспешен изпит.")'],steps:[
 {l:1,v:{score:75}},{l:2,v:{score:75,"score >= 60":"True"},t:"75 >= 60 е вярно"},{l:3,v:{score:75},o:"Успешно положен изпит.",t:"изпълнява се клонът на if; else се пропуска"}]});
IT.flow("flAge",{vb:"0 0 560 500",title:"Пълнолетие",
 nodes:{st:[280,40,'o','Начало'],in:[280,120,'p','Въведи възраст',200],if:[280,225,'d','възраст ≥ 18 ?',210],y:[135,345,'p','Изведи „Пълнолетен“',230],n:[425,345,'p','Изведи „Непълнолетен“',240],en:[280,460,'o','Край']},
 arrows:["M280 64v30","M280 144v27","M175 225H135v94","M385 225h40v94","M135 369v91h53","M425 369v91h-53"],
 labels:[[146,215,'да','#15803d'],[392,215,'не','#b91c1c']],
 inputs:[["a","Възраст",16]],
 build:({a})=>{const p=a>=18;return[["st","Начало."],["in",`Въвеждаме възраст = ${a}.`,{"възраст":a}],["if",`${a} ≥ 18? ${p?'True – по „да“':'False – по „не“'}.`,{"възраст ≥ 18":p?'True':'False'}],[p?'y':'n','Изпълнява се само този клон.',{},p?'Пълнолетен':'Непълнолетен'],["en","Край."]]}});
(()=>{const $=i=>document.getElementById(i);$('pwB').onclick=()=>{const v=$('pw').value,ok=v=='zona2026';$('pwC').textContent=`"${v}" == "zona2026" → ${ok?'True':'False'}`;const l=$('pwL');l.className='lamp '+(ok?'ok':'bad');l.textContent=ok?'Достъп разрешен':'Грешна парола'}})();
IT.classify("clsAge",{cats:["Пълнолетен","Непълнолетен"],items:[["age = 12",1,"12 >= 18 е False."],["age = 18",0,"18 >= 18 е True – използваме „по-голямо или равно“."],["age = 21",0,"21 >= 18 е True."]]});
'''
QUIZ = [
 ["Кога един алгоритъм е разклонен?",["Когато всички стъпки се изпълняват винаги","Когато действията зависят от условие","Когато действията се повтарят","Когато няма входни данни"],1,""],
 ["Какъв е резултатът от проверката на условие?",["Само числа","True или False","Само текст","Да, не и може би"],1,""],
 ["Каква е стойността на 18 >= 18?",["True","False","18","Грешка"],0,"Операторът >= включва и равенството."],
 ["Какво ще изведе: temperature = 20; if temperature > 25: print(\"Топло е.\")",["Топло е.","Нищо","20","Грешка"],1,"Условието е False, а няма else."],
 ["Кой оператор проверява дали две стойности са равни?",["=","==","!=",">="],1,""],
 ["Какво ще изведе програмата за изпит при score = 45?",["Успешно положен изпит.","Неуспешен изпит.","И двете","Нищо"],1,""],
 ["Как се отбелязват действията, които принадлежат на if?",["С кавички","С отстъп след двоеточието","С точка и запетая","С главни букви"],1,""],
 ["Коя фигура в блок-схемата съответства на if?",["Овал","Ромб","Успоредник","Правоъгълник"],1,""],
 ["Какво ще изведе: number = 9; if number > 5: print(\"Да\")",["Да","Не","9","Нищо"],0,""],
 ["При if…else колко клона се изпълняват?",["Нито един","Точно един","И двата","Зависи от броя редове"],1,""]]
