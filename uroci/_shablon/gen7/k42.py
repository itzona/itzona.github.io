from g7 import *
import json
# Празнична задача в раздел „Компютърна презентация“: анимирана коледна картичка в PowerPoint.
# Примерното решение се рисува и анимира в браузъра (SVG + Web Animations) – функцията XC в JS отдолу.
CUR = 42
TAG = "Празнична задача · Компютърна презентация · 7 клас"
DESC = "Един слайд, който „оживява“, щом се пусне като презентация: нощно небе, заснежена елха, мигащи лампички, падащ сняг и поздрав накрая. Картичката тръгва сама и може да се изпрати като видео."
BIG = ('<svg class="ln" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
       '<path d="M12 2l1 2h2l-1.6 1.3.6 2L12 6l-2 1.3.6-2L9 4h2z"/><path d="M12 7l-4 5h2.5L7 16h3l-4 4h12l-4-4h3l-3.5-4H16z"/><path d="M11 20v2h2v-2"/></svg>')
WORDS = ["Анимация", "Пулсиране", "Път на движение", "С предишния", "WordArt", "Видео"]

# ---------- примерното решение: обектите и анимациите им ----------
COL = ["#ef4444", "#facc15", "#38bdf8", "#f472b6", "#fb923c", "#a3e635"]
LP = [(300, 152), (284, 196), (318, 222), (242, 282), (348, 268), (296, 306), (230, 346), (366, 340), (206, 398), (272, 372), (334, 396), (398, 384)]
LIGHTS = [dict(x=x, y=y, c=COL[i % 6], dur=1.0, dl=[0, 0.25, 0.5][i % 3]) for i, (x, y) in enumerate(LP)]
SX = [40, 110, 175, 250, 330, 410, 480, 545, 610, 680, 745, 815, 880, 935]
SD = [6, 4.5, 7, 5, 8, 5.5, 6.5, 4, 7.5, 5, 6, 4.5, 7, 5.5]
SL = [0, 1.5, 0.5, 2.5, 1, 3, 0.5, 2, 1.5, 0, 2.5, 1, 3, 2]
SR = [6, 8, 5, 7, 9, 6, 7, 5, 8, 6, 9, 5, 7, 6]
SNOW = [dict(x=x, r=SR[i], dur=SD[i], dl=SL[i]) for i, x in enumerate(SX)]
GREET = dict(dur=2, dl=3)
# мелодията (собствено изпълнение на „Jingle Bells“ – обществено достояние) – в .pptx и в примера на страницата
import melodia
os.makedirs(os.path.join(OUT, "files"), exist_ok=True)
MP3 = os.path.join(OUT, "files", "koledna-melodia.mp3")
MDUR = round(melodia.make(MP3), 2)

# Прозорецът на анимациите: [обект, вид (в – влизане, п – подчертаване, д – път), ефект, начало, времетраене, закъснение, повторение]
PANE = [["Звезда", "п", "Пулсиране", "С предишния", 1.5, 0, "До края на слайда"]]
PANE += [[f"Лампичка {i + 1}", "п", "Пулсиране", "С предишния", l["dur"], l["dl"], "До края на слайда"] for i, l in enumerate(LIGHTS)]
PANE += [[f"Снежинка {i + 1}", "д", "Път на движение: Линии, надолу", "С предишния", s["dur"], s["dl"], "До края на слайда"] for i, s in enumerate(SNOW)]
PANE += [["Поздрав (WordArt)", "в", "Избледняване", "С предишния", GREET["dur"], GREET["dl"], "няма"]]
PANE += [["Коледна мелодия", "м", "Възпроизвеждане", "С предишния", MDUR, 0, "Повтаряне до спиране"]]
c = lambda x: (f"{x:g}").replace(".", ",") + " s"
KIND = {"в": ("in", "влизане"), "п": ("em", "подчертаване"), "д": ("mp", "път на движение"), "м": ("me", "звук")}

