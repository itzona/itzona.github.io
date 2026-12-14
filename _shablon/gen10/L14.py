META = dict(file="urok-14-kak-se-obuchava-ii.html", cur=15, cls="s2",
 ttl="Урок 14: Как „се обучава“ изкуственият интелект",
 tag="Урок 14 · Програмиране и изкуствен интелект · 10 клас",
 title="Как „се обучава“ изкуственият интелект",
 desc="Машинно обучение, тренировъчни и тестови данни, защо разнообразните примери са важни, защо някои модели са „черна кутия“ и какви данни събират сензорите в устройствата ни.",
 big="🤖", words=["Машинно обучение","Модел","Тренировъчни данни","Тестови данни","Сензори"],
 nav=[("ponyatia","Основни понятия"),("obuchenie","Машинно обучение"),("trenirovachni","Тренировъчни данни"),("testovi","Тестови данни"),("neprozrachni","Непрозрачни модели"),("senzori","Данни от сензори"),("model","Обучи модел сам"),("zadachi","Практически задачи"),("obobshtenie","Обобщение"),("vaprosi","Въпроси и задачи")],
 prev=("urok-13-obrabotka-i-analiz-na-danni.html","← Урок 13","Обработка и анализ на данни със скриптов език"),
 next=("urok-15-reshavane-na-problemi-s-ii.html","Урок 15 →","Решаване на проблеми с помощта на изкуствен интелект"))
