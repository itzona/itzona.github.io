from gen import *
CUR = 6
# ---------- интерактивни елементи (l07lk.py), преглед, обобщение, упражнения ----------
from l06lk import orig, ORIG
from l13lk import dg
from l07lk import W, CSS as LKCSS, js as lkjs
CFS = [["=COUNTIF($C$2:$C$7;C2)=1", "dup"], ["=ISNUMBER(C2)", "num"]]
SIM_VAL = W("lk-val", k="val", title="Дневник – колона C", col="Оценка", L="C", rows=["6", "5", "7", "4", "0", "5"], cfs=CFS, h="Симулатор: Data → Data Validation",
  a=dict(allow="whole", op="between", v1="2", v2="6", style="stop", ttl="Грешна оценка", msg="Оценката е цяло число от 2 до 6.", inp="Въведете оценка от 2 до 6"))
BL = [["Продукт", "Брой", "Цена", "Стойност"], ["Тетрадка", "10", "2.50", ""], ["Химикалка", "5", "1.20", ""], ["Папка", "2", "3.80", ""], ["", "", "Общо:", ""]]
BLF = {"1,3": "=B2*C2", "2,3": "=B3*C3", "3,3": "=B4*C4", "4,3": "=SUM(D2:D4)"}
SIM_PROT = W("lk-prot", k="prot", title="Бланка за поръчка", data=BL, f=BLF, h="Симулатор: заключени клетки и Protect Sheet")
SIM_LVL = W("lk-lvl", k="lvl", title="Какво може друг човек", h="Симулатор: нивата на защита")

def ovc(c, name, full, what, q, d):
    return (f'<div class="lk-ov {c}">{d}<h3><code class="fnl">{name}</code></h3><p class="lk-ovo">{ORIG[name][1]}</p><p class="lk-ovf">{full}</p><p>{what}</p>'
            f'<dl><dt>Въпрос</dt><dd>{q}</dd></dl></div>')
OBZOR = ("obzor", "Преглед", "Защита на данните – преглед",
  "Четири нива на защита – от „да не се въведе грешна оценка“ до „файлът да не се отваря без парола“. Всяко пази различно нещо и не замества другите.",
  '<div class="lk-ovs">' +
  ovc("gr", "Data Validation", "кои стойности се приемат", "Правило за клетките: цяло число 2–6, списък, дължина 10 знака, формула. Грешката изобщо не влиза в таблицата.", "Как да не може да се въведе оценка 7?",
      dg(["GGGGG", "GGoGG", "GGGGG", "....."])) +
  ovc("or", "Protect Sheet", "клетките и формулите", "Заключените (Locked) клетки не могат да се променят. Клетките за попълване първо се отключват.", "Как да не се изтрие формулата в бланката?",
      dg(["oooyy", "oooyy", "oooyy", "....."])) +
  ovc("bl", "Protect Workbook", "листовете", "Листовете не могат да се трият, преименуват, местят или показват скрити. Клетките не са защитени.", "Как да не изчезне лист „Цени“?",
      dg(["bbbbb", "b...b", "bbbbb", "....."])) +
  ovc("pu", "Encrypt with Password", "целият файл", "Без паролата файлът не се отваря – съдържанието е шифровано. За лични данни.", "Как файлът със заплати да не се отвори от чужд?",
      dg(["ooooo", "o...o", "ooooo", "....."])) +
  '</div>' +
  '<h3 style="margin-top:28px">Откъде идват имената</h3><p>Командите и полетата в прозорците са на английски:</p>' +
  orig("Data Validation", "Allow", "Whole number", "Decimal", "List", "Text length", "Custom", "Input Message", "Error Alert", "Stop", "Warning", "Information", "Circle Invalid Data") +
  orig("Locked", "Hidden", "Protect Sheet", "Unprotect Sheet", "Allow Edit Ranges", "Protect Workbook", "Encrypt with Password", "Mark as Final", "Read-only", "GDPR") +
  '<h3 style="margin-top:28px">Как се избира защита – 4 въпроса</h3>' +
  '<div class="lk-steps4">'
  '<div style="--c:#059669"><b>1. Грешни стойности?</b><span><b>Data Validation</b> – правило за клетката и съобщение Stop. За старите грешки – Circle Invalid Data.</span></div>'
  '<div style="--c:#ea580c"><b>2. Изтрити формули?</b><span>Отключете клетките за попълване (махнете <b>Locked</b>), скрийте формулите (<b>Hidden</b>), после <b>Protect Sheet</b>.</span></div>'
  '<div style="--c:#2563eb"><b>3. Изтрити листове?</b><span><b>Protect Workbook</b> (Structure) – пази листовете, не клетките.</span></div>'
  '<div style="--c:#7c3aed"><b>4. Чужд човек?</b><span><b>Encrypt with Password</b> – без паролата файлът не се отваря. Защитата на лист не е тайна.</span></div></div>')