pane_rows = ''.join(f'<tr data-i="{i}"><td>{i + 1}</td><td><span class="xk {KIND[r[1]][0]}" title="{KIND[r[1]][1]}"></span>{r[0]}</td><td>{r[2]}</td><td>{r[3]}</td><td>{c(r[4])}</td><td>{c(r[5])}</td><td>{r[6]}</td></tr>'
                    for i, r in enumerate(PANE))
PANE_HTML = ('<div class="xpane"><div class="xph">Прозорец на анимациите · <span class="xt">0,0 s</span></div><div class="xps"><table><thead><tr><th>№</th><th>Обект</th><th>Ефект</th>'
             '<th>Начало</th><th>Време&shy;траене</th><th>Закъс&shy;нение</th><th>Повторение</th></tr></thead><tbody>' + pane_rows + '</tbody></table></div>'
             '<p class="xleg"><span class="xk em"></span>подчертаване <span class="xk mp"></span>път на движение <span class="xk in"></span>влизане <span class="xk me"></span>звук · редът светва, докато ефектът се изпълнява</p></div>')

CSS = '''<style>
.xc{margin-top:18px}.xc .xbar{display:flex;flex-wrap:wrap;gap:8px;align-items:center;justify-content:center;margin:0 0 12px}
.xc .xbar .btn{min-height:40px;width:auto;margin:0}@media(max-width:600px){.xc .xbar .btn{font-size:13px;padding:8px 12px;min-height:36px}}.xc .xbar .btn.on{outline:3px solid #fecaca}
.xc .xbox{background:#e5e7eb;border:1px solid #d1d5db;border-radius:14px;padding:10px;box-shadow:0 10px 26px rgba(0,0,0,.12)}
.xc svg.xs{display:block;width:100%;height:auto;border-radius:6px;background:#0b1d4a}
.xc.edit svg.xs{background:#d1d5db}.xc:not(.edit) .ed{display:none}
.xc .xcap{text-align:center;font-size:14px;color:#4b5563;margin:8px 0 0}
.xc .xbox:fullscreen{display:flex;align-items:center;justify-content:center;background:#000;border-radius:0;padding:0}
.xc .xbox:fullscreen svg.xs{width:100vw;height:100vh;border-radius:0}
.xc .lt,.xc .st{transform-box:fill-box;transform-origin:center}
.xpane{background:#fff;border:1px solid #d1d5db;border-radius:12px;overflow:hidden}
.xpane .xph{background:#f3f4f6;border-bottom:1px solid #d1d5db;padding:8px 12px;font-weight:700;font-size:14px}
.xpane .xps{max-height:420px;overflow:auto}.xpane table{width:100%;border-collapse:collapse;font-size:13px;margin:0}
.xpane th,.xpane td{padding:5px 8px;border-bottom:1px solid #eef0f3;text-align:left;white-space:nowrap}
.xpane th{position:sticky;top:0;background:#fff;z-index:1;font-size:12px}
.xpane tr.on td{background:#fef3c7}.xpane tr.on td:first-child{box-shadow:inset 4px 0 0 #b91c1c}
.xk{display:inline-block;width:11px;height:11px;border-radius:3px;margin-right:6px;vertical-align:-1px}
.xk.em{background:#eab308}.xk.mp{background:#6366f1}.xk.in{background:#16a34a}.xk.me{background:#0ea5e9}
.xleg{font-size:12.5px;color:#4b5563;margin:0;padding:8px 12px;border-top:1px solid #eef0f3}
.xleg .xk{margin-left:8px}
.shot{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,250px),1fr));gap:14px;margin-top:16px}
.shot .card h3{font-size:17px}
</style>'''

