META = dict(file="urok-11-danni-v-programa.html", cur=12, cls="s2",
 ttl="Урок 11: Работа с данни в програма",
 tag="Урок 11 · Програмиране и изкуствен интелект · 10 клас",
 title="Работа с данни в програма",
 desc="Променливи, стойности и типове данни (int, float, str, bool), обработка на числа и текст, вградени функции и защо въведеното с input() трябва да се превърне в число.",
 big="🧩", words=["Променлива","int","float","str","bool","Вградена функция"],
 nav=[("ponyatia","Основни понятия"),("promenlivi","Променливи и типове"),("obrabotka","Обработка на данни"),("funkcii","Вградени функции"),("primer","Практически пример"),("zadachi","Практически задачи"),("vaprosi","Въпроси и задачи")],
 prev=("urok-10-ciklichni-algoritmi.html","← Урок 10","Циклични алгоритми"),
 next=("urok-12-nabori-ot-danni-dataset.html","Урок 12 →","Набори от данни (Dataset)"))
MAIN = r'''
<section class="band" id="ponyatia">
  <div class="wrap">
    <h2>Основни понятия</h2>
    <table class="defs" style="margin-top:12px"><tr><th>Понятие</th><th>Значение</th></tr>
      <tr><td>Променлива</td><td>„Кутийка“ с име в паметта, в която програмата държи стойност.</td></tr>
      <tr><td>Стойност</td><td>Това, което е сложено в „кутийката“ – число, текст, True или False.</td></tr>
      <tr><td>Тип данни</td><td>Видът на стойността – от него зависи какво може да правим с нея.</td></tr>
      <tr><td>Вградена функция</td><td>Функция, която Python вече има – просто я викаме: <code>print()</code>, <code>len()</code>, <code>round()</code>.</td></tr>
    </table>
  </div>
</section>

<section class="band alt" id="promenlivi">
  <div class="wrap">
    <h2>1. Променливи и типове данни</h2>
    <div class="grid2" style="margin-top:12px">
      <div><p>Имена, възрасти, цени, температури – програмата трябва да ги помни. За това служат <b>променливите</b>.</p>
      <pre class="pyc">name = "Мария"
age = 16
temperature = 21.5
student = True</pre>
      <table class="defs"><tr><th>Тип</th><th>Какво съхранява</th><th>Пример</th></tr>
        <tr><td><code>int</code></td><td>цяло число</td><td><code>16</code>, <code>-3</code></td></tr>
        <tr><td><code>float</code></td><td>дробно число (с десетична точка)</td><td><code>21.5</code>, <code>2.0</code></td></tr>
        <tr><td><code>str</code></td><td>текст (в кавички)</td><td><code>"Мария"</code>, <code>"16"</code></td></tr>
        <tr><td><code>bool</code></td><td>логическа стойност</td><td><code>True</code>, <code>False</code></td></tr></table>
      <div class="note-box">В Python десетичните дроби се пишат с <b>точка</b>: <code>21.5</code>, а не 21,5.</div></div>
      <div><h3>Какъв е типът?</h3><div id="clsType"></div></div>
    </div>
    <h3 style="margin-top:20px">Промяна на стойността</h3>
    <div class="grid2" style="margin-top:8px">
      <div><p>Стойността на променливата може да се променя по време на работа на програмата. Новата стойност замества старата.</p>
      <pre class="pyc">points = 10
points = points + 5
print(points)</pre><p>Програмата извежда <b>15</b>: взема се старата стойност 10, прибавя се 5 и резултатът се записва отново в <code>points</code>.</p></div>
      <div id="trPts"></div>
    </div>
  </div>
</section>

<section class="band" id="obrabotka">
  <div class="wrap">
    <h2>2. Обработка на данни</h2>
    <div class="grid2" style="margin-top:12px">
      <div class="card"><h3>Числа</h3><p>С числата се извършват аритметични действия: <code>+</code> събиране, <code>-</code> изваждане, <code>*</code> умножение, <code>/</code> деление.</p>
      <div class="py" data-title="Цена × количество" data-out="12">
price = 3
quantity = 4
total = price * quantity
print(total)
</div></div>
      <div class="card"><h3>Текст</h3><p>Текстове се свързват (<b>конкатенация</b>) със знака <code>+</code>. В <code>print()</code> частите могат да се разделят и със запетая – тогава между тях се слага интервал.</p>
      <div class="py" data-title="Свързване на текст" data-out="Мария Иванова
Здравей, Мария">
first = "Мария"
last = "Иванова"
print(first + " " + last)
print("Здравей,", first)
</div></div>
    </div>
    <div class="card" style="margin-top:16px"><h3>Числото и текстът не са едно и също</h3><p class="note">Избери стойностите и виж какво връща <code>a + b</code>.</p>
      <div class="row" id="plB" style="margin:8px 0"></div><div class="cons"><div class="ch">Резултат</div><pre id="plO"></pre></div><p class="note" id="plM"></p></div>
  </div>
</section>

<section class="band alt" id="funkcii">
  <div class="wrap">
    <h2>3. Как работи програмата. Вградени функции</h2>
    <p>Програмата получава данни, обработва ги и извежда резултат. За често срещани действия Python има готови <b>вградени функции</b>.</p>
    <table class="defs" style="margin-top:12px"><tr><th>Функция</th><th>Какво прави</th><th>Пример</th><th>Резултат</th></tr>
      <tr><td><code>print()</code></td><td>извежда на екрана</td><td><code>print("Здравей")</code></td><td>Здравей</td></tr>
      <tr><td><code>input()</code></td><td>въвежда текст от клавиатурата</td><td><code>input("Име: ")</code></td><td>въведеният текст</td></tr>
      <tr><td><code>int()</code></td><td>превръща в цяло число</td><td><code>int("16")</code></td><td>16</td></tr>
      <tr><td><code>float()</code></td><td>превръща в дробно число</td><td><code>float("2.5")</code></td><td>2.5</td></tr>
      <tr><td><code>len()</code></td><td>дължина – брой знаци или елементи</td><td><code>len("Мария")</code></td><td>5</td></tr>
      <tr><td><code>round()</code></td><td>закръгляване</td><td><code>round(3.14159, 2)</code></td><td>3.14</td></tr>
    </table>
    <div class="grid2" style="margin-top:16px">
      <div><h3>Защо са нужни int() и float()?</h3><p>Функцията <code>input()</code> винаги връща <b>текст</b>. Ако потребителят въведе 5 и 3 и ги съберем без превръщане, ще получим текста <b>"53"</b>, а не числото 8.</p>
      <pre class="pyc">a = input("Първо число: ")       # "5"
b = input("Второ число: ")       # "3"
print(a + b)                     # 53
print(int(a) + int(b))           # 8</pre></div>
      <div class="py" data-title="Опитай – въведи 5 и 3" data-out="Първо число: 5
Второ число: 3
53
8">
a = input("Първо число: ")
b = input("Второ число: ")
print(a + b)
print(int(a) + int(b))
</div>
    </div>
  </div>
</section>

<section class="band" id="primer">
  <div class="wrap">
    <h2>4. Практически пример</h2>
    <div class="grid2" style="margin-top:12px">
      <div><p>Програмата изчислява сумата за покупка и я закръгля до стотинки.</p>
      <div class="py" data-title="Покупка" data-out="Сума: 7.47 лв.">
price = 2.49
quantity = 3
total = price * quantity
print("Сума:", round(total, 2), "лв.")
</div>
      <p class="note">Без <code>round()</code> програмата може да изведе 7.470000000000001 – компютърът пази дробните числа с много малка неточност.</p></div>
      <div class="card"><h3>Касов апарат</h3>
        <div class="row lab"><label>Продукт<input type="text" id="kN" value="Тетрадка"></label><label>Цена (лв.)<input type="number" id="kP" value="2.49" step="0.01"></label><label>Количество<input type="number" id="kQ" value="3"></label></div>
        <div class="watch" id="kW"></div><div class="cons"><div class="ch">Изход</div><pre id="kO"></pre></div></div>
    </div>
  </div>
</section>

<section class="band alt" id="zadachi">
  <div class="wrap">
    <h2>Практически задачи</h2>
    <div class="task"><div class="num">1</div><div class="b"><h3>Точки</h3><pre class="pyc">points = 20
points = points + 5
points = points - 3
print(points)</pre><button class="btn ghost tg" type="button" aria-expanded="false">Покажи отговора</button><div class="ans" hidden><p><b>22</b> (20 + 5 = 25, 25 − 3 = 22).</p></div></div></div>
    <div class="task"><div class="num">2</div><div class="b"><h3>Проследете стойностите</h3><pre class="pyc">a = 8
b = 3
c = a + b
a = c - 2
print(a, b, c)</pre><button class="btn ghost tg" type="button" aria-expanded="false">Покажи отговора</button><div class="ans" hidden><p><b>9 3 11</b>: c = 8 + 3 = 11, след това a = 11 − 2 = 9; b не се променя.</p><div id="trAbc"></div></div></div></div>
    <div class="task"><div class="num">3</div><div class="b"><h3>Поздрав</h3><p>Напишете програма, която пита за името на потребителя и извежда поздрав, например „Здравей, Мария“.</p><button class="btn ghost tg" type="button" aria-expanded="false">Покажи отговора</button><div class="ans" hidden><div class="py" data-title="Решение" data-out="Как се казваш? Мария
Здравей, Мария">
name = input("Как се казваш? ")
print("Здравей,", name)
</div></div></div></div>
    <div class="task"><div class="num">4</div><div class="b"><h3>Числата от 1 до 10</h3><p>Напишете програма, която извежда числата от 1 до 10 с цикъл <code>for</code>.</p><button class="btn ghost tg" type="button" aria-expanded="false">Покажи отговора</button><div class="ans" hidden><div class="py" data-title="Решение" data-out="1
2
3
4
5
6
7
8
9
10">
for i in range(1, 11):
    print(i)
</div></div></div></div>
    <div class="task"><div class="num">5</div><div class="b"><h3>Обратно броене</h3><p>Напишете програма, която с цикъл <code>while</code> извежда числата от 5 до 1.</p><button class="btn ghost tg" type="button" aria-expanded="false">Покажи отговора</button><div class="ans" hidden><div class="py" data-title="Решение" data-out="5
4
3
2
1">
n = 5
while n &gt;= 1:
    print(n)
    n = n - 1
</div></div></div></div>
    <div class="task"><div class="num">6</div><div class="b"><h3>Покупка</h3><p>Напишете програма, която въвежда име на продукт, цена и количество и извежда общата сума.</p><button class="btn ghost tg" type="button" aria-expanded="false">Покажи отговора</button><div class="ans" hidden><div class="py" data-title="Решение" data-out="Продукт: Химикалка
Цена: 1.20
Количество: 5
Химикалка – обща сума: 6.0 лв.">
product = input("Продукт: ")
price = float(input("Цена: "))
quantity = int(input("Количество: "))
total = round(price * quantity, 2)
print(product, "– обща сума:", total, "лв.")
</div></div></div></div>
  </div>
</section>

<section class="band" id="vaprosi">
  <div class="wrap">
    <h2>Въпроси и задачи</h2>
    <ol class="qs" style="margin-top:12px">
      <li>Обяснете със свои думи какво е променлива.<details><summary>Покажи отговора</summary><p>Именувано място в паметта, в което програмата съхранява стойност.</p></details></li>
      <li>Назовете четирите основни типа данни в Python.<details><summary>Покажи отговора</summary><p><code>int</code> – цели числа, <code>float</code> – дробни числа, <code>str</code> – текст, <code>bool</code> – логически стойности (True/False).</p></details></li>
      <li>Какъв е типът на стойностите 7, 7.0, "7" и True?<details><summary>Покажи отговора</summary><p>int, float, str, bool.</p></details></li>
      <li>Какво ще изведе print("5" + "3")?<details><summary>Покажи отговора</summary><p>53 – двата текста се свързват.</p></details></li>
      <li>Защо стойността, въведена с input(), се превръща с int() или float()?<details><summary>Покажи отговора</summary><p>Защото <code>input()</code> връща текст, а с текст не могат да се извършват аритметични изчисления.</p></details></li>
      <li>Какво прави функцията len()?<details><summary>Покажи отговора</summary><p>Връща дължината – броя на знаците в текст или броя на елементите в списък.</p></details></li>
      <li>Какво прави функцията round()?<details><summary>Покажи отговора</summary><p>Закръглява число, например <code>round(7.4712, 2)</code> дава 7.47.</p></details></li>
      <li>Какво ще изведе програмата: x = 4; x = x * 3; print(x)?<details><summary>Покажи отговора</summary><p>12.</p></details></li>
    </ol>
  </div>
</section>
'''
JS = r'''
IT.classify("clsType",{cats:["int","float","str","bool"],items:[
 ["16",0,"Цяло число."],["-3",0,""],["21.5",1,"Има десетична точка."],["2.0",1,"Дори .0 прави числото float."],["\"Мария\"",2,"В кавички – текст."],["\"16\"",2,"В кавички е текст, а не число."],["True",3,"Логическа стойност."],["False",3,""]]});
IT.trace("trPts",{title:"Проследи",code:["points = 10","points = points + 5","print(points)"],steps:[{l:1,v:{points:10}},{l:2,v:{points:15},t:"10 + 5 = 15 – старата стойност се заменя"},{l:3,v:{points:15},o:"15"}]});
(()=>{const $=i=>document.getElementById(i);const V=[['a = 5\nb = 3',8,'Две числа (int) – събират се: 8.'],['a = "5"\nb = "3"','53','Два текста (str) – свързват се: "53".'],['a = "Здравей, "\nb = "свят"','Здравей, свят','Текст + текст = свързан текст.'],['a = "5"\nb = 3','TypeError: can only concatenate str (not "int") to str','Текст и число не могат да се съберат – Python показва грешка. Първо превърни: int(a) + b.']];
 $('plB').innerHTML=V.map((v,i)=>`<button type="button" class="btn ghost" data-i="${i}">${IT.esc(v[0].replace('\n','; '))}</button>`).join('');
 $('plB').querySelectorAll('button').forEach(b=>b.onclick=()=>{$('plB').querySelectorAll('button').forEach(x=>x.className='btn ghost');b.className='btn';const v=V[+b.dataset.i];$('plO').textContent=v[0]+'\nprint(a + b)\n→ '+v[1];$('plM').textContent=v[2]});$('plB').querySelector('button').click()})();
(()=>{const $=i=>document.getElementById(i);const draw=()=>{const n=$('kN').value,p=+$('kP').value||0,q=Math.trunc(+$('kQ').value||0),t0=Math.round(p*q*100)/100,t=Number.isInteger(t0)?t0+'.0':t0;
 $('kW').innerHTML=`<div>product = <b>"${IT.esc(n)}"</b> <span class="muted">str</span></div><div>price = <b>${p}</b> <span class="muted">float</span></div><div>quantity = <b>${q}</b> <span class="muted">int</span></div><div>total = <b>${t}</b> <span class="muted">float</span></div>`;
 $('kO').textContent=`${n} – обща сума: ${t} лв.`};['kN','kP','kQ'].forEach(i=>$(i).oninput=draw);draw()})();
IT.trace("trAbc",{title:"Проследяване",code:["a = 8","b = 3","c = a + b","a = c - 2","print(a, b, c)"],steps:[{l:1,v:{a:8}},{l:2,v:{a:8,b:3}},{l:3,v:{a:8,b:3,c:11},t:"8 + 3 = 11"},{l:4,v:{a:9,b:3,c:11},t:"11 - 2 = 9, старата стойност на a изчезва"},{l:5,v:{a:9,b:3,c:11},o:"9 3 11"}]});
'''
QUIZ = [
 ["Какъв е типът на стойността 21.5?",["int","float","str","bool"],1,""],
 ["Какъв е типът на стойността \"16\"?",["int","float","str","bool"],2,"Кавичките я правят текст."],
 ["Какво ще изведе: points = 10; points = points + 5; print(points)",["10","5","15","points + 5"],2,""],
 ["Какво ще изведе print(\"5\" + \"3\")?",["8","53","5 3","Грешка"],1,""],
 ["Какво връща функцията input()?",["Винаги число","Винаги текст","Логическа стойност","Нищо"],1,""],
 ["Коя функция превръща текст в цяло число?",["float()","str()","int()","len()"],2,""],
 ["Какво връща len(\"Мария\")?",["4","5","6","Мария"],1,""],
 ["Какво връща round(7.4712, 2)?",["7","7.4","7.47","7.48"],2,""],
 ["Коя стойност е от тип bool?",["\"True\"","1.0","True","\"да\""],2,""],
 ["Какво ще изведе: a = 8; b = 3; c = a + b; a = c - 2; print(a)",["8","9","11","6"],1,""]]