OBOB = ("obobshtenie", "Обобщение", "Обобщение: видовете защита",
  "Всички защити от урока на едно място – какво пазят и какво не.",
  '<div class="lk-cmp">' + table(["Защита", "Превод", "Какво пази", "Какво НЕ пази", "Къде в Excel"], [
    ["<b>Data Validation</b>", ORIG["Data Validation"][1], "клетката от грешни стойности (Stop)", "не проверява вече въведеното и поставеното с Paste", "Data → Data Validation"],
    ["<b>Circle Invalid Data</b>", ORIG["Circle Invalid Data"][1], "– (само показва грешките)", "не ги поправя", "Data → Data Validation ▼"],
    ["<b>Locked + Protect Sheet</b>", ORIG["Protect Sheet"][1], "заключените клетки и формулите", "отключените клетки, листовете, файла", "Ctrl+1 → Protection; Review → Protect Sheet"],
    ["<b>Hidden</b>", ORIG["Hidden"][1], "формулата да не се вижда (при защитен лист)", "стойността в клетката", "Ctrl+1 → Protection"],
    ["<b>Allow Edit Ranges</b>", ORIG["Allow Edit Ranges"][1], "области с отделни пароли", "–", "Review → Allow Edit Ranges"],
    ["<b>Protect Workbook</b>", ORIG["Protect Workbook"][1], "листовете: триене, преименуване, местене", "клетките", "Review → Protect Workbook"],
    ["<b>Encrypt with Password</b>", ORIG["Encrypt with Password"][1], "целия файл от отваряне", "след отваряне – нищо (комбинирайте)", "File → Info → Protect Workbook"],
    ["<b>Mark as Final</b>", ORIG["Mark as Final"][1], "– (само предупреждава)", "всеки натиска Edit Anyway", "File → Info → Protect Workbook"]]) + '</div>' +
  card("bl", "Да не се объркаме", "<ul>"
    "<li>Отметката <b>Locked</b> сама не прави нищо – действа едва след <b>Protect Sheet</b>. По подразбиране всички клетки са Locked.</li>"
    "<li>Ако защитите листа, преди да отключите клетките за попълване, никой не може да пише и в тях.</li>"
    "<li><b>Warning</b> и <b>Information</b> не спират грешката – само <b>Stop</b>.</li>"
    "<li>Data Validation не проверява стойности, въведени преди правилото – за тях е Circle Invalid Data.</li>"
    "<li>Защитата на лист пази от грешки, не от опитен човек. Тайното се пази с <b>Encrypt with Password</b>.</li></ul>"))