def demo(i, pane=False, cap=""):
    bar = ('<div class="xbar"><button class="btn xplay" type="button">Пусни като презентация (F5)</button>'
           '<button class="btn ghost xpause" type="button">Пауза</button>'
           '<button class="btn ghost xsnd on" type="button" aria-pressed="true">Звук: вкл.</button>'
           '<button class="btn ghost xedit" type="button" aria-pressed="false">Изглед при редактиране</button>'
           '<button class="btn ghost xfs" type="button">На цял екран</button></div>')
    box = f'<div class="xbox"><svg class="xs" role="img" aria-label="Примерна анимирана коледна картичка: елха с лампички, падащ сняг и поздрав"></svg></div>'
    cap = f'<p class="xcap">{cap}</p>' if cap else ''
    if pane:
        return f'<div class="xc" id="{i}">{bar}<div style="max-width:720px;margin:0 auto">{box}</div>{cap}<div style="margin-top:16px">{PANE_HTML}</div></div>'
    return f'<div class="xc" id="{i}">{bar}{box}{cap}</div>'

import kartichka_pptx
kartichka_pptx.make(os.path.join(OUT, "files", "koledna-kartichka.pptx"), LIGHTS, SNOW, GREET, (MP3, MDUR))
PPTX = ('<p style="text-align:center;margin-top:16px"><a class="btn" href="files/koledna-kartichka.pptx" download>Изтегли примерното решение (.pptx)</a></p>'
        '<p class="note" style="text-align:center">Отвори файла в PowerPoint и натисни <kbd>F5</kbd> – картичката тръгва с коледна мелодия. После разгледай <b>Анимации → Прозорец на анимациите</b> – там са всички ефекти с техните настройки.</p>')
