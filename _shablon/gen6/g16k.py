from g6 import *
# Коледна работилница – празнична задача за последната седмица преди ваканцията (след урок 16).
# Отделна страница, за да се изпраща на учениците и да работят само по нея.
CUR = 19
TAG = "Празнична задача · Работа с графични изображения · 6 клас"
DESC = "Празнична задача за последната седмица преди ваканцията – рисуваш коледна украса пиксел по пиксел, правиш картичка в Paint, записваш я в различни формати и сравняваш."
BIG = "🎄"
WORDS = ["Пиксел", "PNG", "JPG", "BMP", "Paint", "Картичка"]
SECTIONS = [
 ("pikseli", "Коледен пиксел-арт", f'''{goal("Празнична седмица на компютъра", "До ваканцията остава една седмица – време е за празнична работа! Ще нарисуваш коледна украса пиксел по пиксел, ще направиш картичка в <b>Paint</b> и ще провериш наученото за пикселите и файловите формати: кой файл е най-голям, къде изчезва прозрачният фон и защо снимките са JPG.", ("1–2 учебни часа", "индивидуално или по двама", "браузър и Paint"))}
<div style="margin-top:26px"></div>
<p>Всяко квадратче е <b>един пиксел</b>. Шаблоните са <b>за оцветяване</b> – имат само черен контур, а цветовете избираш ти. Започни от шаблон (елха, снежен човек, подарък, звезда, камбанка, свещ, джинджифилово човече, шапка, чорап, снежинка, бастунче, ръкавица) оцвети го с <b>Запълване с цвят</b> и добави свои детайли – или нарисувай своя украса на празно платно: шейна, елен, ангелче, къщичка в снега. С <b>Запълване с цвят</b> оцветяваш наведнъж цяла област – като кофичката в Paint. Платното <b>32 × 32</b> има четири пъти повече пиксели от <b>16 × 16</b> – рисунката е по-фина и пикселите личат по-малко. За точно рисуване увеличи с <b>лупата</b>.</p>
{box("pa")}
<div class="grid2" style="margin-top:14px"><div>
{card("gr", "Изтегли и сравни", ol("Избери размер на файла (<b>Увеличен ×4</b> е добър за картичката) и изтегли рисунката като <b>PNG</b>, <b>JPG</b> и <b>BMP</b>.", "Отвори трите файла. Какво стана с прозрачния фон в JPG и в BMP?", "Във File Explorer сравни размерите. Кой файл е най-голям? Кой е най-малък?", "Изтегли PNG и в размер <b>Голям ×10</b>. Колко пъти по-голям е файлът?", "Изтегли рисунката веднъж с <b>Гладки ръбове</b> и веднъж с <b>Квадратни пиксели</b>. Увеличи двата файла – къде личат пикселите?"))}
</div><div>
{card("or", "Помисли", "<p>Платното е само 32 × 32 = 1024 пиксела (или 16 × 16 = 256) и има няколко цвята с големи еднакви области. Затова <b>PNG</b> я компресира много добре, без да губи нищо. <b>BMP</b> пази всеки пиксел поотделно, а <b>JPG</b> е направен за снимки – при рисунки с остри ръбове често е по-голям от PNG и около ръбовете се появяват петънца. Лупата само увеличава рисунката на екрана – файлът остава същият.</p>")}
</div></div>'''),
 ("kartichka", "Коледна картичка в Paint", f'''<p>Направи картичка за някого от семейството или за съученик. Използвай фигури, запълване, спрей за снега и текст.</p>
<div class="k6box obrazec" style="text-align:center"><div class="lb">Образец – така може да изглежда картичката</div>
<canvas id="obrazec" width="800" height="600" style="width:100%;max-width:640px;height:auto;border-radius:10px;display:block;margin:0 auto;-webkit-user-select:none;user-select:none;-webkit-touch-callout:none" aria-label="Образец на коледна картичка с воден знак"></canvas>
<p class="note" style="margin-top:10px">Образецът е само за идея и има <b>воден знак</b> – не се приема като твоя работа. Направи своя картичка: с други цветове, своя украса и свой поздрав.</p></div>
<div class="grid2" style="margin-top:14px"><div>
{card("bl", "Стъпки", ol("Отвори <b>Paint</b>. С <b>Ctrl + E</b> (Свойства на изображението) задай размер <b>800 × 600 пиксела</b>.", "<b>Запълване с цвят</b> (кофичката) – оцвети небето в тъмносиньо.", "<b>Фигури</b> → Овал – бели снежни преспи; Триъгълник – елха. Запълни ги с цвят.", "<b>Четки</b> → Спрей (въздушна четка) в бяло – падащ сняг. Добави звезди и луна.", "Инструментът <b>А</b> (Текст) – напиши поздрав: „Весела Коледа!“ или „Честита Нова година!“.", "Сложи своя пиксел-арт: <b>Постави → Постави от…</b> (Paste from) → <code>koleda.png</code>. Включи <b>Избиране → Прозрачна селекция</b> (Transparent selection), за да не се вижда бял правоъгълник около него."))}
</div><div>
{card("gr", "Запиши в три формата", ol("<b>Файл → Запиши като</b> → <b>PNG картина</b> – <code>kartichka-ime.png</code>.", "Отново <b>Запиши като</b> → <b>JPEG картина</b> – <code>kartichka-ime.jpg</code>.", "Отново → <b>BMP картина</b> (24-битова) – <code>kartichka-ime.bmp</code>.", "Във File Explorer (изглед <b>Подробности</b>) попълни таблицата в тетрадката.") + table(["Файл", "Размер на файла", "Как изглежда?"], [['<span style="white-space:nowrap">kartichka-ime.png</span>', "", ""], ['<span style="white-space:nowrap">kartichka-ime.jpg</span>', "", ""], ['<span style="white-space:nowrap">kartichka-ime.bmp</span>', "", ""]]) + "<p>Кой файл ще изпратиш по Viber или имейл? Защо?</p>")}
</div></div>
{tip("Пиши имената на файловете на латиница и без интервали – така ще се отварят на всеки компютър и телефон. Увеличи картичката с <b>лупата</b> в Paint до 800 % – виждат се пикселите на снега и буквите.")}'''),
 ("format", "Кой формат за празничния файл?", f'''<p>Подреди файловете за коледния базар и празника на класа в най-подходящия формат.</p>
{box("cls2")}'''),
 ("bonus", "За бързите – по желание", f'''<div class="grid">
{card("rd", "Анимирана картичка (GIF)", "<p>Направи в Paint 3–4 <b>кадъра</b>: една и съща картина, но снежинките (или звездата на елхата) са на различни места. Запиши ги като <code>kadar1.png</code>, <code>kadar2.png</code>… В <b>PowerPoint</b> сложи всеки кадър на отделен слайд и избери <b>Файл → Експортиране → Създаване на анимиран GIF</b>. Защо за анимацията не става JPG?</p>")}
{card("bl", "Векторна снежинка", "<p>В <b>PowerPoint</b> или <b>Word</b>: <b>Вмъкване → Фигури</b> – направи снежинка от линии или звезда. Увеличи я много – остава гладка, защото е <b>векторна</b>. Направи екранна снимка, постави я в Paint и увеличи с лупата – какво виждаш сега?</p>")}
{card("gr", "Украса за класната стая", "<p>Изтегли своя пиксел-арт като PNG и го отпечатай голям – по един лист на ученик. Залепете ги един до друг: става пикселна гирлянда или „витраж“ на прозореца. Колко пиксела има общо, ако сте 24 ученици?</p>")}
</div>'''),
 ("izlozhba", "Изложба на картичките", f'''<p>Последния час преди ваканцията подредете картичките на екрана (или ги отпечатайте) и гласувайте за най-празничната, най-смешната и най-изобретателната. Провери своята работа:</p>
{table(["Проверка", "Да / Не"], [["Картичката е 800 × 600 пиксела и има поздрав", ""], ["Използвани са поне три инструмента: запълване, фигури, спрей, текст", ""], ["Пиксел-артът е поставен без бял правоъгълник около него", ""], ["Картичката е записана като PNG, JPG и BMP, с имена на латиница", ""], ["В тетрадката са записани размерите на трите файла и кой е най-подходящ за изпращане", ""]])}'''),
]
JS = '''K6.pixart("pa");
IT.classify("cls2",{cats:["JPG","PNG","GIF","SVG"],items:[["Снимка на семейството до елхата",0,"Снимка – JPG дава малък файл с добро качество."],["Шапка на Дядо Коледа, която ще се слага върху снимки (прозрачен фон)",1,"PNG пази прозрачния фон."],["Картичка с падащи снежинки, които се движат",2,"GIF поддържа анимация."],["Лого на коледния базар – за малка значка и за голям плакат",3,"Векторно – увеличава се без загуба на качество."],["Пиксел-арт елха с 5 цвята",1,"Малко цветове и големи еднакви области – PNG я пази без загуба и с малък размер."],["30 снимки от коледното тържество за сайта на училището",0,"JPG – малки файлове, зареждат се бързо."],["Мигаща звезда за бутон „Весели празници!“",2,"GIF – кратка анимация."],["Снежинка, отпечатана върху тениска с големи размери",3,"Векторна – остава гладка при всякакъв размер."]]});'''
JS += '''
/* образец на картичката: рисува се в браузъра, водният знак е част от самата картинка */
(()=>{const cv=document.getElementById("obrazec");if(!cv)return;const c=cv.getContext("2d"),W=800,H=600,T=Math.PI*2;
  let r=11;const rnd=()=>(r=(r*16807)%2147483647)/2147483647;
  const circ=(x,y,R,f)=>{c.beginPath();c.arc(x,y,R,0,T);c.fillStyle=f;c.fill()};
  const glow=(x,y,R,col)=>{const g=c.createRadialGradient(x,y,0,x,y,R);g.addColorStop(0,col);g.addColorStop(1,"rgba(0,0,0,0)");c.fillStyle=g;c.fillRect(x-R,y-R,2*R,2*R)};
  /* небе */
  const sky=c.createLinearGradient(0,0,0,H);sky.addColorStop(0,"#070f33");sky.addColorStop(.55,"#1e3a8a");sky.addColorStop(1,"#3b5bb5");c.fillStyle=sky;c.fillRect(0,0,W,H);
  c.globalAlpha=.25;const au=c.createLinearGradient(0,60,W,200);au.addColorStop(0,"rgba(45,212,191,0)");au.addColorStop(.5,"rgba(45,212,191,.9)");au.addColorStop(1,"rgba(167,139,250,0)");
  c.fillStyle=au;c.beginPath();c.moveTo(0,170);c.bezierCurveTo(200,60,420,230,800,90);c.lineTo(800,150);c.bezierCurveTo(420,280,200,120,0,230);c.fill();c.globalAlpha=1;
  for(let i=0;i<110;i++){const x=rnd()*W,y=rnd()*360,R=rnd()*1.6+.4;if(R>1.6)glow(x,y,R*5,"rgba(254,249,195,.5)");circ(x,y,R,"#fef9c3")}
  /* луна */
  glow(680,92,110,"rgba(254,243,199,.35)");circ(680,92,44,"#fef3c7");[[665,80,8],[692,105,6],[695,74,4],[668,108,3]].forEach(([x,y,R])=>circ(x,y,R,"rgba(217,200,150,.5)"));
  /* далечни хълмове с къщички */
  c.fillStyle="#c7d7f0";c.beginPath();c.moveTo(0,400);c.bezierCurveTo(150,330,300,360,420,375);c.bezierCurveTo(560,390,680,330,800,360);c.lineTo(800,600);c.lineTo(0,600);c.fill();
  const house=(x,y,s,wall)=>{c.fillStyle=wall;c.fillRect(x,y,s,s*.75);c.fillStyle="#7f1d1d";c.fillRect(x+s*.68,y-s*.45,s*.14,s*.3);
    c.fillStyle="#f8fafc";c.beginPath();c.moveTo(x-s*.12,y+2);c.lineTo(x+s/2,y-s*.5);c.lineTo(x+s*1.12,y+2);c.fill();
    c.fillStyle="#fde68a";glow(x+s*.3,y+s*.35,s*.5,"rgba(253,230,138,.5)");c.fillStyle="#fde68a";c.fillRect(x+s*.18,y+s*.22,s*.24,s*.22);c.fillRect(x+s*.58,y+s*.22,s*.24,s*.22);
    c.strokeStyle="rgba(226,232,240,.6)";c.lineWidth=3;c.beginPath();c.moveTo(x+s*.75,y-s*.5);c.bezierCurveTo(x+s*.6,y-s*.8,x+s,y-s*.9,x+s*.85,y-s*1.2);c.stroke()};
  house(415,360,40,"#b45309");house(482,352,34,"#9a3412");house(540,342,46,"#78350f");
  /* преден сняг */
  const sn=c.createLinearGradient(0,430,0,H);sn.addColorStop(0,"#ffffff");sn.addColorStop(1,"#dbe7fb");c.fillStyle=sn;
  c.beginPath();c.moveTo(0,470);c.bezierCurveTo(180,420,330,480,470,455);c.bezierCurveTo(600,432,720,470,800,450);c.lineTo(800,600);c.lineTo(0,600);c.fill();
  /* голяма елха с гирлянд */
  const tree=(x,y,s,lights)=>{c.fillStyle="#5b2a0b";c.fillRect(x-s*.07,y,s*.14,s*.2);
    for(let k=0;k<4;k++){const t=y-k*s*.24,w=s*(.62-k*.13);const g=c.createLinearGradient(x-w,0,x+w,0);g.addColorStop(0,"#14532d");g.addColorStop(.5,"#16a34a");g.addColorStop(1,"#14532d");
      c.fillStyle=g;c.beginPath();c.moveTo(x-w,t);for(let j=0;j<=6;j++)c.lineTo(x-w+j*w/3,t+(j%2?8:0));c.lineTo(x,t-s*.42);c.closePath();c.fill();
      c.fillStyle="#f8fafc";c.beginPath();c.moveTo(x-w*.55,t-s*.1);c.quadraticCurveTo(x,t-s*.16,x+w*.5,t-s*.12);c.quadraticCurveTo(x,t-s*.1,x-w*.55,t-s*.1);c.fill();
      if(lights){c.strokeStyle="#fde68a";c.lineWidth=1.5;c.beginPath();c.moveTo(x-w*.85,t-4);c.quadraticCurveTo(x,t+14,x+w*.85,t-s*.08);c.stroke();
        for(let j=0;j<7;j++){const u=j/6,px=(1-u)*(1-u)*(x-w*.85)+2*u*(1-u)*x+u*u*(x+w*.85),py=(1-u)*(1-u)*(t-4)+2*u*(1-u)*(t+14)+u*u*(t-s*.08),cl=["#f87171","#fde047","#60a5fa","#f472b6"][j%4];glow(px,py,10,cl+"aa");circ(px,py,3,cl)}}}
    if(lights)[[-.3,.05,"#dc2626"],[.28,-.02,"#2563eb"],[-.12,-.3,"#f59e0b"],[.18,-.5,"#db2777"],[-.25,-.6,"#7c3aed"],[.05,-.12,"#e11d48"],[.3,-.33,"#facc15"],[-.05,-.72,"#2563eb"]].forEach(([dx,dy,cl])=>{
      const bx=x+dx*s,by=y+dy*s;circ(bx,by,s*.04,cl);circ(bx-s*.012,by-s*.012,s*.012,"rgba(255,255,255,.8)")});
    const sy=y-s*1.15;glow(x,sy,s*.3,"rgba(253,224,71,.55)");c.fillStyle="#facc15";c.beginPath();for(let i=0;i<10;i++){const a=-Math.PI/2+i*Math.PI/5,rr=i%2?s*.045:s*.11;c.lineTo(x+Math.cos(a)*rr,sy+Math.sin(a)*rr)}c.fill()};
  tree(205,470,260,true);tree(70,490,120,false);tree(372,470,90,false);
  /* снежен човек */
  const sm=(x,y)=>{circ(x,y,46,"#f8fafc");circ(x,y-62,34,"#f8fafc");circ(x,y-112,25,"#f8fafc");c.strokeStyle="#cbd5e1";c.lineWidth=2;[[x,y,46],[x,y-62,34],[x,y-112,25]].forEach(([a,b,R])=>{c.beginPath();c.arc(a,b,R,.3,2.8);c.stroke()});
    c.fillStyle="#1f2937";c.fillRect(x-24,y-140,48,7);c.fillRect(x-16,y-176,32,38);c.fillStyle="#dc2626";c.fillRect(x-16,y-147,32,6);
    circ(x-9,y-118,3,"#1f2937");circ(x+9,y-118,3,"#1f2937");c.fillStyle="#f97316";c.beginPath();c.moveTo(x,y-112);c.lineTo(x+22,y-108);c.lineTo(x,y-105);c.fill();
    [-8,-3,2,7].forEach((d,i)=>circ(x-10+i*6.5,y-97+Math.abs(d)/3,1.8,"#1f2937"));
    c.fillStyle="#dc2626";c.fillRect(x-28,y-90,56,11);c.fillRect(x+10,y-84,11,32);c.fillStyle="#fde047";c.fillRect(x+10,y-62,11,4);
    [y-55,y-38,y-20].forEach(b=>circ(x,b,4,"#1f2937"));c.strokeStyle="#5b2a0b";c.lineWidth=4;c.beginPath();c.moveTo(x-32,y-66);c.lineTo(x-70,y-96);c.moveTo(x-58,y-86);c.lineTo(x-66,y-104);
    c.moveTo(x+32,y-66);c.lineTo(x+72,y-88);c.moveTo(x+60,y-82);c.lineTo(x+72,y-100);c.stroke()};
  sm(670,500);
  /* подаръци */
  const gift=(x,y,w,h,b,rb)=>{c.fillStyle=b;c.fillRect(x,y,w,h);c.fillStyle="rgba(0,0,0,.12)";c.fillRect(x+w*.6,y,w*.4,h);c.fillStyle=rb;c.fillRect(x+w/2-5,y,10,h);c.fillRect(x,y+h*.35,w,8);
    c.beginPath();c.ellipse(x+w/2-10,y-6,11,7,-.5,0,T);c.ellipse(x+w/2+10,y-6,11,7,.5,0,T);c.fill()};
  gift(280,500,60,48,"#dc2626","#fde047");gift(345,515,44,34,"#2563eb","#f8fafc");gift(250,528,34,26,"#16a34a","#f472b6");
  /* снежинки */
  const flake=(x,y,R)=>{c.strokeStyle="rgba(255,255,255,.9)";c.lineWidth=R>10?2:1.3;for(let k=0;k<6;k++){const a=k*Math.PI/3,ex=x+Math.cos(a)*R,ey=y+Math.sin(a)*R;c.beginPath();c.moveTo(x,y);c.lineTo(ex,ey);
    const mx=x+Math.cos(a)*R*.6,my=y+Math.sin(a)*R*.6;c.moveTo(mx,my);c.lineTo(mx+Math.cos(a+.6)*R*.3,my+Math.sin(a+.6)*R*.3);c.moveTo(mx,my);c.lineTo(mx+Math.cos(a-.6)*R*.3,my+Math.sin(a-.6)*R*.3);c.stroke()}};
  [[430,60,16],[560,170,10],[350,140,8],[760,230,12],[60,120,14],[300,300,9],[730,400,10],[470,420,7]].forEach(f=>flake(...f));
  c.fillStyle="rgba(255,255,255,.8)";for(let i=0;i<700;i++){const R=rnd()*1.6+.6;c.fillRect(rnd()*W,rnd()*H*.8,R,R)}
  /* гирлянд горе */
  c.strokeStyle="#14532d";c.lineWidth=3;c.beginPath();for(let k=0;k<4;k++){c.moveTo(k*200+20,24);c.quadraticCurveTo(k*200+120,74,k*200+220,24)}c.stroke();
  for(let k=0;k<4;k++)for(let j=1;j<6;j++){const u=j/6,px=(1-u)*(1-u)*(k*200+20)+2*u*(1-u)*(k*200+120)+u*u*(k*200+220),py=(1-u)*(1-u)*24+2*u*(1-u)*74+u*u*24,cl=["#ef4444","#facc15","#22d3ee","#f472b6","#a3e635"][(j+k)%5];
    glow(px,py+8,16,cl+"88");c.fillStyle="#334155";c.fillRect(px-3,py,6,5);c.fillStyle=cl;c.beginPath();c.ellipse(px,py+11,5,8,0,0,T);c.fill()}
  /* поздрав */
  c.textAlign="center";c.save();c.shadowColor="rgba(250,204,21,.8)";c.shadowBlur=18;c.fillStyle="#fde68a";c.font="italic bold 66px Georgia,serif";c.fillText("Весела Коледа!",545,232);c.restore();
  c.fillStyle="#f8fafc";c.font="italic 28px Georgia,serif";c.fillText("и щастлива Нова 2027 година!",545,278);
  c.strokeStyle="rgba(253,230,138,.8)";c.lineWidth=2;c.beginPath();c.moveTo(400,298);c.lineTo(690,298);c.stroke();circ(545,298,5,"#dc2626");
  /* рамка с имел */
  c.strokeStyle="#facc15";c.lineWidth=6;c.strokeRect(10,10,W-20,H-20);c.strokeStyle="#b91c1c";c.lineWidth=2;c.strokeRect(20,20,W-40,H-40);
  const holly=(x,y,f)=>{c.fillStyle="#15803d";[[-1,-.3],[1,-.3]].forEach(([d,a])=>{c.save();c.translate(x,y);c.rotate(a*d+(f||0));c.beginPath();c.ellipse(d*16,0,16,7,0,0,T);c.fill();c.restore()});[[-4,3],[4,3],[0,-4]].forEach(([dx,dy])=>circ(x+dx,y+dy,5,"#dc2626"))};
  holly(34,34);holly(W-34,34);holly(34,H-34);holly(W-34,H-34);
  /* воден знак */
  c.save();c.translate(W/2,H/2);c.rotate(-Math.PI/7);c.font="bold 40px Inter,Arial,sans-serif";c.textAlign="center";
  for(let y=-420;y<=420;y+=210)for(let x=-840;x<=840;x+=560){const t="ОБРАЗЕЦ · IT Зона",o=y/210%2?280:0;c.lineWidth=3;c.strokeStyle="rgba(0,0,0,.25)";c.strokeText(t,x+o,y);c.fillStyle="rgba(255,255,255,.38)";c.fillText(t,x+o,y)}
  c.restore();
  c.fillStyle="rgba(220,38,38,.88)";c.fillRect(0,H-46,W,46);c.fillStyle="#fff";c.font="bold 22px Inter,Arial,sans-serif";c.fillText("ОБРАЗЕЦ – не се предава като своя работа",W/2,H-16);
  ["contextmenu","dragstart"].forEach(ev=>cv.addEventListener(ev,e=>e.preventDefault()));
})();'''