MAIN = r'''
<section class="band" id="ponyatia">
  <div class="wrap">
    <h2>Основни понятия</h2>
    <table class="defs" style="margin-top:12px"><tr><th>Понятие</th><th>Значение</th></tr>
      <tr><td>Машинно обучение</td><td>Подход, при който системата сама открива закономерности в много примери и после ги прилага, за да отговаря или да прогнозира.</td></tr>
      <tr><td>Тренировъчни данни</td><td>Примерите, от които моделът се учи.</td></tr>
      <tr><td>Тестови данни</td><td>Отделни примери, които моделът не е виждал при обучението; с тях се проверява колко добре работи.</td></tr>
      <tr><td>Модел</td><td>Резултатът от обучението – „наученото“, с което системата обработва нови данни.</td></tr>
      <tr><td>Чатбот</td><td>Програма, с която човек разговаря с текст или глас.</td></tr>
      <tr><td>Непрозрачност на модела</td><td>Когато дори създателите не могат да обяснят точно защо моделът е дал определен отговор.</td></tr>
    </table>
  </div>
</section>

<section class="band alt" id="obuchenie">
  <div class="wrap">
    <h2>1. Как „се обучава“ изкуственият интелект?</h2>
    <div class="mlpipe" style="margin-top:14px">
      <div class="mlst"><b>1</b><span class="mlh">Примери с етикети</span><svg viewBox="0 0 120 70" aria-hidden="true"><g fill="#fde68a" stroke="#a16207" stroke-width="2"><circle cx="22" cy="22" r="13"/><circle cx="60" cy="22" r="13"/><circle cx="98" cy="22" r="13"/></g><g fill="#d6b48a" stroke="#7c4a1e" stroke-width="2"><circle cx="22" cy="52" r="13"/><circle cx="60" cy="52" r="13"/><circle cx="98" cy="52" r="13"/></g><g font-size="9" font-family="Inter" text-anchor="middle" font-weight="700"><text x="22" y="25">котка</text><text x="60" y="25">котка</text><text x="98" y="25">котка</text><text x="22" y="55">куче</text><text x="60" y="55">куче</text><text x="98" y="55">куче</text></g></svg><small>Много изображения, за всяко е записано кое е.</small></div>
      <div class="mla">→</div>
      <div class="mlst"><b>2</b><span class="mlh">Обучение</span><svg viewBox="0 0 120 70" aria-hidden="true"><g fill="none" stroke="#0b5cad" stroke-width="2"><circle cx="60" cy="35" r="24"/><path d="M48 25h24M44 35h32M48 45h24M60 11v48"/></g><g fill="#0b5cad"><circle cx="48" cy="25" r="3"/><circle cx="72" cy="25" r="3"/><circle cx="44" cy="35" r="3"/><circle cx="76" cy="35" r="3"/><circle cx="48" cy="45" r="3"/><circle cx="72" cy="45" r="3"/></g></svg><small>Системата търси повтарящи се признаци.</small></div>
      <div class="mla">→</div>
      <div class="mlst"><b>3</b><span class="mlh">Обучен модел</span><svg viewBox="0 0 120 70" aria-hidden="true"><rect x="28" y="8" width="64" height="44" rx="6" fill="#e0f2fe" stroke="#0369a1" stroke-width="2"/><path d="M50 62h20M60 52v10" stroke="#0369a1" stroke-width="2"/><path d="M45 30l10 10 20-20" fill="none" stroke="#16a34a" stroke-width="4"/></svg><small>Запомнените закономерности.</small></div>
      <div class="mla">→</div>
      <div class="mlst"><b>4</b><span class="mlh">Ново изображение</span><svg viewBox="0 0 120 70" aria-hidden="true"><circle cx="60" cy="36" r="20" fill="#d6b48a" stroke="#7c4a1e" stroke-width="2"/><ellipse cx="42" cy="30" rx="6" ry="12" fill="#7c4a1e"/><ellipse cx="78" cy="30" rx="6" ry="12" fill="#7c4a1e"/><circle cx="53" cy="33" r="2.5"/><circle cx="67" cy="33" r="2.5"/><ellipse cx="60" cy="43" rx="4" ry="3"/></svg><small>Пример, който моделът не е виждал.</small></div>
      <div class="mla">→</div>
      <div class="mlst"><b>5</b><span class="mlh">Предложение</span><svg viewBox="0 0 120 70" aria-hidden="true"><rect x="22" y="18" width="76" height="34" rx="17" fill="#dcfce7" stroke="#15803d" stroke-width="2"/><text x="60" y="41" text-anchor="middle" font-size="16" font-family="Inter" font-weight="800" fill="#15803d">куче</text></svg><small>Отговор, решение или прогноза.</small></div>
    </div>
    <p class="note" style="text-align:center">Ако резултатите не са достатъчно добри, моделът се обучава отново – с още и по-добри примери.</p>
    <div class="grid2" style="margin-top:14px">
      <div><p>Изразът „изкуственият интелект се учи“ не означава, че той мисли и разбира като човек. Компютърът преглежда огромен брой примери и намира в тях признаци, които се повтарят – форма на ушите, цвят, размер.</p>
      <p>Ако на системата се покажат хиляди снимки, за всяка от които е отбелязано „куче“ или „котка“, тя постепенно открива по какво се различават двете групи. След това може да предположи какво има на снимка, която никога не е виждала.</p>
      <p>Този начин на работа се нарича <b>машинно обучение</b>: вместо програмистът да запише всички правила, системата сама ги „извлича“ от данните.</p></div>
      <div class="vs"><div class="side b"><b>Обикновена програма</b><span>човекът пише правилата: „ако… то…“</span></div><div class="neq">≠</div><div class="side g"><b>Машинно обучение</b><span>системата сама открива правилата от примерите</span></div></div>
    </div>
  </div>
</section>

<section class="band" id="trenirovachni">
  <div class="wrap">
    <h2>2. Каква е ролята на тренировъчните данни?</h2>
    <div class="grid2" style="margin-top:12px">
      <div><p>Примерите, от които моделът се учи, се наричат <b>тренировъчни данни</b>. Те могат да бъдат текстове, снимки, звукови записи, числа в таблици или примери за правилно решени задачи.</p>
      <p>Колкото по-добри са данните, толкова по-добре работи моделът. Ако примерите са малко, съдържат грешки или показват само част от възможните случаи, моделът ще греши.</p>
      <div class="card"><h3>Добрите тренировъчни данни са</h3><ul><li><b>достатъчно на брой</b>;</li><li><b>верни</b> – без грешни етикети;</li><li><b>разнообразни</b> – с различни случаи;</li><li><b>свързани със задачата</b>.</li></ul></div></div>
      <div class="card"><h3>Защо разнообразието е важно? Опитай</h3>
        <p class="note">1. Избери с какви ябълки да се обучи моделът.</p>
        <div class="row" id="apTrain"></div>
        <div class="aprow" id="apSet"></div>
        <p class="note">2. Покажи му нова ябълка.</p>
        <div class="row" id="apTest"></div>
        <div class="lamp" id="apOut" style="margin-top:10px">Избери обучение и нова ябълка.</div></div>
    </div>
    <div class="tip" style="margin-top:14px">Разнообразните и точни данни правят модела по-добър, но <b>не гарантират</b>, че отговорът винаги ще е верен.</div>
  </div>
</section>

<section class="band alt" id="testovi">
  <div class="wrap">
    <h2>3. Защо са нужни тестови данни?</h2>
    <div class="grid2" style="margin-top:12px">
      <div><p>След обучението трябва да разберем дали моделът се справя и с примери, които не е виждал. За тази цел се отделят <b>тестови данни</b> – те не участват в обучението.</p>
      <p>Моделът обработва тестовите примери, а неговите отговори се сравняват с верните. Така се вижда колко често греши.</p>
      <p>Понякога моделът почти без грешки разпознава тренировъчните примери, но се проваля при нови. Това значи, че е „запомнил“ примерите, вместо да открие общите закономерности – като ученик, който е наизустил отговорите, без да разбира урока.</p>
      <div class="note-box"><b>Накратко:</b> с тренировъчните данни моделът се <b>учи</b>, а с тестовите – се <b>проверява</b>.</div></div>
      <div><h3>От данни към резултат</h3>
      <div class="flow" style="margin-top:6px"><div class="fs"><b>Тренировъчни данни</b><span>снимки на растения</span></div><div class="fa">→</div><div class="fs"><b>Откриване на закономерности</b><span>форма на листата, цвят</span></div><div class="fa">→</div><div class="fs"><b>Обучен модел</b></div><div class="fa">→</div><div class="fs"><b>Нови данни</b><span>нова снимка</span></div><div class="fa">→</div><div class="fs"><b>Резултат</b><span>предположение за вида</span></div></div>
      <p class="note">Резултатът е <b>предположение</b>, а не сигурен факт – той се основава само на закономерностите, открити в данните.</p></div>
    </div>
  </div>
</section>

<section class="band" id="neprozrachni">
  <div class="wrap">
    <h2>4. Защо някои модели са непрозрачни?</h2>
    <div class="grid2" style="margin-top:12px">
      <div><p>Съвременните модели се обучават с огромни количества данни и откриват много сложни връзки между тях – често милиони. Затова понякога дори специалистите не могат да обяснят стъпка по стъпка защо моделът е решил, че на снимката има куче.</p>
      <p>Това се нарича <b>непрозрачност на модела</b> („черна кутия“). Моделът дава отговор, но не и ясно обяснение как е стигнал до него.</p>
      <p>Непрозрачността е сериозен проблем, когато от отговора зависи нещо важно – здравето, сигурността, образованието, работата на човек или достъпът му до услуги. Тогава резултатите трябва да се проверяват внимателно от хора.</p></div>
      <div class="vs"><div class="side g"><b>Прозрачно решение</b><span>„Отказ, защото липсва документ Х“ – ясно е какво да поправим</span></div><div class="neq">≠</div><div class="side v"><b>Черна кутия</b><span>„Отказ“ – без обяснение защо</span></div></div>
    </div>
  </div>
</section>

<section class="band alt" id="senzori">
  <div class="wrap">
    <h2>5. Данни от сензори</h2>
    <p>Телефоните, часовниците и гривните за фитнес имат <b>сензори</b>, които непрекъснато записват данни. Щракни върху сензор, за да видиш какво измерва и за какво може да се използва.</p>
    <div class="sensors" style="margin-top:14px">
      <div class="snlist" id="snList"></div>
      <div class="snphone" aria-hidden="true"><svg viewBox="0 0 120 210"><rect x="10" y="5" width="100" height="200" rx="16" fill="#1f2937"/><rect x="17" y="18" width="86" height="174" rx="8" fill="#f8fafc"/><g id="snIc"></g></svg></div>
      <div class="snout card" id="snOut"></div>
    </div>
    <div class="grid2" style="margin-top:16px">
      <div><p>При дълго използване много устройства събират огромни набори от данни. С тях се обучават системи за разпознаване на реч, прогнозиране на движението (например в навигацията) и анализ на физическата активност.</p></div>
      <div class="card"><h3>Преди да се използват данните, се проверява дали</h3><ul><li>са събрани по законен начин и със съгласие;</li><li>личните данни са защитени;</li><li>наборът е достатъчно разнообразен и представителен;</li><li>не съдържат грешки или пропуски.</li></ul></div>
    </div>
  </div>
</section>

<section class="band" id="model">
  <div class="wrap">
    <h2>Обучи модел сам</h2>
    <p class="muted">Плодовете се различават по два признака: <b>размер</b> (хоризонтално) и <b>колко са жълти</b> (вертикално). Добави примери с етикети, натисни „Обучи“ – моделът (метод „най-близки съседи“) оцветява полето според това на кой клас прилича всяка точка. После го провери с нови плодове.</p>
    <div class="sim" style="margin-top:14px">
      <div><svg id="knn" viewBox="0 0 400 300" style="width:100%;background:#fff;border:1px solid var(--line);border-radius:14px;cursor:crosshair;touch-action:manipulation" role="img" aria-label="Поле за обучение"></svg></div>
      <div>
        <p><b>1. Избери етикет и щракай в полето:</b></p>
        <div class="row"><label class="chk"><input type="radio" name="kc" value="0" checked> <span class="dot" style="background:#dc2626"></span> ябълка</label><label class="chk"><input type="radio" name="kc" value="1"> <span class="dot" style="background:#eab308"></span> лимон</label></div>
        <p><b>2. Обучи и провери с тестови данни:</b></p>
        <div class="row"><button type="button" class="btn" id="kTrain">Обучи</button><button type="button" class="btn ghost" id="kTest">Тест с 10 нови плода</button></div>
        <div class="row" style="margin-top:8px"><button type="button" class="btn ghost" id="kBias">Само ябълки</button><button type="button" class="btn ghost" id="kClr">Изчисти</button></div>
        <div class="fbk ok" id="kOut" aria-live="polite">Примери: 0</div>
        <p class="note">Натисни „Само ябълки“: какво предсказва моделът, когато в данните почти няма лимони? Така изглеждат <b>непредставителните</b> тренировъчни данни.</p>
      </div>
    </div>
    <h3 style="margin-top:22px">Стъпка по стъпка: обучи модел в Teachable Machine</h3>
    <div class="walk" data-walk="tm" data-title="Модел, който разпознава жестове"></div>
  </div>
</section>

<section class="band alt" id="zadachi">
  <div class="wrap">
    <h2>Практически задачи</h2>
    <div class="task"><div class="num">1</div><div class="b"><h3>За обучение или за проверка?</h3><p>Обучава се модел, който разпознава нежелани имейли (спам). Подготвени са 10 000 писма, за всяко от които е отбелязано „спам“ или „не е спам“, и още 1000 писма, които не са използвани в обучението. После отговорите на модела за тези 1000 писма се сравняват с верните.</p><p>Кои са тренировъчните данни и кои – тестовите? Защо не е достатъчно моделът да се провери само с писмата, от които е учил?</p><button class="btn ghost tg" type="button" aria-expanded="false">Покажи отговора</button><div class="ans" hidden><p><b>Тренировъчни</b> са 10 000-те отбелязани писма, <b>тестови</b> – 1000-те, които моделът не е виждал. Ако го проверим със същите писма, ще видим колко добре ги е запомнил, а не дали се справя с нови – а точно новите писма идват всеки ден.</p></div></div></div>
    <div class="task"><div class="num">2</div><div class="b"><h3>Какви проблеми могат да възникнат?</h3><p>Работете по групи. За всяка ситуация определете какъв е проблемът в тренировъчните данни.</p><div id="clsProb"></div></div></div>
    <div class="task"><div class="num">3</div><div class="b"><h3>Можем ли да се доверим на отговора?</h3><p>Чатбот отговаря: <i>„Първият компютър е създаден през 1995 г. и е използван главно за достъп до интернет.“</i></p><p>Звучи ли убедително? Има ли грешка? Как бихте проверили? Бихте ли използвали отговора в училищна задача без проверка?</p><button class="btn ghost tg" type="button" aria-expanded="false">Покажи отговора</button><div class="ans" hidden><p>Звучи уверено, но е <b>грешно</b>. Първите електронни компютри (например ENIAC) са създадени през 40-те години на XX век, а интернет за масова употреба се появява много по-късно. Проверка: учебник, енциклопедия, сайт на музей или университет. Отговор без проверка не трябва да се използва – чатботът може да „измисли“ факти.</p></div></div></div>
    <div class="task"><div class="num">4</div><div class="b"><h3>Човек или чатбот?</h3><p>Кой трябва да вземе окончателното решение във всяка ситуация?</p><div id="clsWho"></div><p class="note">Където решението засяга здравето, оценката или работата на човек, отговорността е на хората.</p></div></div>
  </div>
</section>

<section class="band" id="obobshtenie">
  <div class="wrap">
    <div class="remember"><h3>Обобщение</h3><ul>
      <li>При машинното обучение моделът открива закономерности в много примери, вместо да получи готови правила.</li>
      <li>С тренировъчните данни моделът се учи, а с тестовите – се проверява с примери, които не е виждал.</li>
      <li>Резултатите зависят от данните: те трябва да са достатъчно, верни, разнообразни и свързани със задачата.</li>
      <li>Непрозрачните модели дават отговор без ясно обяснение – при важни решения резултатът се проверява от човек.</li>
      <li>Сензорите в устройствата събират данни, които се използват за обучение, но личните данни трябва да бъдат защитени.</li>
    </ul></div>
  </div>
</section>

<section class="band alt" id="vaprosi">
  <div class="wrap">
    <h2>Въпроси и задачи</h2>
    <ol class="qs" style="margin-top:12px">
      <li>Какво е машинно обучение?<details><summary>Покажи отговора</summary><p>Подход, при който системата открива закономерности в много примери и ги използва, за да обработва нови данни.</p></details></li>
      <li>По какво се различават тренировъчните и тестовите данни?<details><summary>Покажи отговора</summary><p>С тренировъчните моделът се учи. Тестовите не участват в обучението и служат за проверка дали моделът се справя с нови примери.</p></details></li>
      <li>Как качеството на данните влияе на модела?<details><summary>Покажи отговора</summary><p>Ако данните са малко, грешни или еднообразни, моделът научава грешни или непълни закономерности и греши при нови случаи.</p></details></li>
      <li>Какво означава, че един модел е непрозрачен?<details><summary>Покажи отговора</summary><p>Че не може ясно да се обясни защо е дал определен отговор – вижда се само резултатът.</p></details></li>
      <li>Защо отговорите на чатбот трябва да се проверяват?<details><summary>Покажи отговора</summary><p>Защото може да съдържат грешки или измислена информация, представени убедително.</p></details></li>
      <li>Какви правила трябва да спазвате, когато работите с чатбот?<details><summary>Покажи отговора</summary><p>Не споделяйте лични данни и пароли; проверявайте фактите в надеждни източници; не предавайте чужд текст като свой; помнете, че решението и отговорността са ваши.</p></details></li>
    </ol>
  </div>
</section>
'''
JS = r'''
/* ябълки */
(()=>{const C={g:'#4ade80',y:'#facc15',r:'#ef4444'},N={g:'зелена',y:'жълта',r:'червена'};
 const T={only:{n:'Само зелени',s:['g','g','g','g','g','g']},mix:{n:'Зелени, жълти и червени',s:['g','y','r','g','y','r']}};let tr=null;
 const ap=c=>`<svg viewBox="0 0 40 40" class="ap"><circle cx="20" cy="22" r="15" fill="${C[c]}" stroke="#0003"/><path d="M20 8q2-6 7-6" stroke="#7c4a1e" stroke-width="2.5" fill="none"/><ellipse cx="26" cy="7" rx="5" ry="2.5" fill="#16a34a"/></svg>`;
 const $=i=>document.getElementById(i);
 $('apTrain').innerHTML=Object.entries(T).map(([k,v])=>`<button type="button" class="btn ghost" data-k="${k}">${v.n}</button>`).join('');
 $('apTest').innerHTML=['r','y','g'].map(c=>`<button type="button" class="btn ghost" data-c="${c}">${ap(c)} ${N[c]}</button>`).join('');
 $('apTrain').querySelectorAll('button').forEach(b=>b.onclick=()=>{tr=b.dataset.k;$('apTrain').querySelectorAll('button').forEach(x=>x.className=x==b?'btn':'btn ghost');$('apSet').innerHTML=T[tr].s.map(ap).join('');$('apOut').className='lamp';$('apOut').textContent='Моделът е обучен. Покажи му нова ябълка.'});
 $('apTest').querySelectorAll('button').forEach(b=>b.onclick=()=>{const c=b.dataset.c,o=$('apOut');if(!tr){o.textContent='Първо избери тренировъчни данни.';return}
  const known=T[tr].s.includes(c);o.className='lamp '+(known?'ok':'bad');
  o.textContent=known?`Предсказание: ${N[c]} ябълка – вярно. Моделът е виждал такива примери.`:`Предсказание: зелена ябълка – грешно! Моделът никога не е виждал ${N[c]} ябълка и я „нагласява“ към единственото, което познава.`});})();
/* сензори */
(()=>{const S=[["Местоположение","GPS приемник","къде се намира устройството","навигация, прогноза за задръствания","M12 21s-6-5.5-6-10a6 6 0 0 1 12 0c0 4.5-6 10-6 10zM12 13a2 2 0 1 0 0-4 2 2 0 0 0 0 4"],
 ["Движение и ориентация","акселерометър, жироскоп","накъде и колко бързо се движи и как е обърнато","броене на стъпки, завъртане на екрана, игри","M12 3v18M3 12h18M12 3l-3 3M12 3l3 3M12 21l-3-3M12 21l3-3M3 12l3-3M3 12l3 3M21 12l-3-3M21 12l-3 3"],
 ["Звук и изображение","микрофон, камера","глас, звуци, снимки, видео","разпознаване на реч, разпознаване на лица и предмети","M12 3a3 3 0 0 0-3 3v6a3 3 0 0 0 6 0V6a3 3 0 0 0-3-3zM5 11a7 7 0 0 0 14 0M12 18v3"],
 ["Осветеност","светлинен сензор","колко светло е наоколо","автоматична яркост на екрана, нощен режим","M12 7a5 5 0 1 0 0 10 5 5 0 0 0 0-10zM12 1v2M12 21v2M4.2 4.2l1.4 1.4M18.4 18.4l1.4 1.4M1 12h2M21 12h2M4.2 19.8l1.4-1.4M18.4 5.6l1.4-1.4"],
 ["Пулс и активност","оптичен сензор в часовника","сърдечен ритъм, сън, натоварване","анализ на тренировки, предупреждение при необичаен пулс","M3 12h4l2-5 4 10 2-5h6"]];
 const $=i=>document.getElementById(i);
 $('snList').innerHTML=S.map((s,i)=>`<button type="button" class="btn ghost" data-i="${i}"><svg class="ln" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="${s[4]}"/></svg> ${s[0]}</button>`).join('');
 const show=i=>{const s=S[i];$('snList').querySelectorAll('button').forEach(b=>b.className=+b.dataset.i==i?'btn':'btn ghost');
  $('snIc').innerHTML=S.map((x,j)=>`<g transform="translate(${30+(j%2)*36} ${40+Math.floor(j/2)*44})"><rect x="-4" y="-4" width="32" height="32" rx="8" fill="${j==i?'#0b5cad':'#e2e8f0'}"/><path d="${x[4]}" fill="none" stroke="${j==i?'#fff':'#475569'}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></g>`).join('');
  $('snOut').innerHTML=`<h3>${s[0]}</h3><p><b>Сензор:</b> ${s[1]}</p><p><b>Записва:</b> ${s[2]}</p><p><b>Използва се за:</b> ${s[3]}</p>`};
 $('snList').querySelectorAll('button').forEach(b=>b.onclick=()=>show(+b.dataset.i));show(0)})();
/* k-NN */
(()=>{const svg=document.getElementById('knn');let pts=[],trained=false,tests=[];
 const C=['#dc2626','#eab308'];
 const fr=(x,y,c,r)=>c?`<ellipse cx="${x}" cy="${y}" rx="${r*1.15}" ry="${r*.85}" fill="${C[1]}" stroke="#854d0e" stroke-width="1.5"/>`:`<circle cx="${x}" cy="${y}" r="${r}" fill="${C[0]}" stroke="#7f1d1d" stroke-width="1.5"/>`;
 const pred=(x,y)=>{if(!pts.length)return -1;const k=Math.min(3,pts.length);const d=pts.map(p=>[(p.x-x)**2+(p.y-y)**2,p.c]).sort((a,b)=>a[0]-b[0]).slice(0,k);const s=d.reduce((a,b)=>a+b[1],0);return s*2>k?1:0};
 const out=t=>document.getElementById('kOut').textContent=t;
 function draw(){let g='';
  if(trained){for(let x=5;x<400;x+=10)for(let y=5;y<300;y+=10){const c=pred(x,y);g+=`<rect x="${x-5}" y="${y-5}" width="10" height="10" fill="${C[c]}" opacity=".14"/>`}}
  g+=`<text x="200" y="294" text-anchor="middle" font-size="12" fill="#666">размер →</text><text x="12" y="150" font-size="12" fill="#666" transform="rotate(-90 12 150)" text-anchor="middle">жълто →</text>`;
  g+=pts.map(p=>fr(p.x,p.y,p.c,8)).join('');
  g+=tests.map(t=>`<circle cx="${t.x}" cy="${t.y}" r="12" fill="#fff" stroke="${t.ok?'#16a34a':'#dc2626'}" stroke-width="3"/>`+fr(t.x,t.y,t.p,6)).join('');
  svg.innerHTML=g;out(`Примери: ${pts.length} (ябълки ${pts.filter(p=>!p.c).length}, лимони ${pts.filter(p=>p.c).length})`+(trained?' · моделът е обучен':''))}
 svg.addEventListener('click',e=>{const r=svg.getBoundingClientRect(),x=(e.clientX-r.left)*400/r.width,y=(e.clientY-r.top)*300/r.height;pts.push({x,y,c:+document.querySelector('[name=kc]:checked').value});tests=[];draw()});
 document.getElementById('kTrain').onclick=()=>{if(pts.length<2){out('Добави поне по няколко примера от двата вида.');return}trained=true;tests=[];draw()};
 document.getElementById('kTest').onclick=()=>{if(!trained){out('Първо обучи модела.');return}tests=[];let ok=0;
  for(let i=0;i<10;i++){const c=i%2,x=c?60+Math.random()*180:150+Math.random()*220,y=c?20+Math.random()*100:170+Math.random()*110;const p=pred(x,y);tests.push({x,y,p,ok:p==c});if(p==c)ok++}
  draw();out(`Тест: ${ok} от 10 верни – точност ${ok*10}%. Зелен кръг – вярно, червен – грешка.`)};
 document.getElementById('kBias').onclick=()=>{pts=[];for(let i=0;i<14;i++)pts.push({x:150+Math.random()*220,y:170+Math.random()*110,c:0});pts.push({x:150,y:60,c:1});trained=true;tests=[];draw()};
 document.getElementById('kClr').onclick=()=>{pts=[];trained=false;tests=[];draw()};
 [[300,230,0],[260,250,0],[340,200,0],[220,210,0],[120,60,1],[90,90,1],[160,50,1],[140,100,1]].forEach(([x,y,c])=>pts.push({x,y,c}));draw()})();
const br=(url,inner)=>`<div class="app"><div class="bar"><i></i><i></i><i></i><span class="url">${url}</span></div>${inner}</div>`;
const tm=(inner)=>br("teachablemachine.withgoogle.com/train",inner);
const cls=(n,cnt,h='')=>`<div class="src ${h}" style="margin:8px 0;display:flex;justify-content:space-between;align-items:center"><b>${n}</b><span class="muted">${cnt} примера</span><span class="pill2">Уебкамера</span></div>`;
MK.walk("tm",[
 {t:"Нов проект",m:br("teachablemachine.withgoogle.com",`<div style="padding:24px;display:flex;gap:14px;flex-wrap:wrap"><div class="src hot nohand" style="width:180px;text-align:center"><b>Image Project</b><br><span class="muted">изображения</span></div><div class="src" style="width:180px;text-align:center">Audio Project<br><span class="muted">звук</span></div><div class="src" style="width:180px;text-align:center">Pose Project<br><span class="muted">поза</span></div></div>`),c:"Натисни <b>Get Started</b> → <b>Image Project</b> → <b>Standard image model</b>."},
 {t:"Класове",m:tm(`<div style="padding:18px;max-width:420px">${cls('Палец нагоре',0,'hot nohand')}${cls('Длан',0)}${cls('Победа',0)}<span class="pill2">+ Add a class</span></div>`),c:"Преименувай <b>Class 1</b> и <b>Class 2</b> и добави трети клас (<b>Add a class</b>). Всеки клас е един етикет."},
 {t:"Тренировъчни данни",m:tm(`<div style="padding:18px">${cls('Палец нагоре',64)}${cls('Длан',58)}${cls('Победа',61)}<span class="pri hot nohand">Hold to Record</span></div>`),c:"Натисни <b>Webcam</b> и задръж <b>Hold to Record</b>. Движи ръката, сменяй ъгъла и фона – разнообразните примери правят модела по-добър. Поне 50 примера на клас."},
 {t:"Обучение",m:tm(`<div style="padding:30px;text-align:center"><span class="pri hot nohand" style="font-size:16px">Train Model</span><p class="muted" style="margin-top:14px">Обучение… 23 / 50 епохи. Не затваряй раздела.</p></div>`),c:"Натисни <b>Train Model</b>. Обучението става в браузъра и трае до минута."},
 {t:"Проверка с нови данни",m:tm(`<div style="padding:18px"><div class="hrow" style="font-size:14px"><span style="width:110px">Палец</span><i style="width:4%;background:#f97316;height:14px"></i><em>4%</em></div><div class="hrow" style="font-size:14px"><span style="width:110px">Длан</span><i style="width:7%;background:#3b82f6;height:14px"></i><em>7%</em></div><div class="hrow" style="font-size:14px"><span style="width:110px">Победа</span><i style="width:80%;background:#22c55e;height:14px"></i><em>89%</em></div></div>`),c:"В <b>Preview</b> покажи жест – виждаш вероятностите за всеки клас. Пробвай с друг човек и друг фон: това са <b>тестови данни</b>. Познава ли моделът?"}]);
IT.classify("clsProb",{cats:["Непредставителни данни","Грешни етикети","Твърде малко данни"],items:[
 ["Модел за птици е обучен само със снимки, направени през деня.",0,"Вечер и при лошо време ще греши – липсват такива примери."],
 ["Част от снимките на кучета са отбелязани като „котка“.",1,"Моделът научава грешни връзки."],
 ["Модел за разпознаване на говор е обучен със записи на петима души.",2,"Няма да разбира други гласове, акценти и скорост на говорене."]]});
IT.classify("clsWho",{cats:["Чатботът може да помогне, човекът решава","Решава само човек"],items:[
 ["Заглавие на училищна презентация",0,"Можем да поискаме идеи и да изберем."],["План на текст",0,""],["Превод на кратко съобщение",0,"Проверяваме смисъла."],
 ["Поставяне на медицинска диагноза",1,"Отговорност на лекаря."],["Оценка на ученик",1,"Отговорност на учителя."],["Дали човек да бъде назначен на работа",1,"Засяга живота на човек."]]});
'''
QUIZ = [
 ["Какво е машинно обучение?",["Програмистът записва всички правила","Системата открива закономерности в много примери","Компютърът се учи да чете като човек","Ръчно въвеждане на данни"],1,""],
 ["С кои данни се учи моделът?",["Тестови","Тренировъчни","Лични","Случайни"],1,""],
 ["За какво служат тестовите данни?",["За обучение","За проверка с примери, които моделът не е виждал","За реклама","За изтриване на грешки"],1,""],
 ["Модел е обучен само със зелени ябълки. Какво ще каже за червена ябълка?",["Червена ябълка","Зелена ябълка – грешно","Не е ябълка, а круша","Ще откаже да отговори"],1,"Не е виждал червени ябълки."],
 ["Кое НЕ е изискване към тренировъчните данни?",["Да са достатъчно","Да са верни","Да са разнообразни","Да са само от един източник"],3,""],
 ["Какво е непрозрачен модел?",["Модел без данни","Модел, при който не може ясно да се обясни защо е дал отговора","Модел, който винаги греши","Модел без интернет"],1,""],
 ["Модел разпознава почти перфектно тренировъчните примери, но греши при нови. Какво се е случило?",["Запомнил е примерите, вместо да открие общите закономерности","Има твърде много тестови данни","Работи отлично","Тестовите данни са грешни"],0,""],
 ["Кой сензор измерва движението на телефона?",["Микрофон","Акселерометър","Светлинен сензор","GPS"],1,""],
 ["Кое трябва да се провери преди използване на данни от сензори?",["Дали са събрани законно и личните данни са защитени","Дали телефонът е нов","Цветът на устройството","Нищо"],0,""],
 ["Чатбот твърди, че първият компютър е създаден през 1995 г. Какво трябва да направите?",["Да го използвате веднага","Да проверите в надежден източник","Да питате друг чатбот и да спрете","Нищо – чатботите не грешат"],1,"Фактът е грешен."]]