SECTIONS = [
 ("kartichka", "Готовата картичка", CSS + f'''{goal("Анимирана коледна картичка", "Направи в PowerPoint картичка от <b>един слайд</b>, която оживява сама, щом я пуснеш като презентация: лампичките на елхата мигат, вали сняг, а накрая се появява поздрав. Запази я и като видео, за да я изпратиш на близките си.", ("1–2 учебни часа", "индивидуално", "файл .pptx и .mp4"))}
<p style="margin-top:20px">Така изглежда <b>примерното решение</b>. Натисни „Пусни като презентация“ – всичко тръгва само, без щракване. С бутона „Изглед при редактиране“ ще видиш същия слайд, какъвто е в PowerPoint, преди да го пуснеш: снежинките чакат <b>над</b> слайда, а пунктирните линии са пътищата им на движение (зелената стрелка е началото, червената – краят).</p>
{demo("xc1", cap="Примерно решение: 1 слайд, 28 анимации и мелодия – всичко започва „С предишния“")}
{PPTX}
{tip("Твоята картичка не трябва да е същата! Подреди елхата другаде, избери свои цветове, напиши свой поздрав – важното е да има всички части от заданието и картичката да тръгва сама.")}'''),
 ("fon", "Фон и елха", f'''<div class="grid2" style="margin-top:14px"><div>
<h3>Стъпка 1. Празен слайд с тъмносин фон</h3>
{ol("Отвори PowerPoint → <b>Празна презентация</b>.", "<b>Начало (Home) → Оформление (Layout) → Празен (Blank)</b> – махаш полетата за заглавие и текст.", "<b>Проектиране (Design) → Форматиране на фона → Плътно запълване</b> → цвят тъмносин. Нощно небе!")}
{tip("По желание: малки бели или жълти кръгчета за звезди по небето и луна – жълт кръг, върху който е застъпен тъмносин кръг (така става полумесец).")}
</div><div>
<h3>Стъпка 2. Елха</h3>
{ol("<b>Вмъкване → Фигури → Равнобедрен триъгълник</b>. Начертай 3 триъгълника – най-големият отдолу, най-малкият отгоре – така че да се застъпват.", "Оцвети ги в зелено: <b>Запълване на фигура</b> – зелено, <b>Контур на фигура → Без контур</b>.", "Ствол: <b>Правоъгълник (Rectangle)</b>, кафяв, под най-долния триъгълник.", "Звезда на върха: <b>Звезда: 5 лъча</b>, жълта или златиста.", "Сняг на земята: бяла фигура в долния край на слайда (например заоблен правоъгълник или „облак“).")}
{tip("За да подравниш частите на елхата една под друга: маркирай ги със <kbd>Shift</kbd> и избери <b>Подравняване → Подравняване по центъра</b>. Големия триъгълник изпрати назад с десен бутон → <b>Изпращане най-отзад</b>.")}
</div></div>'''),
 ("lampichki", "Мигащи лампички", f'''<div class="grid2" style="margin-top:14px"><div>
<h3>Стъпка 3. Лампички с „Пулсиране“</h3>
{ol("<b>Вмъкване → Фигури → Овал (Oval)</b>. Със <kbd>Shift</kbd> ще стане кръгче. Направи го малко (около 0,5 см) и му дай цвят.", "<b>Анимации (Animations) → Пулсиране (Pulse)</b> (в групата ефекти за подчертаване).", "<b>Анимации → Прозорец на анимациите</b>. Щракни със стрелката до ефекта → <b>Синхронизиране (Timing)</b>.", "Начало: <b>С предишния</b>, продължителност: 1 s, <b>Повторение (Repeat) → До края на слайда</b>. OK.", "Копирай готовото кръгче (<kbd>Ctrl</kbd>+<kbd>D</kbd>) – копието взема и анимацията. Нареди 10–12 лампички по елхата и смени цветовете им.")}
</div><div>
<h3>Да не мигат всички наведнъж</h3>
<p>Ако всички лампички пулсират заедно, картичката изглежда като сигнална лампа. Дай им различно <b>Закъснение (Delay)</b>: на едни 0 s, на други 0,25 s, на трети 0,5 s – тогава светят „на вълни“.</p>
{tip("Анимацията може да се „пренесе“ като формат: маркирай лампичка с готова анимация, щракни два пъти <b>Анимации → Копиране на анимация</b> и после щракни върху всяка друга лампичка. <kbd>Esc</kbd> спира копирането.")}
{note("Същото може да направиш и със звездата на върха – пулсиране с продължителност 1,5 s.")}
</div></div>'''),
 ("snyag", "Падащ сняг", f'''<div class="grid2" style="margin-top:14px"><div>
<h3>Стъпка 4. Снежинки с път на движение</h3>
{ol("Направи 10–15 бели кръгчета с различна големина и ги сложи <b>над горния край на слайда</b> (извън него) – така снегът ще „влиза“ отгоре.", "Маркирай едно кръгче → <b>Анимации → Пътища на движение → Линии (Lines)</b> → <b>Опции за ефекти → Надолу (Down)</b>.", "Хвани червената точка (края на пътя) и я изтегли <b>под долния край</b> на слайда. Задръж <kbd>Shift</kbd>, за да остане линията отвесна.", "В <b>Синхронизиране</b>: начало <b>С предишния</b>, <b>Повторение → До края на слайда</b>.", "Дай на всяка снежинка <b>различна продължителност (Duration)</b> (4–8 s) и <b>различно закъснение</b> (0–3 s).")}
</div><div>
<h3>Защо различни времена?</h3>
<p>Продължителността е колко бързо пада снежинката: 4 s – бързо, 8 s – бавно. Закъснението е кога тръгва. Ако всички са с едни и същи стойности, снегът пада като стена – цял ред наведнъж. С различни стойности изглежда като истински сняг.</p>
{tip("По подразбиране движението започва и завършва плавно. За равномерно падане: в <b>Опции за ефекти</b> (стрелката до ефекта → <b>Опции за ефекти…</b>) сложи <b>Плавно начало</b> и <b>Плавен край</b> на 0 s.")}
{note("Не е нужно да създаваш пътя наново за всяка снежинка: направи една готова, после я копирай с <kbd>Ctrl</kbd>+<kbd>D</kbd> и само смени времената.")}
</div></div>'''),
 ("pozdrav", "Поздрав и автоматичен старт", f'''<div class="grid2" style="margin-top:14px"><div>
<h3>Стъпка 5. Поздрав с WordArt</h3>
{ol("<b>Вмъкване → WordArt</b> – избери стил и напиши поздрава, например „Весела Коледа!“.", "Смени шрифта, цвета и размера от <b>Формат на фигура → Стилове на WordArt</b>.", "<b>Анимации → Избледняване (Fade)</b> (или <b>Поява (Appear)</b>) – ефект за влизане: поздравът не се вижда, докато не дойде неговият ред.", "Сложи поздрава <b>последен</b> в прозореца на анимациите – той трябва да дойде след останалите.")}
</div><div>
<h3>Стъпка 6. Картичката тръгва сама</h3>
<p>При <b>При щракване</b> (по подразбиране) всяка анимация чака щракване с мишката. Картичката трябва да тръгва сама, затова за <b>всички</b> анимации сложи <b>С предишния</b> или <b>След предишния</b>:</p>
{ul("<b>С предишния</b> – тръгва заедно с предишната анимация;", "<b>След предишния</b> – тръгва, когато предишната свърши.")}
{tip("Лампичките и снегът се повтарят до края на слайда – те „не свършват“. Затова за поздрава е най-сигурно <b>С предишния</b> със <b>Закъснение</b> 3 s: точно знаеш кога ще се появи.")}
<p>Провери: <b>Слайдшоу (Slide Show) → От началото</b> (<kbd>F5</kbd>). Не щраквай нищо – всичко трябва да тръгне само.</p>
</div></div>'''),
 ("muzika", "Музика и видео", f'''<div class="grid2" style="margin-top:14px"><div>
<h3>Стъпка 7 (по желание). Коледна мелодия</h3>
{ol("<b>Вмъкване → Аудио (Audio) → Аудио на моя компютър</b> и избери файла с мелодията.", "В раздела <b>Възпроизвеждане (Playback)</b>: старт <b>Автоматично (Automatically)</b>, отметки <b>Повтаряне до спиране</b> и <b>Скриване по време на показване</b> – иконката с високоговорителя няма да се вижда.")}
<p><a class="btn" href="files/koledna-melodia.mp3" download>Изтегли мелодията (.mp3)</a></p>
<p class="note">Това е припевът на „Jingle Bells“ (музиката е от 1857 г. и е свободна за ползване), изсвирен специално за урока. Той е и в примерното решение.</p>
{tip("Използвай свободна музика (с разрешение за използване) или мелодия, която сам си записал или изсвирил. Не всяка песен от интернет може да се ползва свободно.")}
</div><div>
<h3>Стъпка 8. Запазване и като видео</h3>
{ol("<b>Файл → Запиши като</b> – файл <b>.pptx</b> (за да можеш да го променяш).", "<b>Файл → Експортиране (Export) → Създаване на видеоклип</b>.", "Качество: „Full HD“ или „HD“; време за всеки слайд: например 15 s (толкова ще трае видеото).", "<b>Създаване на видеоклип</b> → получаваш файл <b>.mp4</b>.")}
<p>Видеото се отваря на всеки телефон и компютър, дори без PowerPoint, и може да се изпрати по имейл или в чат.</p>
</div></div>'''),
 ("panel", "Прозорец на анимациите", f'''<p>Ето всички 28 анимации и мелодията на примерното решение, подредени, както са в <b>Прозореца на анимациите</b>. Пусни картичката и гледай кои ефекти се изпълняват в момента. Сравни със своя прозорец: има ли ефект с „При щракване“?</p>
{demo("xc2", pane=True)}'''),
 ("ocenka", "Критерии за оценка", table(["Критерий", "Точки"], [["Един празен слайд с тъмносин фон (стъпка 1)", "2"], ["Елха от 3 триъгълника, ствол и звезда (стъпка 2)", "3"],
   ["Поне 8 лампички с „Пулсиране“, повторение до края на слайда (стъпка 3)", "4"], ["10–15 снежинки с път надолу, различни времена, повторение (стъпка 4)", "5"],
   ["Поздрав с WordArt, който се появява накрая (стъпка 5)", "3"], ["Нито една анимация „При щракване“ – картичката тръгва сама (стъпка 6)", "3"],
   ["Запазена като .pptx и като видео .mp4 (стъпка 8)", "2"], ["Мелодия (стъпка 7) – допълнителни точки", "+1"], ["<b>Общо</b>", "<b>22 (+1)</b>"]])),
]