PROV = ("proverka", "Упражнения с проверка", "Упражнения с проверка",
  "Задайте настройките и натиснете „Провери отговора“. Симулаторът показва какво ще се случи в Excel – и при верен, и при грешен отговор.",
  '<h3 class="lk-grp">Коя защита?</h3>' +
  W("lk-e1", k="pick", title="Коя защита ще ползвате?", q="Щракнете върху командата за всеки случай.",
    tools=["Data Validation", "Protect Sheet", "Protect Workbook", "Encrypt with Password", "Circle Invalid Data"], qs=[
    ["В колоната с оценки да не може да се въведе 7.", 0, "Правило Whole number 2–6 и Stop."],
    ["Колегите попълват бланката, но не трябва да изтриват формулите.", 1, "Отключвате полетата за попълване и защитавате листа."],
    ["Никой да не може да изтрие или преименува лист „Цени“.", 2, "Защитава структурата – листовете."],
    ["Файл със заплати не трябва да се отваря от чужд човек.", 3, "Без паролата файлът не се отваря."],
    ["В стара таблица вече има оценки 0 и 9 – трябва бързо да ги намерите.", 4, "Огражда с червено стойностите, които не отговарят на правилото."],
    ["В колона „Клас“ да се избира от падащ списък.", 0, "Allow: List и Source."]]) +
  '<h3 class="lk-grp">Data Validation</h3>' +
  W("lk-e2", k="val", ex=True, title="Дневник – колона C", col="Оценка", L="C", rows=["5", "6", "4"], cfs=CFS,
    a=dict(allow="any", style="warning"), goal=dict(allow="whole", op="between", v1="2", v2="6", style="stop", msg=True), tests=["2", "6", "4", "7", "1", "5.5", "отличен"],
    q="Задача: В колоната да се приемат само цели числа от 2 до 6. Грешна стойност да не може да се въведе и да излиза ваше съобщение.", okmsg="Whole number, between 2 и 6, Stop и съобщение.") +
  W("lk-e3", k="val", ex=True, title="Ученици – колона D", col="ЕГН", L="D", rows=["0841011234", "0852023456"], cfs=CFS,
    a=dict(allow="whole", op="between", v1="1", v2="9999999999"), goal=dict(allow="len", op="equal", v1="10"), tests=["0841011234", "084101123", "08410112345", "9912319999"],
    q="Задача: ЕГН трябва да има точно 10 знака – нито повече, нито по-малко.", okmsg="Text length, equal to 10. (Колоната е Text, за да не се губи нулата.)") +
  W("lk-e4", k="val", ex=True, title="Ученици – колона B", col="Клас", L="B", rows=["11а", "11б"], cfs=CFS,
    a=dict(allow="any"), goal=dict(allow="list", src="11а;11б;11в"), tests=["11а", "11б", "11в", "12а", "11г"],
    q="Задача: В колоната да се избира от падащ списък с класовете 11а, 11б и 11в.", okmsg="List, Source: 11а;11б;11в.") +
  W("lk-e5", k="val", ex=True, title="Регистрация – колона A", col="Имейл", L="A", rows=["ani@abv.bg", "boris@abv.bg", "vik@abv.bg"],
    cfs=[["=COUNTIF(A2:A7;A2)=1", "duprel"], ["=COUNTIF($A$2:$A$7;A2)=1", "dup"], ["=ISNUMBER(A2)", "num"], ["=LEN(A2)=10", "len10"]],
    a=dict(allow="custom", cf="0"), goal=dict(allow="custom", cf="1"), tests=["ani@abv.bg", "new@abv.bg", "vik@abv.bg"],
    q="Задача: Един имейл да не може да се въведе два пъти. Изберете вярната формула – опитайте да въведете ani@abv.bg с всяка.",
    okmsg="Областта трябва да е абсолютна ($A$2:$A$7). С A2:A7 при всеки следващ ред тя се мести надолу и не вижда имейлите над него.") +
  '<h3 class="lk-grp">Защита на лист</h3>' +
  W("lk-e6", k="prot", ex=True, title="Бланка за поръчка", data=BL, f=BLF, goal=dict(unl=["1,1", "2,1", "3,1"], hid=["1,3", "2,3", "3,3", "4,3"], prot=True, selL=False),
    q="Задача: Клиентът попълва само колона „Брой“ (B2:B4). Отключете само тези клетки, скрийте формулите в колона D, забранете избирането на заключени клетки и защитете листа.",
    okmsg="Само B2:B4 са отключени, формулите са Hidden, листът е защитен – с Tab се минава само през полетата за попълване.") +
  '<h3 class="lk-grp">Нивата на защита</h3>' +
  W("lk-e7", k="lvl", ex=True, title="Какво може друг човек", goal=dict(book=True, enc=True),
    q="Задача: Колегите могат да пишат навсякъде в клетките, но не трябва да трият или преименуват листове. Файлът не трябва да се отваря от чужд човек.", okmsg="Protect Workbook + Encrypt with Password. Protect Sheet би спрял писането.") +
  W("lk-e8", k="lvl", ex=True, title="Какво може друг човек", goal=dict(sheet=True),
    q="Задача: Всеки трябва да може да отвори файла и да попълни жълтите клетки, но формулите да не могат да се променят.", okmsg="Само Protect Sheet – жълтите клетки са отключени."))

