META = dict(file="urok-13-obrabotka-i-analiz-na-danni.html", cur=14, cls="s2",
 ttl="Урок 13: Обработка и анализ на данни със скриптов език",
 tag="Урок 13 · Програмиране и изкуствен интелект · 10 клас",
 title="Обработка и анализ на данни със скриптов език",
 desc="Как с кратък скрипт на Python се обработват данни в списък: сума, брой, средна стойност, най-малка и най-голяма стойност, закръгляване – и как от резултатите се правят изводи.",
 big="📊", words=["Списък","sum()","len()","min()","max()","Агрегиране"],
 nav=[("ponyatia","Основни понятия"),("obrabotka","Обработка и анализ"),("spisak","Данни в списък"),("funkcii","Функции за анализ"),("agregirane","Агрегиране"),("primer","Практически пример"),("zadachi","Практически задачи"),("obobshtenie","Обобщение"),("vaprosi","Въпроси и задачи")],
 prev=("urok-12-nabori-ot-danni-dataset.html","← Урок 12","Набори от данни (Dataset)"),
 next=("urok-14-kak-se-obuchava-ii.html","Урок 14 →","Как „се обучава“ изкуственият интелект"))
MAIN = r'''
<section class="band" id="ponyatia">
  <div class="wrap">
    <h2>Основни понятия</h2>
    <table class="defs" style="margin-top:12px"><tr><th>Понятие</th><th>Значение</th></tr>
      <tr><td>Обработка на данни</td><td>Работата с данните: смятаме, броим, подреждаме, търсим.</td></tr>
      <tr><td>Анализ на данни</td><td>Какво ни казват числата – изводите от обработката.</td></tr>
      <tr><td>Агрегиране</td><td>Много стойности стават една: сума, средно, брой, най-малко, най-голямо.</td></tr>
      <tr><td>Скрипт</td><td>Кратка програма (например на Python), която върши вместо нас повтаряща се работа.</td></tr>
      <tr><td>Списък</td><td>Много стойности в една променлива, подредени една след друга.</td></tr>
    </table>
  </div>
</section>

<section class="band alt" id="obrabotka">
  <div class="wrap">
    <h2>1. Обработка и анализ на данни</h2>
    <div class="grid2" style="margin-top:12px">
      <div><p>Когато данните са много, е трудно да се направят изводи само като ги разгледаме. Затова първо ги <b>обработваме</b> – пресмятаме сума, средна стойност, най-малка и най-голяма стойност. След това <b>анализираме</b> резултатите – какво показват, има ли промяна, какво решение да вземем.</p>
      <p>Компютърът извършва изчисленията бързо и без грешки дори за милиони стойности. Достатъчно е да напишем кратък <b>скрипт</b>.</p></div>
      <div class="flow" style="margin-top:0"><div class="fs"><b>Данни</b><span>6200, 8100, 5400…</span></div><div class="fa">→</div><div class="fs"><b>Обработка</b><span>сума, средно, мин., макс.</span></div><div class="fa">→</div><div class="fs"><b>Анализ</b><span>изводи</span></div></div>
    </div>
  </div>
</section>

<section class="band" id="spisak">
  <div class="wrap">
    <h2>2. Данни в списък</h2>
    <div class="grid2" style="margin-top:12px">
      <div><p>Ученик записва броя на стъпките си за 5 дни. Вместо пет отделни променливи, данните се записват в <b>списък</b> – в квадратни скоби, разделени със запетая:</p>
      <pre class="pyc">steps = [6200, 8100, 5400, 9300, 7000]</pre>
      <div class="py" data-title="Анализ на стъпките – натисни ▶ Изпълни" data-out="Общо стъпки: 36000
Брой дни: 5
Средно на ден: 7200.0
Най-малко: 5400
Най-много: 9300">
steps = [6200, 8100, 5400, 9300, 7000]
total = sum(steps)
days = len(steps)
average = total / days
print("Общо стъпки:", total)
print("Брой дни:", days)
print("Средно на ден:", average)
print("Най-малко:", min(steps))
print("Най-много:", max(steps))
</div><p class="note">Добави още един ден в списъка и пусни отново – скриптът сам ще пресметне всичко.</p></div>
      <div id="trSteps"></div>
    </div>
  </div>
</section>

<section class="band alt" id="funkcii">
  <div class="wrap">
    <h2>3. Функции за анализ на данни</h2>
    <table class="defs" style="margin-top:12px"><tr><th>Функция</th><th>Какво връща</th><th>Пример за steps</th><th>Резултат</th></tr>
      <tr><td><code>sum()</code></td><td>сумата на всички стойности</td><td><code>sum(steps)</code></td><td>36000</td></tr>
      <tr><td><code>len()</code></td><td>броя на стойностите</td><td><code>len(steps)</code></td><td>5</td></tr>
      <tr><td><code>min()</code></td><td>най-малката стойност</td><td><code>min(steps)</code></td><td>5400</td></tr>
      <tr><td><code>max()</code></td><td>най-голямата стойност</td><td><code>max(steps)</code></td><td>9300</td></tr>
      <tr><td><code>round()</code></td><td>закръглено число</td><td><code>round(sum(steps) / len(steps), 1)</code></td><td>7200.0</td></tr>
    </table>
    <div class="note-box" style="margin-top:12px">В Python няма отделна функция за средна стойност в основния език – тя се пресмята като <code>sum(списък) / len(списък)</code>.</div>
    <div class="card" style="margin-top:16px"><h3>Лаборатория за данни</h3><p class="note">Промени числата (разделени със запетая) и натисни функция. Стълбовете показват данните – най-малката стойност е синя, най-голямата – зелена.</p>
      <div class="row lab"><label style="flex:1">Списък<input type="text" id="lbD" value="6200, 8100, 5400, 9300, 7000" style="max-width:none"></label></div>
      <div class="bars" id="lbG"></div>
      <div class="row" id="lbB" style="margin:10px 0"></div>
      <div class="cons"><div class="ch">Python</div><pre id="lbO"></pre></div></div>
  </div>
</section>

<section class="band" id="agregirane">
  <div class="wrap">
    <h2>4. Агрегиране на данни</h2>
    <div class="grid2" style="margin-top:12px">
      <div><p><b>Агрегирането</b> е обобщаване на много стойности в един резултат. Вместо да гледаме 365 стойности за температурата през годината, можем да кажем: <i>средната температура е 12,4 °C, най-ниската – −8 °C, най-високата – 36 °C</i>.</p>
      <p>Агрегираните стойности помагат бързо да сравним групи от данни – например средния успех на два класа или броя стъпки през две седмици.</p></div>
      <div><h3>Коя функция ще използваш?</h3><div id="clsFn"></div></div>
    </div>
  </div>
</section>

<section class="band alt" id="primer">
  <div class="wrap">
    <h2>5. Практически пример</h2>
    <div class="grid2" style="margin-top:12px">
      <div><p>Измерени са температурите през 5 дни. Скриптът намира средната, най-ниската и най-високата температура.</p>
      <div class="py" data-title="Температури" data-out="Средна температура: 21.0
Най-ниска: 18
Най-висока: 24">
temperatures = [18, 21, 20, 24, 22]
average = round(sum(temperatures) / len(temperatures), 1)
print("Средна температура:", average)
print("Най-ниска:", min(temperatures))
print("Най-висока:", max(temperatures))
</div></div>
      <div class="card"><h3>Анализ</h3><p>Средната температура е <b>21 °C</b>. Разликата между най-високата и най-ниската е 24 − 18 = <b>6 °C</b> – времето е било сравнително равномерно. Четвъртият ден е бил най-топъл.</p><p class="note">Обработката дава числата, а анализът отговаря на въпроса „Какво означават те?“.</p></div>
    </div>
  </div>
</section>

<section class="band" id="zadachi">
  <div class="wrap">
    <h2>Практически задачи</h2>
    <div class="task"><div class="num">1</div><div class="b"><h3>Предвидете резултата</h3><pre class="pyc">scores = [4, 6, 5, 3, 6]
print(sum(scores))
print(len(scores))
print(min(scores))
print(max(scores))
print(sum(scores) / len(scores))</pre><p>Какво ще изведе скриптът? Проверете, като го изпълните.</p><button class="btn ghost tg" type="button" aria-expanded="false">Покажи отговора</button><div class="ans" hidden><div class="py" data-title="Провери" data-out="24
5
3
6
4.8">
scores = [4, 6, 5, 3, 6]
print(sum(scores))
print(len(scores))
print(min(scores))
print(max(scores))
print(sum(scores) / len(scores))
</div></div></div></div>
    <div class="task"><div class="num">2</div><div class="b"><h3>Добавете оценка</h3><p>Добавете оценка 5 в списъка: <code>scores = [4, 6, 5, 3, 6, 5]</code>. Как се променят сумата, броят и средната стойност?</p><button class="btn ghost tg" type="button" aria-expanded="false">Покажи отговора</button><div class="ans" hidden><p>Сума 29, брой 6, средна стойност 29 / 6 ≈ <b>4.83</b> (<code>round(29 / 6, 2)</code>). Минимумът (3) и максимумът (6) не се променят.</p></div></div></div>
    <div class="task"><div class="num">3</div><div class="b"><h3>Функция и задача</h3><p>Свържете задачата с функцията, която я решава.</p><div id="clsTask"></div></div></div>
    <div class="task"><div class="num">4</div><div class="b"><h3>Тълкувайте резултатите</h3><p>Скрипт за точките на учениците от тест е извел: <b>сума 460</b>, <b>брой 5</b>, <b>най-малко 65</b>, <b>най-много 130</b>. Каква е средната стойност? Какво показват резултатите?</p><button class="btn ghost tg" type="button" aria-expanded="false">Покажи отговора</button><div class="ans" hidden><p>Средната стойност е 460 / 5 = <b>92</b> точки. Разликата между най-високия и най-ниския резултат е 130 − 65 = 65 точки – резултатите са много различни: някои ученици са се справили отлично, а други се нуждаят от помощ.</p></div></div></div>
  </div>
</section>

<section class="band alt" id="obobshtenie">
  <div class="wrap">
    <div class="remember"><h3>Обобщение</h3><ul>
      <li>Обработката на данни дава числа, а анализът – изводи от тях.</li>
      <li>Много стойности се записват в списък: <code>[6200, 8100, 5400]</code>.</li>
      <li><code>sum()</code> – сума, <code>len()</code> – брой, <code>min()</code> – най-малка, <code>max()</code> – най-голяма стойност, <code>round()</code> – закръгляване.</li>
      <li>Средната стойност се пресмята като <code>sum(списък) / len(списък)</code>.</li>
      <li>С агрегирането от много числа получаваме едно, което ги описва.</li>
    </ul></div>
  </div>
</section>

<section class="band" id="vaprosi">
  <div class="wrap">
    <h2>Въпроси и задачи</h2>
    <ol class="qs" style="margin-top:12px">
      <li>С какво анализът се различава от обработката на данни?<details><summary>Покажи отговора</summary><p>Обработката е извършване на действия с данните (изчисления, подреждане). Анализът е тълкуване на резултатите и правене на изводи.</p></details></li>
      <li>Как се записват данни в списък в Python?<details><summary>Покажи отговора</summary><p>В квадратни скоби, разделени със запетая: <code>steps = [6200, 8100, 5400]</code>.</p></details></li>
      <li>Какво връщат функциите sum(), len(), min() и max()?<details><summary>Покажи отговора</summary><p>Сумата, броя, най-малката и най-голямата стойност в списъка.</p></details></li>
      <li>Как се изчислява средната стойност на списък?<details><summary>Покажи отговора</summary><p><code>sum(списък) / len(списък)</code>.</p></details></li>
      <li>Дайте свой пример за агрегиране на данни.<details><summary>Покажи отговора</summary><p>Обобщаване на много стойности в един резултат, например средната температура за месеца или общият брой стъпки за седмицата.</p></details></li>
    </ol>
  </div>
</section>
'''
JS = r'''
IT.trace("trSteps",{title:"Проследи скрипта",code:["steps = [6200, 8100, 5400, 9300, 7000]","total = sum(steps)","days = len(steps)","average = total / days",'print("Средно на ден:", average)'],steps:[
 {l:1,v:{steps:"[6200, 8100, 5400, 9300, 7000]"},t:"списък с 5 стойности"},{l:2,v:{total:36000},t:"6200 + 8100 + 5400 + 9300 + 7000 = 36000"},{l:3,v:{total:36000,days:5},t:"в списъка има 5 стойности"},{l:4,v:{total:36000,days:5,average:"7200.0"},t:"36000 / 5 = 7200.0 (делението с / дава дробно число)"},{l:5,v:{total:36000,days:5,average:"7200.0"},o:"Средно на ден: 7200.0"}]});
(()=>{const $=i=>document.getElementById(i);const F=[["sum",a=>a.reduce((x,y)=>x+y,0)],["len",a=>a.length],["min",a=>Math.min(...a)],["max",a=>Math.max(...a)],["средно",a=>a.reduce((x,y)=>x+y,0)/a.length]];let cur=0;
 const fmt=v=>Number.isInteger(v)?String(v):String(Math.round(v*100)/100);
 const data=()=>$('lbD').value.split(/[,;\s]+/).filter(x=>x!=='').map(Number).filter(x=>!isNaN(x));
 const draw=()=>{const a=data();if(!a.length){$('lbG').innerHTML='';$('lbO').textContent='Списъкът е празен.';return}
  const M=Math.max(...a,1),mn=Math.min(...a),mx=Math.max(...a);
  $('lbG').innerHTML=a.map(v=>`<div class="bar${v==mx?' mx':v==mn?' mn':''}"><span style="height:${Math.max(4,v/M*100)}%"></span><b>${v}</b></div>`).join('');
  const [n,f]=F[cur],r=f(a),l=`steps = [${a.join(', ')}]\n`;
  $('lbO').textContent=l+(n=='средно'?`print(sum(steps) / len(steps))\n→ ${Number.isInteger(r)?r+'.0':fmt(r)}`:`print(${n}(steps))\n→ ${fmt(r)}`)};
 $('lbB').innerHTML=F.map((f,i)=>`<button type="button" class="btn${i?' ghost':''}" data-i="${i}">${f[0]=='средно'?'sum / len':f[0]+'()'}</button>`).join('');
 $('lbB').querySelectorAll('button').forEach(b=>b.onclick=()=>{cur=+b.dataset.i;$('lbB').querySelectorAll('button').forEach(x=>x.className='btn ghost');b.className='btn';draw()});
 $('lbD').oninput=draw;draw()})();
IT.classify("clsFn",{cats:["sum()","len()","min()","max()"],items:[["Общо похарчени пари за месеца",0,""],["Колко ученици са в списъка",1,""],["Най-ниската температура за седмицата",2,""],["Най-високият резултат на теста",3,""],["Общият брой стъпки за 7 дни",0,""],["Колко дни е измервана температурата",1,""]]});
IT.classify("clsTask",{cats:["sum()","len()","min()","max()","sum() / len()"],items:[["Общият брой точки",0,""],["Броят на учениците",1,""],["Най-слабият резултат",2,""],["Най-добрият резултат",3,""],["Средният резултат",4,""]]});
'''
QUIZ = [
 ["Как се записва списък в Python?",["(6200, 8100)","[6200, 8100, 5400]","{6200; 8100}","<6200, 8100>"],1,""],
 ["Какво връща sum([6200, 8100, 5400, 9300, 7000])?",["5","7200","36000","9300"],2,""],
 ["Какво връща len([4, 6, 5, 3, 6])?",["24","5","6","3"],1,""],
 ["Какво връща min([18, 21, 20, 24, 22])?",["18","24","21","5"],0,""],
 ["Как се изчислява средната стойност на списъка scores?",["max(scores) / 2","sum(scores) / len(scores)","len(scores) / sum(scores)","min(scores) + max(scores)"],1,""],
 ["Какво е агрегиране?",["Изтриване на данни","Обобщаване на много стойности в един резултат","Сортиране по азбучен ред","Въвеждане на данни"],1,""],
 ["Какво ще изведе print(sum([4, 6, 5, 3, 6]) / len([4, 6, 5, 3, 6]))?",["4.8","24","5","4"],0,""],
 ["Сумата на точките е 460, а учениците са 5. Каква е средната стойност?",["65","92","130","460"],1,""],
 ["Кое е анализ, а не обработка на данни?",["Пресмятане на сумата","Намиране на максимума","Извод, че резултатите на учениците са много различни","Преброяване на стойностите"],2,""],
 ["Какво връща round(4.8333, 2)?",["4.8","4.83","4.84","5"],1,""]]