TASKS = [
 task("Пуснал си презентацията, но лампичките мигат само веднъж и спират. Какво си пропуснал?", "Синхронизиране",
      "<p>Повторението. В <b>Синхронизиране → Повторение</b> трябва да е <b>До края на слайда</b> (а не „(няма)“).</p>"),
 task("Снежинките се появяват направо в средата на слайда, вместо да падат отгоре. Защо?", "къде е началото на пътя",
      "<p>Кръгчетата са сложени върху слайда, а не над него. Пътят започва там, където е фигурата – премести ги над горния край. Краят на пътя (червената точка) трябва да е под долния край.</p>"),
 task("Всички снежинки падат в една линия, като завеса. Как ще го поправиш?", "две настройки в Синхронизиране",
      "<p>Дай им различна <b>продължителност</b> (4–8 s) и различно <b>закъснение</b> (0–3 s). Помага и различната големина на кръгчетата.</p>"),
 task("Картичката чака щракване, преди да тръгне снегът. Какво трябва да промениш?", "Начало",
      "<p>При снежинките е останало „При щракване“. Смени на <b>С предишния</b>. В прозореца на анимациите не трябва да има нито една иконка с мишка.</p>"),
 task("Каква е разликата между „Поява“ и „Пулсиране“?", "влизане или подчертаване",
      "<p>„Поява“ е ефект за <b>влизане</b> – обектът не се вижда, после се показва. „Пулсиране“ е ефект за <b>подчертаване</b> – обектът се вижда през цялото време и само за миг се уголемява.</p>"),
]