L = dict(
 desc="Как да не позволим на никого (и на себе си по погрешка) да изтрие формула, да въведе грешна стойност или да отвори файл с лични данни.",
 big="🔒",
 words=["Protect Sheet", "Locked", "Парола", "Data Validation", "🔒", "Read-only"],
 bg=["🔒", "🔑", "Protect Sheet", "Protect Workbook", "Locked", "Hidden", "Password", "Data Validation", "1–6", "Encrypt", "Read-only", "Allow Edit Ranges", "Stop", "Warning"],
 sections=[
 ("niva", "Нива на защита", "Защо и на какви нива", "Защитата пази данните от <b>случайни грешки</b> (изтрита формула), от <b>грешно въвеждане</b> (оценка 8) и от <b>непозволен достъп</b> (заплати, ЕГН). В Excel има няколко нива – всяко пази различно нещо.",
  table(["Ниво", "Какво пази", "Къде"], [["Проверка на данните", "въвеждат се само позволени стойности", "Data → Data Validation"], ["Заключени клетки + защита на лист", "клетки и формули не могат да се променят", "Review → Protect Sheet"], ["Защита на работна книга", "листовете не могат да се добавят, трият, преименуват, скриват", "Review → Protect Workbook"], ["Парола за отваряне", "файлът не може да се отвори без парола (криптиране)", "File → Info → Protect Workbook → Encrypt with Password"], ["Само за четене", "отваря се, но промените не се записват в оригинала", "File → Save As → Tools → General Options"]]) + '<h3 style="margin-top:26px">Изпробвайте: какво пази всяка защита</h3><p>Включвайте защитите и вижте какво може да направи човек, който получи файла: ✔ може, ✘ не може, ! само предупреждение.</p>' + SIM_LVL),
 ("validation", "Проверка на данните", "Проверка на данните (Data Validation)", "Ограничава какво може да се въведе в клетка. Първата защита – грешката изобщо не стига до таблицата.",
  grid(
   card("gr", "Настройки (Settings)", "<p><b>Allow:</b></p><ul><li><b>Whole number</b> – цяло число, напр. между 1 и 6;</li><li><b>Decimal</b> – дробно, напр. 2.00…6.00;</li><li><b>List</b> – от падащ списък;</li><li><b>Date</b> – дата в интервал;</li><li><b>Text length</b> – дължина, напр. ЕГН точно 10 знака;</li><li><b>Custom</b> – по формула.</li></ul>"),
   card("or", "Съобщения", "<p><b>Input Message</b> – подсказка, когато клетката е избрана: „Въведете оценка от 2 до 6“.</p><p><b>Error Alert</b> – при грешна стойност:</p><ul><li><b>Stop</b> – не позволява въвеждането;</li><li><b>Warning</b> – пита „Продължаване?“;</li><li><b>Information</b> – само съобщава.</li></ul>"),
   card("bl", "Custom – с формула", fx("=COUNTIF($A$2:$A$500; A2)=1", "не позволява повтарящ се номер/имейл") + fx("=ISNUMBER(B2)", "само числа") + fx("=B2<=C2", "отстъпката да не е по-голяма от цената")),
  ) + '<h3 style="margin-top:26px">Изпробвайте: Data Validation</h3><p>Задайте правилото в прозореца и въведете стойност в C8. Сменете Style – Stop, Warning, Information – и вижте разликата. Circle Invalid Data огражда старите грешки.</p>' + SIM_VAL + ex("Пример: дневник с проверки", sheet([["Ученик", "Клас (списък ▼)", "Оценка (2–6)", "Дата"], ["Ани", "11а", "6", "12.11.2026"], ["Борис", "11б", ("7 ✘", "r"), "15.11.2026"]]) + "<p>За C2:C30: Allow <b>Whole number</b>, between <b>2</b> and <b>6</b>, Error Alert <b>Stop</b> – стойността 7 не се приема. <b>Circle Invalid Data</b> (Data Validation ▼) огражда с червено старите грешни стойности.</p>")),
 ("list", "Защита на лист", "Заключени клетки и защита на лист", "По подразбиране <b>всички</b> клетки са маркирани като заключени (Locked), но това действа едва след <b>Protect Sheet</b>. Затова редът е: първо отключваме клетките за попълване, после защитаваме листа.",
  mid(card("gr", "Стъпки", "<ol><li>Маркирайте клетките, които потребителят ТРЯБВА да попълва (напр. B2:B20).</li><li><kbd>Ctrl</kbd>+<kbd>1</kbd> → раздел <b>Protection</b> → махнете отметката <b>Locked</b> → OK.</li><li>(По желание) маркирайте клетките с формули → Protection → <b>Hidden</b> – формулата няма да се вижда в лентата.</li><li><b>Review → Protect Sheet</b> → парола (по желание) → изберете какво е позволено (Select unlocked cells, Format cells, Sort, Use AutoFilter…) → OK.</li></ol>" + tip("Махане на защитата: Review → <b>Unprotect Sheet</b> (иска паролата). Загубена парола трудно се възстановява – запишете я!"))) +
  grid(
   card("bl", "Allow Edit Ranges", "<p>Review → <b>Allow Edit Ranges</b> – различни области с различни пароли. Пример: учителят по математика редактира колона „Математика“, а учителят по БЕЛ – колона „БЕЛ“.</p>"),
   card("or", "Защита на работната книга", "<p>Review → <b>Protect Workbook</b> (Structure) – не могат да се добавят, трият, местят, преименуват или показват скрити листове. Самите клетки <b>не</b> са защитени – за тях е Protect Sheet.</p>"),
   card("rd", "Парола за файла", "<p>File → Info → <b>Protect Workbook → Encrypt with Password</b>. Без паролата файлът не може да се отвори – подходящо за лични данни (ЕГН, заплати, здравни данни).</p><p>Mark as Final – файлът се отваря само за четене (лесно се маха, само предупреждение).</p>"),
  ) + '<h3 style="margin-top:26px">Изпробвайте: Locked, Hidden и Protect Sheet</h3><p>Маркирайте клетки, махнете Locked или сложете Hidden, защитете листа и опитайте да промените формула или да пишете в колона „Брой“.</p>' + SIM_PROT + ex("Пример: бланка за поръчка", "<p>В бланката клиентът попълва само <b>Код</b> и <b>Брой</b> (отключени, жълти клетки). Цената, стойността и общата сума са формули – заключени и скрити. Листът е защитен с позволено само „Select unlocked cells“ – с <kbd>Tab</kbd> курсорът прескача само между полетата за попълване.</p>")),
 ("drugi", "Други мерки", "Други мерки за сигурност на данните", "Защитата в Excel е само част от грижата за данните.",
  grid(
   card("gr", "Резервни копия", "<p>Правилото <b>3-2-1</b>: 3 копия, на 2 различни носителя, 1 извън дома/офиса (облак). Version History в OneDrive връща стара версия на файла.</p>"),
   card("bl", "Лични данни (GDPR)", "<p>Таблици с ЕГН, адреси, телефони се пазят с парола и се дават само на хора, които имат нужда. Когато е възможно – премахнете или скрийте личните колони преди споделяне.</p>"),
   card("rd", "Ограничения", "<p>Защитата на лист <b>не е криптиране</b> – тя пази от случайни промени, но не от опитен потребител. За истинска тайна – парола за отваряне на файла.</p>"),
  )),
 ],
 tasks=[
  task("В C2:C30 се въвеждат оценки. Позволете само цели числа от 2 до 6 и покажете съобщение „Оценката е от 2 до 6“ при грешка.", "Data Validation – Whole number, Error Alert", "<p>Маркирайте C2:C30 → Data → Data Validation → Settings: Allow <b>Whole number</b>, between, Minimum 2, Maximum 6 → Error Alert: Style <b>Stop</b>, Error message „Оценката е от 2 до 6“ → OK.</p>"),
  task("Направете в колона B падащ списък с „Да“ и „Не“ без отделна област.", "Source може да е написан с ;", "<p>Data Validation → Allow: <b>List</b> → Source: <code>Да;Не</code> (при английски настройки <code>Да,Не</code>).</p>"),
  task("ЕГН трябва да е точно 10 знака. Каква проверка ползвате?", "Text length", "<p>Allow: <b>Text length</b> → equal to → 10. (Форматирайте колоната като Text, за да не се губят водещите нули.)</p>"),
  task("Не позволявайте един и същ имейл да се въведе два пъти в A2:A500. Напишете формулата за Custom.", "COUNTIF да е 1", "=COUNTIF($A$2:$A$500; A2)=1"),
  task("Защитихте листа, но вече никой не може да попълва и полетата за въвеждане. Каква стъпка е пропусната?", "Locked", "<p>Преди Protect Sheet трябваше да маркирате клетките за попълване → <kbd>Ctrl</kbd>+<kbd>1</kbd> → Protection → да махнете <b>Locked</b>.</p>"),
  task("Как да скриете формулите, така че при защитен лист да не се виждат в лентата за формули?", "Hidden", "<p>Маркирайте клетките с формули → <kbd>Ctrl</kbd>+<kbd>1</kbd> → Protection → отметка <b>Hidden</b> → после Review → Protect Sheet.</p>"),
  task("Колегите не трябва да изтриват или преименуват листовете в книгата, но могат да пишат в клетките. Коя защита?", "", "<p>Review → <b>Protect Workbook</b> (Structure). Листовете остават незащитени.</p>"),
  task("Файл със заплати трябва да не може да се отвори от външен човек. Какво правите?", "", "<p>File → Info → Protect Workbook → <b>Encrypt with Password</b> и задавате силна парола.</p>"),
  task("В стара таблица вече има въведени грешни оценки (например 0 и 9). Как да ги откриете бързо, след като добавите проверка 2–6?", "Circle Invalid Data", "<p>Data → Data Validation ▼ → <b>Circle Invalid Data</b> – грешните стойности се ограждат с червено.</p>"),
 ],
 quiz=[
  ("Какво трябва да направите, за да действа отметката Locked?", ["нищо", "да защитите листа (Protect Sheet)", "да запишете файла", "да скриете листа"], 1, "Locked действа само при защитен лист."),
  ("По подразбиране клетките в Excel са:", ["отключени", "заключени (Locked), но листът не е защитен", "скрити", "защитени с парола"], 1, "Всички са Locked, но защитата не е включена."),
  ("Кой вид Error Alert НЕ позволява грешна стойност?", ["Stop", "Warning", "Information", "Input Message"], 0, "Stop блокира въвеждането."),
  ("Как се създава падащ списък?", ["Data Validation → Allow: List", "Insert → List", "Home → Format", "Review → List"], 0, "Allow: List и Source."),
  ("Какво пази Protect Workbook (Structure)?", ["клетките", "листовете от добавяне, триене, преименуване", "файла от отваряне", "формулите"], 1, "Защитава структурата на книгата."),
  ("Кое прави файла невъзможен за отваряне без парола?", ["Protect Sheet", "Encrypt with Password", "Hidden", "Mark as Final"], 1, "Криптиране с парола."),
  ("Какво прави отметката Hidden при защитен лист?", ["скрива клетката", "скрива формулата в лентата за формули", "скрива листа", "скрива реда"], 1, "Стойността се вижда, формулата – не."),
  ("Проверка „Text length = 10“ е подходяща за:", ["оценка", "ЕГН", "дата", "цена"], 1, "ЕГН има точно 10 цифри."),
  ("Как се откриват вече въведени невалидни стойности?", ["Find", "Circle Invalid Data", "Sort", "Clear"], 1, "Огражда ги с червено."),
  ("Защитата на лист е:", ["криптиране", "защита от случайни промени, не истинско криптиране", "антивирус", "резервно копие"], 1, "Тя пази от грешки, не от опитен нарушител."),
 ],
)