QUIZ = [
 ("Къде се сменя цветът на фона на слайда?", ["Вмъкване → Фигури", "Проектиране → Форматиране на фона", "Анимации → Опции за ефекти", "Файл → Експортиране"], 1, "Фонът се форматира от раздела Проектиране."),
 ("Кой ефект е подходящ за мигаща лампичка?", ["Пулсиране", "Път на движение", "Избледняване", "Поява"], 0, "Пулсирането е ефект за подчертаване: обектът се вижда и само „примигва“."),
 ("Какво трябва да изберем в „Повторение“, за да мигат лампичките през цялото време?", ["(няма)", "2", "До следващото щракване", "До края на слайда"], 3, ""),
 ("Снежинка пада за 4 s, друга – за 8 s. Коя пада по-бързо?", ["тази с 4 s", "тази с 8 s", "падат еднакво", "зависи от закъснението"], 0, "Продължителността е времето за целия път – колкото е по-малка, толкова по-бързо."),
 ("Какво означава начало „С предишния“?", ["анимацията чака щракване", "тръгва заедно с предишната анимация", "тръгва, когато предишната свърши", "изпълнява се само веднъж"], 1, "„След предишния“ чака предишната да свърши, а „При щракване“ чака мишката."),
 ("Защо снежинките се слагат над горния край на слайда?", ["за да не се виждат никога", "за да влизат в слайда отгоре, като истински сняг", "защото иначе не може да им се сложи анимация", "за да се движат по-бързо"], 1, ""),
 ("Как запазваш картичката като видео?", ["Файл → Запиши като → .pptx", "Файл → Експортиране → Създаване на видеоклип", "Вмъкване → Видео", "Слайдшоу → От началото"], 1, "Видеото (.mp4) се отваря и без PowerPoint."),
]