# ---------- нагледно в Excel ----------
addto(L, "validation", '<div class="grid2">' + dlg("Data Validation", [("Allow:", "Whole number ▾", True), ("Data:", "between ▾"), ("Minimum:", "2", True), ("Maximum:", "6", True), ("☑ Ignore blank", )], tabs=["Settings", "Input Message", "Error Alert"], tabon="Settings", cap="Раздел Settings: какво е позволено") +
   dlg("Data Validation", [("☑ Show error alert after invalid data is entered", True), ("Style:", "⛔ Stop ▾", True), ("Title:", "Грешна оценка"), ("Error message:", "Оценката е цяло число от 2 до 6.", True)], tabs=["Settings", "Input Message", "Error Alert"], tabon="Error Alert", cap="Раздел Error Alert: какво съобщение да излиза") + '</div>', first=True)
addto(L, "list", '<div class="grid2">' + dlg("Format Cells", [("☐ Locked", True), ("☐ Hidden", ), ("html", "<small>Locking cells or hiding formulas has no effect until you protect the worksheet (Review tab, Protect Sheet button).</small>")], tabs=["Number", "Alignment", "Font", "Border", "Fill", "Protection"], tabon="Protection", cap="Стъпка 1: клетките за попълване → Ctrl+1 → Protection → махнете Locked") +
   dlg("Protect Sheet", [("☑ Protect worksheet and contents of locked cells", ), ("Password to unprotect sheet:", "••••••", True), ("#Allow all users of this worksheet to:", ), ("☐ Select locked cells", ), ("☑ Select unlocked cells", True), ("☐ Format cells", ), ("☐ Insert rows", ), ("☐ Delete rows", ), ("☐ Sort", ), ("☐ Use AutoFilter", )], cap="Стъпка 2: Review → Protect Sheet") + '</div>', first=True)
addto(L, "list", xl([["Бланка за поръчка", "", "", ""], ["Код", "Брой", "Цена", "Стойност"], [("P02", "y"), ("10", "y"), "1.20", "12.00"], [("", "y"), ("", "y"), "", ""], ["", "", "Общо:", "12.00"]], sel="D3", fbar="", tab="Review", hi="Protect Sheet", file="Бланка.xlsx",
   cap="Жълтите клетки са отключени – там клиентът пише. Колоните „Цена“ и „Стойност“ са формули, заключени и с отметка Hidden: при защитен лист лентата за формули е празна."))

# ---------- файл за практика ----------
import random
R = random.Random(77)
ceni = [["Код", "Продукт", "Цена"]] + [[f"P{i:02d}", n, p] for i, (n, p) in enumerate([("Тетрадка", 2.5), ("Химикалка", 1.2), ("Молив", 0.6), ("Папка", 3.8), ("Флумастери", 6.5), ("Ножица", 4.2), ("Лепило", 2.3), ("Коректор", 3.4)], 1)]
bl = [["Код", "Брой", "Продукт", "Цена", "Стойност"]]
for i in range(2, 12):
    bl.append([None, None, f'=IF(A{i}="","",VLOOKUP(A{i},Цени!$A$2:$C$9,2,FALSE))', f'=IF(A{i}="","",VLOOKUP(A{i},Цени!$A$2:$C$9,3,FALSE))', f'=IF(A{i}="","",B{i}*D{i})'])