DATA = dict(lights=LIGHTS, snow=SNOW, greet=GREET, pane=[[r[4], r[5], r[6] != "няма"] for r in PANE])
JS = r'''const XD=__DATA__;
function XC(id){
 const R=document.getElementById(id);if(!R)return;const S=R.querySelector("svg.xs"),NS="http://www.w3.org/2000/svg";
 const st=[[60,40],[150,90],[210,30],[420,60],[520,110],[560,40],[640,80],[760,30],[820,150],[910,200],[700,170],[480,180],[90,190],[30,300],[930,330],[600,250]];
 const flake=(x,r)=>`<circle cx="${x}" cy="-40" r="${r}" fill="#fff" opacity=".95"/>`;
 S.innerHTML=`<defs><linearGradient id="${id}g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fde68a"/><stop offset=".55" stop-color="#f59e0b"/><stop offset="1" stop-color="#b45309"/></linearGradient>
  <marker id="${id}a" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#dc2626"/></marker></defs>
  <rect class="ed" x="-60" y="-120" width="1080" height="780" fill="#d1d5db"/>
  <rect x="0" y="0" width="960" height="540" fill="#0b1d4a"/>
  ${st.map(([x,y])=>`<circle cx="${x}" cy="${y}" r="1.8" fill="#e0e7ff" opacity=".8"/>`).join("")}
  <circle cx="860" cy="78" r="34" fill="#fef3c7"/><circle cx="876" cy="68" r="30" fill="#0b1d4a"/>
  <path d="M0 492Q120 462 240 488T480 486T720 480T960 490V540H0Z" fill="#f8fafc"/>
  <rect x="276" y="418" width="48" height="58" rx="3" fill="#7c4a24"/>
  <path d="M300 230L460 420H140Z" fill="#166534"/><path d="M146 414Q200 400 240 414T320 412T400 414T456 414" stroke="#f8fafc" stroke-width="7" fill="none" stroke-linecap="round"/>
  <path d="M300 172L425 332H175Z" fill="#15803d"/><path d="M180 327Q230 314 270 326T340 324T420 327" stroke="#f8fafc" stroke-width="6" fill="none" stroke-linecap="round"/>
  <path d="M300 122L390 252H210Z" fill="#16a34a"/><path d="M214 248Q250 236 285 247T350 245T386 248" stroke="#f8fafc" stroke-width="5" fill="none" stroke-linecap="round"/>
  <polygon class="st" points="${[...Array(10)].map((_,i)=>{const a=-Math.PI/2+i*Math.PI/5,r=i%2?11:27;return (300+r*Math.cos(a)).toFixed(1)+","+(120+r*Math.sin(a)).toFixed(1)}).join(" ")}" fill="#facc15" stroke="#fde68a" stroke-width="2"/>
  ${XD.lights.map(l=>`<circle class="lt" cx="${l.x}" cy="${l.y}" r="8" fill="${l.c}" stroke="#fff" stroke-opacity=".6" stroke-width="1.5"/>`).join("")}
  <g class="ed">${XD.snow.map(s=>`<line x1="${s.x}" y1="-40" x2="${s.x}" y2="590" stroke="#dc2626" stroke-width="2" stroke-dasharray="7 6" marker-end="url(#${id}a)"/><path d="M${s.x-7} ${-40-18}l7 10 7-10z" fill="#16a34a"/>`).join("")}</g>
  ${XD.snow.map(s=>`<g class="sn">${flake(s.x,s.r)}</g>`).join("")}
  <g class="gr"><text x="690" y="236" text-anchor="middle" font-family="Georgia,'Times New Roman',serif" font-style="italic" font-weight="700" font-size="66" fill="url(#${id}g)" stroke="#7f1d1d" stroke-width="2" paint-order="stroke">Весела Коледа!</text>
  <text x="690" y="296" text-anchor="middle" font-family="Georgia,'Times New Roman',serif" font-style="italic" font-size="30" fill="#f8fafc">Честита Нова 2027 година!</text></g>
  <rect class="ed" x="0" y="0" width="960" height="540" fill="none" stroke="#6b7280" stroke-width="2"/>
  <text class="ed" x="480" y="-92" text-anchor="middle" font-size="17" fill="#374151" font-family="Inter,sans-serif">Снежинките са над слайда – пунктирът е пътят им на движение</text>`;
 const lt=[...S.querySelectorAll(".lt")],sn=[...S.querySelectorAll(".sn")],star=S.querySelector(".st"),gr=S.querySelector(".gr");
 const rows=[...R.querySelectorAll(".xpane tbody tr")],tl=R.querySelector(".xt");
 let A=[],t0=0,paused=0,pt=0,raf=0,edit=false;
 const pulse=[{transform:"scale(1)"},{transform:"scale(1.45)",offset:.5},{transform:"scale(1)"}];
 const au=new Audio("files/koledna-melodia.mp3");au.loop=true;au.preload="none";let snd=true;
 const stop=()=>{au.pause();au.currentTime=0;A.forEach(a=>a.cancel());A=[];cancelAnimationFrame(raf);rows.forEach(r=>r.classList.remove("on"))};
 function tick(){const t=paused?pt:(performance.now()-t0)/1000;if(tl)tl.textContent=t.toFixed(1).replace(".",",")+" s";
  rows.forEach((r,i)=>{const[d,dl,rep]=XD.pane[i];r.classList.toggle("on",t>=dl&&(rep||t<dl+d))});raf=requestAnimationFrame(tick)}
 function play(){document.dispatchEvent(new CustomEvent("xc-play",{detail:id}));stop();setEdit(false);paused=0;
  A.push(star.animate(pulse,{duration:1500,iterations:Infinity}));
  lt.forEach((e,i)=>A.push(e.animate(pulse,{duration:XD.lights[i].dur*1000,delay:XD.lights[i].dl*1000,iterations:Infinity})));
  sn.forEach((e,i)=>A.push(e.animate([{transform:"translateY(0)"},{transform:"translateY(630px)"}],{duration:XD.snow[i].dur*1000,delay:XD.snow[i].dl*1000,iterations:Infinity,easing:"linear"})));
  A.push(gr.animate([{opacity:0},{opacity:1}],{duration:XD.greet.dur*1000,delay:XD.greet.dl*1000,fill:"both"}));
  t0=performance.now();if(snd)au.play().catch(()=>{});R.querySelector(".xpause").textContent="Пауза";tick()}
 function setEdit(on){edit=on;R.classList.toggle("edit",on);S.setAttribute("viewBox",on?"-60 -120 1080 780":"0 0 960 540");
  const b=R.querySelector(".xedit");b.classList.toggle("on",on);b.setAttribute("aria-pressed",on)}
 R.querySelector(".xplay").onclick=play;
 R.querySelector(".xsnd").onclick=e=>{snd=!snd;const b=e.currentTarget;b.textContent=snd?"Звук: вкл.":"Звук: изкл.";b.classList.toggle("on",snd);b.setAttribute("aria-pressed",snd);
  if(!snd)au.pause();else if(A.length&&!paused)au.play().catch(()=>{})};
 document.addEventListener("xc-play",e=>{if(e.detail!==id&&A.length)stop()});
 R.querySelector(".xpause").onclick=e=>{if(!A.length)return;paused=!paused;
  if(paused){pt=(performance.now()-t0)/1000;A.forEach(a=>a.pause());au.pause()}else{t0=performance.now()-pt*1000;A.forEach(a=>a.play());if(snd)au.play().catch(()=>{})}
  e.target.textContent=paused?"Продължи":"Пауза"};
 R.querySelector(".xedit").onclick=()=>{stop();if(tl)tl.textContent="0,0 s";setEdit(!edit)};
 R.querySelector(".xfs").onclick=()=>{const b=R.querySelector(".xbox");if(b.requestFullscreen){b.requestFullscreen();play()}};
 setEdit(false);
 /* в покой: показва се крайният вид на слайда (снегът е по средата на пътя си) */
 sn.forEach((e,i)=>e.setAttribute("transform",`translate(0 ${(120+i*53)%560})`));
 R.querySelector(".xplay").addEventListener("click",()=>sn.forEach(e=>e.removeAttribute("transform")));
 R.querySelector(".xedit").addEventListener("click",()=>sn.forEach((e,i)=>edit?e.removeAttribute("transform"):e.setAttribute("transform",`translate(0 ${(120+i*53)%560})`)));
}
XC("xc1");XC("xc2");'''.replace("__DATA__", json.dumps(DATA, ensure_ascii=False))