bl.append([None, None, None, "Общо:", "=SUM(E2:E11)"])
NM = ["Ани", "Борис", "Вики", "Галин", "Деси", "Емил", "Жана", "Зарко", "Ива", "Йоан", "Калина", "Лъчо", "Мария", "Никола", "Олга", "Петър", "Рая", "Стефан", "Теди", "Цвети"]
dn = [["Ученик", "Клас", "Оценка"]]
for n in NM: dn.append([n, R.choice(["11а", "11б", "11в"]), R.choice([2, 3, 4, 5, 6, 5, 6, 4])])
for i in R.sample(range(1, 21), 4): dn[i][2] = R.choice([0, 7, 9, 1])
for i in R.sample(range(1, 21), 2): dn[i][1] = "12а"
badg = sum(1 for r in dn[1:] if not 2 <= r[2] <= 6)
badc = sum(1 for r in dn[1:] if r[1] not in ("11а", "11б", "11в"))
L["file"] = dict(name="urok-7-zashtita.xlsx", title="Бланка за поръчка и дневник с грешки", about="Бланката има готови формули, които взимат цените от лист „Цени“.",
 sheets=[dict(name="Бланка", rows=bl, fill={"A2:B11": "FFF3C4"}), dict(name="Цени", rows=ceni, fmt={"C2:C9": "0.00"}), dict(name="Дневник", rows=dn)],
 tasks=[
  task("Лист „Бланка“: въведете в A2 код P03 и брой 5. Какво се появява в C2:E2 и в E12?", "", "<p>C2: Молив, D2: 0.6, E2: <b>3</b>, а E12 (Общо): <b>3</b>.</p>"),
  task("Лист „Бланка“: позволете в B2:B11 само цели числа от 1 до 100 със съобщение при грешка, а в A2:A11 – падащ списък с кодовете от лист „Цени“.", "Data Validation; Source: =Цени!$A$2:$A$9", "<p>B2:B11 → Whole number, between 1 and 100, Error Alert Stop. A2:A11 → List, Source <code>=Цени!$A$2:$A$9</code>.</p>"),
  task("Лист „Бланка“: отключете само жълтите клетки A2:B11, скрийте формулите в C:E и защитете листа с парола. Опитайте да изтриете формула в E5 – какво става?", "Ctrl+1 → Protection; Review → Protect Sheet", "<p>Excel показва съобщение, че клетката е защитена. Формулите не се виждат в лентата за формули, а в жълтите клетки може да се пише.</p>"),
  task("Лист „Дневник“: добавете проверка за оценки 2–6 в C2:C21 и използвайте Circle Invalid Data. Колко оценки са оградени?", "Data → Data Validation ▼ → Circle Invalid Data", f"<p><b>{badg}</b> оценки (стойности извън 2–6).</p>"),
  task("Лист „Дневник“: направете колона „Клас“ с падащ списък 11а, 11б, 11в и намерете невалидните класове.", "Source: 11а;11б;11в", f"<p>B2:B21 → List → Source <code>11а;11б;11в</code> → Circle Invalid Data → <b>{badc}</b> клетки (12а).</p>"),
  task("Защитете структурата на книгата, така че листът „Цени“ да не може да бъде изтрит или преименуван. Проверете с десен бутон върху листа.", "", "<p>Review → <b>Protect Workbook</b> → Structure. Командите Delete и Rename в менюто на листа стават сиви.</p>"),
  task("Запишете копие на файла с парола за отваряне.", "", "<p>File → Info → Protect Workbook → <b>Encrypt with Password</b> → въведете и потвърдете паролата → запишете. При следващо отваряне Excel иска паролата.</p>"),
 ])

L["sections"].insert(0, OBZOR)
L["sections"].append(OBOB)
L["sections"].append(PROV)
L["css"] = L.get("css", "") + LKCSS
import fxclick
L["css"] += fxclick.CSS
L["js"] = lkjs() + fxclick.JS
