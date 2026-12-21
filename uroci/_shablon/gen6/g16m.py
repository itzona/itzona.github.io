from g6 import *
import re as _re
# Коледна мисия „Спаси Коледа“ – отборна игра за два учебни часа преди ваканцията.
# Преговор на Word и Excel и начало на „Работа с графични изображения“ (пиксели, ориентация, яркост, формати).
# Четири ключалки; отговорите се проверяват в страницата чрез хеш (в страницата няма отговори в чист вид).
# Файловете за ключалките (Word, два Excel файла) се правят тук при всяко генериране.
CUR = 50
CLS = "s16"
TAG = "Игра · Word, Excel и графични изображения · 6 клас"
DESC = "Снежният хакер заключи компютъра на работилницата на Дядо Коледа с четири ключалки. Работете в отбор, отключете ги с Word, Excel и графичен редактор и спасете празника – преди другите отбори!"
BIG = "🎁"
WORDS = ["Word", "Excel", "Пиксел", "Яркост", "JPG", "Отбор"]

# ---------- отговори ----------
def norm(s): return _re.sub(r'[AEOPCXKMHTBY]', lambda m: 'АЕОРСХКМНТВУ'['AEOPCXKMHTBY'.index(m.group())], _re.sub(r'[\s.,;:!"„“\']', '', s.upper()))
def h(s):
    x = 5381
    for c in "itz6|" + norm(s): x = ((x * 33) ^ ord(c)) & 0xFFFFFFFF
    return x

FILES = os.path.join(OUT, "files")
os.makedirs(FILES, exist_ok=True)

# ---------- ключалка 1: писмото (Word) ----------
SECRET = "СНЕЖИНКА"
LETTER = [
 ("t", "СПЕШНО! Писмо от Северния полюс"),
 ("p", "Скъпи шестокласници,"),
 ("p", "Пише ви главният елф Звездица от работилницата на Дядо Коледа. Случи се беда! Тази нощ Снежният хакер проникна в нашия компютър и навсякъде, където пишеше „подарък“, сега пише „картоф“. Представяте ли си Бъдни вечер, в която всяко дете намира под елхата по един картоф?"),
 ("p", "Ето какво пише сега в списъка на Дядо Коледа:"),
 ("li", "Мария от Пловдив иска картоф с книга за динозаври."),
 ("li", "Петър от Варна иска картоф, който свети в тъмното."),
 ("li", "Сестрите Ива и Ели искат един общ картоф – голяма кукленска къща."),
 ("li", "Баба Гинка иска малко картофче – нови топли чорапи."),
 ("p", "Картофът за всяко дете трябва да бъде опакован в червена хартия и вързан със златна панделка. Но кой елф би опаковал картоф? Ние сме объркани, а шейната тръгва след два дни!"),
 ("s", "Елфът Шишарко успя да скрие в писмото тайна дума, преди хакерът да го забележи. Тя е написана с невидимо мастило. "),
 ("p", "Моля ви, помогнете! Върнете думата „подарък“ навсякъде в писмото и намерете тайната дума. Без нея няма да отворим първата ключалка на компютъра. Всеки картоф, който оправите, е един спасен празник."),
 ("p", "Благодаря ви от цялото си елфическо сърце!"),
 ("p", "Звездица, главен елф"),
 ("p", "П.П. Дядо Коледа казва, че най-хубавият картоф е времето, прекарано заедно."),
]
N_REPL = sum(len(_re.findall("картоф", t, _re.I)) for _, t in LETTER)

def make_docx():
    from docx import Document
    from docx.shared import Pt, RGBColor
    d = Document()
    st = d.styles["Normal"]; st.font.name = "Calibri"; st.font.size = Pt(12)
    for k, t in LETTER:
        if k == "t": p = d.add_paragraph(); r = p.add_run(t); r.font.size = Pt(14)
        elif k == "li": d.add_paragraph("– " + t)
        elif k == "s":
            p = d.add_paragraph(t)
            r = p.add_run(f"Тайната дума е {SECRET}.")
            r.font.size = Pt(1); r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
        else: d.add_paragraph(t)
    d.core_properties.title = "Писмо от Северния полюс"; d.core_properties.author = "IT Зона"
    d.save(os.path.join(FILES, "pismo-ot-severa.docx"))

# ---------- ключалка 2: работилницата (Excel) ----------
DAYS = ["Понеделник", "Вторник", "Сряда", "Четвъртък", "Петък"]
ELVES = [("Звездица", [34, 41, 38, 45, 40]), ("Шишарко", [29, 33, 31, 27, 35]), ("Снежко", [42, 39, 44, 47, 43]),
         ("Камбанка", [37, 36, 40, 38, 41]), ("Джинджи", [25, 31, 28, 33, 30]), ("Иглика", [40, 44, 39, 42, 46]),
         ("Бонбонка", [36, 29, 34, 31, 38]), ("Хохо", [31, 35, 49, 22, 41])]
TOT = sum(sum(v) for _, v in ELVES)
AVG = TOT / len(ELVES)
BEST = max(ELVES, key=lambda e: sum(e[1]))[0]
MINDAY = min(min(v) for _, v in ELVES)
MAXDAY = max(max(v) for _, v in ELVES)
assert AVG == int(AVG) and sorted(sum(v) for _, v in ELVES)[-1] != sorted(sum(v) for _, v in ELVES)[-2]
assert sum(x == MINDAY for _, v in ELVES for x in v) == 1

def make_rabotilnica():
    from openpyxl import Workbook
    from openpyxl.styles import Font
    wb = Workbook(); ws = wb.active; ws.title = "Работилница"
    for j, t in enumerate(["Елф"] + DAYS): ws.cell(1, j + 1, t).font = Font(bold=True)
    for i, (n, v) in enumerate(ELVES):
        ws.cell(i + 2, 1, n)
        for j, x in enumerate(v): ws.cell(i + 2, j + 2, x)
    ws.column_dimensions["A"].width = 14
    for c in "BCDEF": ws.column_dimensions[c].width = 13
    wb.save(os.path.join(FILES, "rabotilnica-elfi.xlsx"))

# ---------- ключалка 3: картина от числа (Excel → пиксели) ----------
PIC_W, PIC_H, PIC_NUM = 30, 22, "47"
FONT = {"4": ["#...#", "#...#", "#...#", "#...#", "#####", "....#", "....#", "....#", "....#"],
        "7": ["#####", "....#", "...#.", "...#.", "..#..", "..#..", ".#...", ".#...", ".#..."]}
LEGEND = [(1, "тъмнозелено", "1F7A3A"), (2, "червено", "DC2626"), (3, "жълто", "FACC15"), (4, "кафяво", "7C4A1E"), (5, "тъмносиньо", "1E2A78"), (6, "бяло", "FFFFFF")]

def picture():
    g = [[5] * PIC_W for _ in range(PIC_H)]
    for r in range(18, PIC_H):
        for c in range(PIC_W): g[r][c] = 6
    for c in range(0, 14): g[17][c] = 6
    for c in range(22, PIC_W): g[17][c] = 6
    for r in range(2, 16):
        hw = (r - 1) // 2
        for c in range(7 - hw, 7 + hw + 1): g[r][c] = 1
    for r, c in [(5, 7), (7, 6), (8, 9), (10, 5), (11, 8), (12, 3), (13, 10), (14, 6), (15, 12), (15, 2), (9, 4)]: g[r][c] = 2
    g[0][7] = 3
    for c in (6, 7, 8): g[1][c] = 3
    for r in range(16, 18):
        for c in (6, 7, 8): g[r][c] = 4
    for k, ch in enumerate(PIC_NUM):
        x0 = 16 + k * 7
        for dr, row in enumerate(FONT[ch]):
            for dc, v in enumerate(row):
                if v == "#": g[4 + dr][x0 + dc] = 3
    for r, c in [(1, 2), (3, 12), (0, 18), (2, 25), (1, 29), (15, 17), (16, 27), (14, 22), (3, 0), (6, 14)]:
        if g[r][c] == 5: g[r][c] = 6
    return g

def make_kartina():
    from openpyxl import Workbook
    from openpyxl.styles import Font, Alignment, PatternFill
    from openpyxl.utils import get_column_letter
    wb = Workbook(); ws = wb.active; ws.title = "Картина"
    g = picture(); al = Alignment(horizontal="center", vertical="center")
    for r in range(PIC_H):
        ws.row_dimensions[r + 1].height = 20
        for c in range(PIC_W):
            x = ws.cell(r + 1, c + 1, g[r][c]); x.alignment = al; x.font = Font(size=10)
    for c in range(PIC_W): ws.column_dimensions[get_column_letter(c + 1)].width = 3.3
    lg = wb.create_sheet("Легенда")
    lg.cell(1, 1, "Число").font = Font(bold=True); lg.cell(1, 2, "Цвят на запълване").font = Font(bold=True)
    for i, (n, t, rgb) in enumerate(LEGEND):
        lg.cell(i + 2, 1, n).alignment = al; lg.cell(i + 2, 2, t)
        lg.cell(i + 2, 3).fill = PatternFill("solid", fgColor=rgb)
    lg.column_dimensions["B"].width = 20; lg.column_dimensions["C"].width = 8
    wb.save(os.path.join(FILES, "kartina-ot-chisla.xlsx"))

# ---------- ключалка 4: повредената снимка ----------
PHOTO_WORD = "ШЕЙНА"

make_docx(); make_rabotilnica(); make_kartina()

LOCKS = [
 {"n": 1, "t": "Писмото", "f": [["Колко замени направи Word?", h(str(N_REPL)), "num"], ["Тайната дума", h(SECRET), "txt"]]},
 {"n": 2, "t": "Работилницата", "f": [["Общо играчки за седмицата", h(str(TOT)), "num"], ["Средно играчки на един елф", h(str(int(AVG))), "num"],
        ["Кой елф е направил най-много играчки?", h(BEST), "sel:" + "|".join(sorted(n for n, _ in ELVES))], ["Най-малко играчки от един елф за един ден", h(str(MINDAY)), "num"]]},
 {"n": 3, "t": "Картина от пиксели", "f": [["Числото, което се появи на картината", h(PIC_NUM), "num"], ["От колко пиксела (клетки) е картината?", h(str(PIC_W * PIC_H)), "num"]]},
 {"n": 4, "t": "Повредената снимка", "f": [["Паролата от табелата", h(PHOTO_WORD), "txt"], ["В какъв формат е най-добре да изпратите поправената снимка по имейл?", h("JPG"), "sel:BMP|JPG|PNG"]]},
]
HINTS = {
 1: ["Начало → <b>Замяна</b> (<b>Ctrl + H</b>). В „Търси“ напиши <code>картоф</code>, в „Замени с“ – <code>подарък</code> и натисни <b>Замени всички</b>. Word казва колко замени е направил.",
     "Тайната дума е написана с <b>бял цвят</b> и с размер на шрифта <b>1</b>. Маркирай целия текст (<b>Ctrl + A</b>), смени цвета на шрифта на черен (Автоматично) и размера на 12."],
 2: ["Добави колона <b>Общо</b>: в <b>G2</b> напиши <code>=SUM(B2:F2)</code> и я копирай надолу до ред 9, като влачиш квадратчето в долния десен ъгъл на клетката.",
     "Общо: <code>=SUM(G2:G9)</code> · Средно на елф: <code>=AVERAGE(G2:G9)</code> · Кой е първи: <code>=MAX(G2:G9)</code> и виж чий е редът · Най-малко за ден: <code>=MIN(B2:F9)</code>."],
 3: ["Щракни в клетка с картината. <b>Ctrl + F</b> → напиши <code>1</code> → <b>Опции</b> → отметни <b>Цялото съдържание на клетката</b> → <b>Търси всички</b>. После <b>Ctrl + A</b> маркира всички намерени клетки – затвори прозореца и избери цвят на запълване (кофичката).",
     "Броят на пикселите е <b>брой колони × брой редове</b>. Виж буквата на последната колона и номера на последния ред (колона Z е 26-та, след нея идват AA, AB…)."],
 4: ["Първо оправи <b>ориентацията</b>: завърти и обърни снимката, докато небето е горе и надписите се четат отляво надясно.",
     "Снимката е тъмна и бледа – вдигни <b>осветеността</b> и <b>контраста</b> с плъзгачите. За имейл се изпраща малък файл на снимка – помисли кой формат компресира снимките най-добре."],
}
import json as _json
LOCKS_JS = _json.dumps(LOCKS, ensure_ascii=False)
HINTS_JS = _json.dumps(HINTS, ensure_ascii=False)

def xlsx_btn(name, label):
    return f'<p style="text-align:center"><a class="btn" href="files/{name}" download>{label}</a></p>'

def lock(n):
    return f'<div class="km-lock" data-lock="{n}"></div>'

STYLE = '''<style>
.km-start{display:flex;flex-wrap:wrap;gap:10px;align-items:center;justify-content:center;margin:18px auto 0;max-width:640px}
.km-start input{flex:1 1 240px;font:600 17px Inter,sans-serif;padding:12px 14px;border:2px solid var(--line);border-radius:12px;background:#fff}
.km-run{display:none}.km-on .km-run{display:block}.km-on .km-pre{display:none}
.km-story{background:linear-gradient(135deg,#0b1f4d,#1e3a8a);color:#f8fafc;border-radius:18px;padding:22px 24px;box-shadow:0 10px 30px rgba(15,23,42,.25);position:relative;overflow:hidden}
.km-story p{color:#e2e8f0}.km-story b{color:#fde68a}
.km-story:after{content:"";position:absolute;inset:0;background-image:radial-gradient(#fff 1px,transparent 1.5px);background-size:38px 38px;opacity:.12;pointer-events:none}
.km-map{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin-top:18px}
.km-map a{display:block;text-decoration:none;color:inherit;background:#fff;border:1px solid var(--line);border-radius:14px;padding:14px;text-align:center;box-shadow:0 4px 14px rgba(20,30,80,.06)}
.km-map a b{display:block;font:800 26px Inter,sans-serif;color:var(--acc)}.km-map a span{font:600 14px Inter,sans-serif}
.km-map a.ok{background:#ecfdf5;border-color:#34d399}.km-map a.ok b{color:#059669}
@media(max-width:700px){.km-map{grid-template-columns:repeat(2,1fr)}}
.km-lock{background:#fff;border:2px solid #e9d5ff;border-radius:16px;padding:18px;margin-top:18px;box-shadow:0 6px 18px rgba(20,30,80,.06)}
.km-lock h3{margin:0 0 10px;display:flex;align-items:center;gap:10px;font:800 18px Inter,sans-serif}
.km-lock h3 svg{width:26px;height:26px;flex:none;color:var(--acc)}
.km-lock.ok{border-color:#34d399;background:#f0fdf4}.km-lock.ok h3 svg{color:#059669}
.km-f{display:grid;grid-template-columns:1fr minmax(140px,220px);gap:8px 14px;align-items:center;margin:8px 0}
.km-f label{font:600 15px Inter,sans-serif}
.km-f input,.km-f select{font:600 16px Inter,sans-serif;padding:9px 12px;border:2px solid var(--line);border-radius:10px;background:#fff;width:100%;box-sizing:border-box}
.km-f input.good,.km-f select.good{border-color:#10b981;background:#ecfdf5}.km-f input.bad,.km-f select.bad{border-color:#ef4444;background:#fef2f2}
@media(max-width:600px){.km-f{grid-template-columns:1fr}}
.km-row{display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin-top:12px}
.km-msg{font:600 15px Inter,sans-serif}.km-msg.ok{color:#059669}.km-msg.no{color:#dc2626}
.km-hint{background:#fffbeb;border:1px solid #fcd34d;border-radius:10px;padding:10px 12px;margin-top:10px;font-size:15px}
.km-bar{position:fixed;left:50%;bottom:12px;transform:translateX(-50%);z-index:50;background:#0f172a;color:#f8fafc;border-radius:99px;padding:8px 18px;display:none;gap:16px;align-items:center;font:600 14px Inter,sans-serif;box-shadow:0 10px 30px rgba(0,0,0,.3);white-space:nowrap}
.km-on .km-bar{display:flex}.km-bar .t{font:700 17px "JetBrains Mono",monospace;color:#fde68a}
.km-bar .d{display:flex;gap:5px}.km-bar .d i{width:12px;height:12px;border-radius:50%;border:2px solid #a78bfa;display:block}.km-bar .d i.ok{background:#34d399;border-color:#34d399}
.km-bar .p{color:#fca5a5}
@media(max-width:560px){.km-bar{gap:10px;font-size:12px;padding:7px 12px}.km-bar .nm{display:none}}
.km-steps{counter-reset:s;list-style:none;padding:0;margin:12px 0}
.km-steps li{counter-increment:s;position:relative;padding:6px 0 6px 40px;line-height:1.5}
.km-steps li:before{content:counter(s);position:absolute;left:0;top:5px;width:28px;height:28px;border-radius:50%;background:var(--acc);color:#fff;font:800 14px Inter,sans-serif;display:flex;align-items:center;justify-content:center}
.km-leg{display:flex;flex-wrap:wrap;gap:8px;margin:10px 0}.km-leg span{display:flex;align-items:center;gap:6px;border:1px solid var(--line);border-radius:99px;padding:4px 10px 4px 4px;background:#fff;font:600 14px Inter,sans-serif}
.km-leg i{width:22px;height:22px;border-radius:50%;display:block;border:1px solid rgba(0,0,0,.15)}
.km-final{display:none;text-align:center}.km-won .km-final{display:block}.km-won .km-notyet{display:none}
.km-final canvas{width:100%;max-width:760px;height:auto;border-radius:14px;box-shadow:0 12px 34px rgba(15,23,42,.25)}
.km-sz{font:600 15px Inter,sans-serif;margin-top:10px}
.km-snow{position:fixed;inset:0;pointer-events:none;z-index:60}
</style>'''

LOCKSVG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="4" y="11" width="16" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/></svg>'

SECTIONS = [
 ("misiya", "Мисията", STYLE + f'''<div class="km-story">
<p style="font-size:18px;margin-top:0"><b>Северният полюс, 22 декември.</b> Тази нощ <b>Снежният хакер</b> проникна в компютъра на работилницата на Дядо Коледа. Той обърка писмата, разбърка таблиците с играчките и повреди снимките. Компютърът е заключен с <b>четири ключалки</b> – без тях шейната няма да тръгне!</p>
<p style="margin-bottom:0">Елфите не могат да се справят сами. Нужни са хора, които познават <b>Word</b>, <b>Excel</b> и <b>графичните изображения</b>. Тоест – вие.</p>
</div>
<div class="grid2" style="margin-top:18px"><div>
{card("bl", "Правила", ul("Работите в <b>отбор от 2 или 3</b> на един компютър. Всеки в отбора трябва поне веднъж да е „на мишката“.", "Ключалките може да отключвате <b>в произволен ред</b>. Всяка ключалка се отваря, когато всички отговори в нея са верни.", "Ако сте блокирали – вземете <b>подсказка</b>. Всяка подсказка добавя <b>2 минути</b> към времето ви.", "Печели отборът, който отключи четирите ключалки за <b>най-малко време</b> (с наказанията)."))}
</div><div>
{card("gr", "Какво ще ви трябва", ul("<b>Word</b> – търсене и замяна, шрифт и цвят на текста.", "<b>Excel</b> – формулите SUM, AVERAGE, MAX и MIN, търсене и цвят на запълване.", "<b>Графичен редактор</b> – завъртане, обръщане, осветеност и контраст (има го в страницата).", "Файловете се изтеглят от бутоните при всяка ключалка."))}
</div></div>
<div class="km-pre" style="text-align:center;margin-top:22px">
<p style="font:700 18px Inter,sans-serif;margin:0">Напишете името на отбора и натиснете „Започни мисията“ – часовникът тръгва.</p>
<form class="km-start" id="kmStart"><input id="kmTeam" maxlength="30" placeholder="Име на отбора, напр. Снежните програмисти" aria-label="Име на отбора" required><button class="btn" type="submit">Започни мисията</button></form>
</div>
<div class="km-run" style="margin-top:22px">
<p style="text-align:center;font:700 18px Inter,sans-serif;margin:0">Отбор „<span class="km-tn"></span>“ – на работа! Ключалките:</p>
<div class="km-map"><a href="#pismo"><b>1</b><span>Писмото · Word</span></a><a href="#rabotilnica"><b>2</b><span>Работилницата · Excel</span></a><a href="#kartina"><b>3</b><span>Картина от пиксели</span></a><a href="#snimka"><b>4</b><span>Повредената снимка</span></a></div>
</div>
<div class="km-bar" aria-live="off"><span class="nm">Отбор „<span class="km-tn"></span>“</span><span class="t" id="kmTime">00:00</span><span class="d"><i></i><i></i><i></i><i></i></span><span class="p" id="kmPen"></span></div>'''),

 ("pismo", "Ключалка 1: Писмото (Word)", f'''<p>Главният елф Звездица е изпратил писмо за помощ, но хакерът е заменил всяка дума „подарък“ с „картоф“. В писмото има и <b>тайна дума</b>, написана с „невидимо мастило“.</p>
{xlsx_btn("pismo-ot-severa.docx", "Изтегли писмото (Word)")}
<ol class="km-steps"><li>Отвори файла в <b>Word</b> (ако се отвори в „Защитен изглед“, натисни „Разреши редактиране“).</li>
<li>С командата <b>Замяна</b> върни думата „подарък“ навсякъде. Запомни колко замени направи Word.</li>
<li>Намери тайната дума. Подсказка без наказание: невидимото мастило в Word е <b>бял текст на бял фон</b>, а може да е и много дребен.</li>
<li>За допълнителна звезда от учителя: заглавието – центрирано, удебелено, червено, размер 20; добави символ ❄ или ★ преди подписа (<b>Вмъкване → Символ</b>).</li></ol>
{lock(1)}'''),

 ("rabotilnica", "Ключалка 2: Работилницата (Excel)", f'''<p>Осем елфа са правили играчки цяла седмица. Хакерът е изтрил всички сметки – останали са само числата. Пресметнете ги отново с формули.</p>
{xlsx_btn("rabotilnica-elfi.xlsx", "Изтегли таблицата (Excel)")}
<ol class="km-steps"><li>Отвори файла в <b>Excel</b>. В колона <b>G</b> добави заглавие <b>Общо</b> и пресметни с формула колко играчки е направил всеки елф за седмицата.</li>
<li>Под таблицата пресметни с функции: общия брой играчки, средния брой на един елф, най-големия и най-малкия брой играчки за един ден.</li>
<li>Оформи таблицата: удебелени заглавия, рамки, цвят на заглавния ред. Не пиши числата на ръка – само с формули!</li></ol>
{lock(2)}'''),

 ("kartina", "Ключалка 3: Картина от пиксели (Excel)", f'''<p>Хакерът е превърнал една коледна картина в таблица с числа. Всяка клетка е един <b>пиксел</b>, а числото в нея казва какъв е цветът му. Оцветете клетките – и картината ще се появи заедно с тайното число.</p>
{xlsx_btn("kartina-ot-chisla.xlsx", "Изтегли картината (Excel)")}
<div class="km-leg" aria-label="Легенда">''' + ''.join(f'<span><i style="background:#{c}"></i>{n} – {t}</span>' for n, t, c in LEGEND) + f'''</div>
<ol class="km-steps"><li>Отвори файла. Легендата е и на втория лист („Легенда“).</li>
<li>Маркирай всички клетки с едно и също число и им дай цвят на запълване (кофичката в <b>Начало</b>). Хитрост: с <b>Ctrl + F</b> → <b>Търси всички</b> → <b>Ctrl + A</b> маркираш наведнъж всички клетки с едно число.</li>
<li>За да изчезнат числата, оцвети шрифта в същия цвят като запълването. Намали мащаба (Zoom) – картината изглежда като истинско растерно изображение.</li></ol>
{tip("Така работи всеки екран и всяка снимка: картината е мрежа от пиксели, а за всеки пиксел компютърът пази само число – кода на цвета. Колкото повече пиксели, толкова по-голяма е <b>разделителната способност</b>.")}
{lock(3)}'''),

 ("snimka", "Ключалка 4: Повредената снимка", f'''<p>Последната парола е на табелата пред работилницата. Хакерът обаче е <b>завъртял</b>, <b>обърнал</b> и <b>затъмнил</b> снимката. Поправете я в редактора и прочетете паролата.</p>
{box("kmEd")}
<p class="note">Поправената снимка може да изтеглиш с „Изтегли файла“ – сравни колко голям е файлът като JPG и като PNG.</p>
{lock(4)}'''),

 ("seif", "Сейфът", f'''<div class="km-notyet" style="text-align:center"><p class="muted" style="font-size:17px">Сейфът се отваря, когато и четирите ключалки са отключени.</p></div>
<div class="km-final"><h3 style="font:800 26px Inter,sans-serif;margin:0 0 6px">Коледата е спасена!</h3>
<p style="margin:0 0 16px">Шейната е заредена, писмата са поправени, а Снежният хакер се отказа и отиде да прави снежни човеци. Ето вашата грамота – тя също е <b>графично изображение</b>.</p>
<canvas id="kmCert" width="1200" height="800" aria-label="Грамота на отбора"></canvas>
<div class="km-row" style="justify-content:center"><button class="btn" type="button" id="kmPng">Изтегли като PNG</button><button class="btn ghost" type="button" id="kmJpg">Изтегли като JPG</button></div>
<p class="km-sz" id="kmSz"></p>
<p class="note">Сравнете размерите на двата файла. Грамотата има големи еднакви области и остър текст – кой формат я пази по-добре и защо?</p></div>
<div class="km-row" style="justify-content:center;margin-top:20px"><button class="btn ghost" type="button" id="kmReset">Нов отбор (изчисти всичко)</button></div>'''),

 ("uchitel", "За учителя", f'''{card("bl", "План за двата часа", table(["Време", "Какво"], [
  ["1. час, 0–5 мин", "Историята и правилата; отбори по 2–3 на компютър; всеки отбор пише името си и натиска „Започни мисията“."],
  ["1. час, 5–40 мин", "Ключалки 1 и 2 (Word и Excel) – преговор. Отборите сами решават реда; учителят само следи и раздава звезди за оформлението."],
  ["2. час, 0–25 мин", "Ключалки 3 и 4 – въведение в графичните изображения: пиксел, растер, разделителна способност, ориентация, осветеност, контраст, формати."],
  ["2. час, 25–35 мин", "Класиране на дъската (времето от лентата долу); обсъждане: какво е пикселът, защо картината в Excel е растерно изображение, PNG или JPG за грамотата."],
  ["2. час, 35–45 мин", "Финал за целия клас: играта „Нагоре или надолу“ с въпросите за 6. клас (учителят – <code>kopai.html#uchitel</code>)."]]))}
{tip("Времето и отключените ключалки се пазят в браузъра – ако страницата се презареди, отборът продължава. За нов отбор на същия компютър – „Нов отбор“ в Сейфа. Отговорите не са в страницата в чист вид – проверяват се чрез код. За бързите отбори – „Коледна работилница“ (пиксел-арт и картичка в Paint).")}
<p style="text-align:center;margin-top:16px"><a class="btn ghost" href="../../igri/kopai.html#uchitel">Отвори „Нагоре или надолу“ (учител)</a> <a class="btn ghost" href="koledna-rabotilnica.html">Коледна работилница</a></p>'''),
]

JS = '''/* ---------- Коледна мисия ---------- */
const LOCKS=''' + LOCKS_JS + ''',HINTS=''' + HINTS_JS + ''',PEN=2,KEY="k6-misiya";
const norm=s=>String(s).toUpperCase().replace(/[\\s.,;:!"„“']/g,"").replace(/[AEOPCXKMHTBY]/g,c=>"АЕОРСХКМНТВУ"["AEOPCXKMHTBY".indexOf(c)]);
const hsh=s=>{let x=5381;for(const c of "itz6|"+norm(s))x=((Math.imul(x,33)>>>0)^c.codePointAt(0))>>>0;return x};
const root=document.body;let st=JSON.parse(localStorage.getItem(KEY)||"null");
const save=()=>localStorage.setItem(KEY,JSON.stringify(st));
const mmss=ms=>{const s=Math.max(0,Math.floor(ms/1000));return String(Math.floor(s/60)).padStart(2,"0")+":"+String(s%60).padStart(2,"0")};
const elapsed=()=>(st.end||Date.now())-st.start+st.pen*60000;
const LSVG=`''' + LOCKSVG + '''`,USVG=`<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="4" y="11" width="16" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 7.5-2"/></svg>`;
function drawLock(L){const el=document.querySelector(`.km-lock[data-lock="${L.n}"]`);if(!el)return;const keep=L.f.map((f,i)=>{const e=document.getElementById(`km${L.n}_${i}`);return e?[e.value,e.className]:null});const ok=st&&st.done.includes(L.n),used=st?st.hints[L.n]||0:0;
  el.className="km-lock"+(ok?" ok":"");
  el.innerHTML=`<h3>${ok?USVG:LSVG}Ключалка ${L.n}: ${L.t}${ok?" – отключена":""}</h3>`+L.f.map((f,i)=>{const id=`km${L.n}_${i}`,dis=!st||ok?" disabled":"";
    const inp=f[2].startsWith("sel:")?`<select id="${id}"${dis}><option value="">– избери –</option>${f[2].slice(4).split("|").map(o=>`<option>${o}</option>`).join("")}</select>`
      :`<input id="${id}" ${f[2]=="num"?'inputmode="numeric"':'autocomplete="off"'}${dis}>`;
    return `<div class="km-f"><label for="${id}">${f[0]}</label>${inp}</div>`}).join("")+
   (ok?`<p class="km-msg ok">Браво! Тази ключалка е отворена.</p>`:st?`<div class="km-row"><button class="btn" type="button" data-try>Отключи</button><button class="btn ghost" type="button" data-hint ${used>=2?"disabled":""}>Подсказка (+${PEN} мин)</button><span class="km-msg" aria-live="polite"></span></div>`:`<p class="km-msg">Първо започнете мисията – горе, в раздел „Мисията“.</p>`)+
   HINTS[L.n].slice(0,used).map(t=>`<div class="km-hint">${t}</div>`).join("");
  if(ok&&st.ans&&st.ans[L.n])L.f.forEach((f,i)=>{const e=document.getElementById(`km${L.n}_${i}`);e.value=st.ans[L.n][i];e.classList.add("good")});
  if(!ok)keep.forEach((k,i)=>{if(k){const e=document.getElementById(`km${L.n}_${i}`);e.value=k[0];e.className=k[1]}});
  const t=el.querySelector("[data-try]");if(t)t.onclick=()=>{let all=true;const vals=[];
    L.f.forEach((f,i)=>{const e=document.getElementById(`km${L.n}_${i}`),v=e.value.trim();vals.push(v);const g=v&&hsh(v)===f[1];if(!g)all=false;e.classList.toggle("good",g);e.classList.toggle("bad",!g)});
    const m=el.querySelector(".km-msg");
    if(all){st.done.push(L.n);(st.ans=st.ans||{})[L.n]=vals;if(st.done.length==4)st.end=Date.now();save();drawLock(L);upd();if(st.end)win()}
    else{m.className="km-msg no";m.textContent="Още не. Зелените полета са верни – поправете червените."}};
  const hb=el.querySelector("[data-hint]");if(hb)hb.onclick=()=>{if(!confirm(`Подсказката добавя ${PEN} минути към времето ви. Сигурни ли сте?`))return;st.hints[L.n]=used+1;st.pen+=PEN;save();drawLock(L);upd()}}
function upd(){root.classList.toggle("km-on",!!st);root.classList.toggle("km-won",!!(st&&st.end));if(!st)return;
  document.querySelectorAll(".km-tn").forEach(e=>e.textContent=st.team);
  document.querySelectorAll(".km-bar .d i").forEach((e,i)=>e.classList.toggle("ok",st.done.includes(i+1)));
  document.querySelectorAll(".km-map a").forEach((e,i)=>e.classList.toggle("ok",st.done.includes(i+1)));
  document.getElementById("kmTime").textContent=mmss(elapsed());document.getElementById("kmPen").textContent=st.pen?`подсказки +${st.pen} мин`:""}
document.getElementById("kmStart").onsubmit=e=>{e.preventDefault();const t=document.getElementById("kmTeam").value.trim();if(!t)return;
  st={team:t,start:Date.now(),pen:0,done:[],hints:{},ans:{}};save();LOCKS.forEach(drawLock);upd();document.getElementById("pismo").scrollIntoView({behavior:"smooth"})};
document.getElementById("kmReset").onclick=()=>{if(!confirm("Да изчистя ли времето и ключалките? (за нов отбор)"))return;localStorage.removeItem(KEY);st=null;LOCKS.forEach(drawLock);upd();scrollTo(0,0)};
LOCKS.forEach(drawLock);upd();setInterval(()=>{if(st&&!st.end)upd()},1000);

/* ---------- снимката за ключалка 4: рисува се тук, после се „поврежда“ (завъртяна, обърната, тъмна и бледа) ---------- */
function photo(){const W=1200,H=900,c=document.createElement("canvas");c.width=W;c.height=H;const x=c.getContext("2d");
  let r=7;const rnd=()=>(r=(r*16807)%2147483647)/2147483647;
  let g=x.createLinearGradient(0,0,0,H);g.addColorStop(0,"#0c1445");g.addColorStop(.6,"#3b4a9a");g.addColorStop(1,"#a5b4e8");x.fillStyle=g;x.fillRect(0,0,W,H);
  x.fillStyle="#fff";for(let i=0;i<160;i++){const s=rnd()*2+.5;x.fillRect(rnd()*W,rnd()*420,s,s)}
  x.fillStyle="#fef3c7";x.beginPath();x.arc(1020,130,58,0,7);x.fill();
  /* работилница */
  x.fillStyle="#7c3f12";x.fillRect(180,330,640,360);
  for(let y=345;y<690;y+=30){x.fillStyle="rgba(0,0,0,.12)";x.fillRect(180,y,640,3)}
  x.fillStyle="#f8fafc";x.beginPath();x.moveTo(130,345);x.lineTo(500,150);x.lineTo(870,345);x.closePath();x.fill();
  x.fillStyle="#991b1b";x.beginPath();x.moveTo(160,345);x.lineTo(500,175);x.lineTo(840,345);x.closePath();x.fill();
  x.fillStyle="#f8fafc";for(let k=0;k<12;k++){x.beginPath();x.arc(170+k*60,345,22,0,Math.PI);x.fill()}
  [[230,420],[660,420]].forEach(([a,b])=>{x.fillStyle="#fde68a";x.fillRect(a,b,110,100);x.strokeStyle="#5b2a0b";x.lineWidth=8;x.strokeRect(a,b,110,100);x.beginPath();x.moveTo(a+55,b);x.lineTo(a+55,b+100);x.moveTo(a,b+50);x.lineTo(a+110,b+50);x.stroke()});
  x.fillStyle="#3f1d06";x.fillRect(430,470,140,220);x.fillStyle="#facc15";x.beginPath();x.arc(548,585,8,0,7);x.fill();
  x.strokeStyle="#15803d";x.lineWidth=14;x.beginPath();x.arc(500,520,30,0,7);x.stroke();x.fillStyle="#dc2626";x.beginPath();x.arc(500,553,9,0,7);x.fill();
  /* табелата с паролата */
  x.fillStyle="#5b2a0b";x.fillRect(318,232,16,110);x.fillRect(666,232,16,110);
  x.fillStyle="#a16207";x.fillRect(300,250,400,90);x.strokeStyle="#422006";x.lineWidth=6;x.strokeRect(300,250,400,90);
  x.fillStyle="#fff7ed";x.textAlign="center";x.font="600 22px Inter,Arial,sans-serif";x.fillText("ПАРОЛАТА Е:",500,280);
  x.font="900 46px Inter,Arial,sans-serif";x.fillText("''' + PHOTO_WORD + '''",500,327);
  /* сняг, елхи, шейна */
  x.fillStyle="#eef2ff";x.beginPath();x.moveTo(0,700);x.bezierCurveTo(300,650,700,720,1200,670);x.lineTo(1200,H);x.lineTo(0,H);x.fill();
  const tree=(a,b,s)=>{x.fillStyle="#14532d";for(let k=0;k<3;k++){x.beginPath();x.moveTo(a-s*(.5-k*.1),b-k*s*.35);x.lineTo(a,b-s*(.7+k*.35));x.lineTo(a+s*(.5-k*.1),b-k*s*.35);x.fill()}x.fillStyle="#5b2a0b";x.fillRect(a-s*.06,b,s*.12,s*.15)};
  tree(70,690,170);tree(960,700,200);tree(1110,680,140);
  x.fillStyle="#b91c1c";x.beginPath();x.moveTo(880,760);x.lineTo(1080,760);x.quadraticCurveTo(1110,700,1060,690);x.lineTo(900,700);x.closePath();x.fill();
  x.strokeStyle="#facc15";x.lineWidth=7;x.beginPath();x.moveTo(860,790);x.lineTo(1100,790);x.quadraticCurveTo(1135,790,1130,760);x.stroke();
  x.fillStyle="#15803d";x.fillRect(930,660,50,40);x.fillStyle="#2563eb";x.fillRect(990,650,45,50);
  x.fillStyle="rgba(255,255,255,.85)";for(let i=0;i<500;i++){const s=rnd()*3+1;x.fillRect(rnd()*W,rnd()*H,s,s)}
  /* повреда: завърта на 90° наляво, обръща огледално, затъмнява и избелява */
  const d=document.createElement("canvas");d.width=H;d.height=W;const y=d.getContext("2d");y.translate(H/2,W/2);y.scale(-1,1);y.rotate(-Math.PI/2);y.drawImage(c,-W/2,-H/2);
  const im=y.getImageData(0,0,H,W),p=im.data,C=-62*2.55,f=259*(C+255)/(255*(259-C)),B=-45*2.55;
  for(let i=0;i<p.length;i+=4)for(let j=0;j<3;j++){const v=f*(p[i+j]-128)+128+B;p[i+j]=v<0?0:v>255?255:v}y.putImageData(im,0,0);return d}
K6.editor("kmEd",{src:photo,tools:["rot","flip","light","save"],title:"Снимката от камерата пред работилницата"});

/* ---------- грамота ---------- */
let certDone=false;
function cert(){const c=document.getElementById("kmCert"),x=c.getContext("2d"),W=1200,H=800;
  let g=x.createLinearGradient(0,0,0,H);g.addColorStop(0,"#0b1f4d");g.addColorStop(1,"#4c1d95");x.fillStyle=g;x.fillRect(0,0,W,H);
  let r=3;const rnd=()=>(r=(r*16807)%2147483647)/2147483647;x.fillStyle="rgba(255,255,255,.7)";for(let i=0;i<260;i++){const s=rnd()*2.5+.5;x.fillRect(rnd()*W,rnd()*H,s,s)}
  x.strokeStyle="#facc15";x.lineWidth=8;x.strokeRect(24,24,W-48,H-48);x.strokeStyle="rgba(250,204,21,.5)";x.lineWidth=2;x.strokeRect(42,42,W-84,H-84);
  const tree=(a,b,s)=>{for(let k=0;k<3;k++){x.fillStyle=k%2?"#16a34a":"#15803d";x.beginPath();x.moveTo(a-s*(.5-k*.1),b-k*s*.32);x.lineTo(a,b-s*(.66+k*.32));x.lineTo(a+s*(.5-k*.1),b-k*s*.32);x.fill()}
    ["#ef4444","#facc15","#38bdf8","#f472b6"].forEach((cl,i)=>{x.fillStyle=cl;x.beginPath();x.arc(a+(i%2?1:-1)*s*.18,b-s*(.2+i*.22),s*.04,0,7);x.fill()});x.fillStyle="#facc15";x.beginPath();for(let i=0;i<10;i++){const t=-Math.PI/2+i*Math.PI/5,q=i%2?s*.05:s*.11;x.lineTo(a+Math.cos(t)*q,b-s*1.32+Math.sin(t)*q)}x.fill()};
  tree(125,720,210);tree(1075,720,210);
  x.textAlign="center";x.fillStyle="#fde68a";x.font="800 30px Inter,Arial,sans-serif";x.fillText("Г Р А М О Т А",W/2,140);
  x.fillStyle="#fff";x.font="600 30px Inter,Arial,sans-serif";x.fillText("Работилницата на Дядо Коледа благодари на отбор",W/2,220);
  x.save();x.shadowColor="rgba(250,204,21,.8)";x.shadowBlur=20;x.fillStyle="#fde68a";let fs=78;x.font=`italic 800 ${fs}px Georgia,serif`;const nm="„"+st.team+"“";while(x.measureText(nm).width>820&&fs>30){fs-=4;x.font=`italic 800 ${fs}px Georgia,serif`}x.fillText(nm,W/2,330);x.restore();
  x.fillStyle="#fff";x.font="600 30px Inter,Arial,sans-serif";x.fillText("за спасяването на Коледата!",W/2,410);
  x.fillStyle="#e9d5ff";x.font="500 24px Inter,Arial,sans-serif";x.fillText("Четири ключалки: Word · Excel · Картина от пиксели · Повредената снимка",W/2,470);
  x.fillStyle="#fde68a";x.font="700 44px 'JetBrains Mono',monospace";x.fillText(mmss(elapsed())+" мин",W/2,560);
  x.fillStyle="#cbd5e1";x.font="500 22px Inter,Arial,sans-serif";x.fillText(st.pen?`(с ${st.pen} мин за подсказки)`:"без нито една подсказка",W/2,600);
  x.fillText(new Date(st.end).toLocaleDateString("bg-BG")+" · КМИТ, 6 клас · IT Зона",W/2,700);
  const sz=async()=>{const b1=await new Promise(q=>c.toBlob(q,"image/png")),b2=await new Promise(q=>c.toBlob(q,"image/jpeg",.85)),k=n=>(n/1024).toFixed(0)+" KB";
    document.getElementById("kmSz").textContent=`1200 × 800 пиксела · като PNG ≈ ${k(b1.size)} · като JPG ≈ ${k(b2.size)}`};sz()}
const dl=(t,ext)=>document.getElementById("kmCert").toBlob(b=>{const a=document.createElement("a");a.href=URL.createObjectURL(b);a.download="gramota-"+norm(st.team).toLowerCase().slice(0,20)+"."+ext;document.body.append(a);a.click();a.remove()},t,.85);
document.getElementById("kmPng").onclick=()=>dl("image/png","png");document.getElementById("kmJpg").onclick=()=>dl("image/jpeg","jpg");
function snow(){const c=document.createElement("canvas");c.className="km-snow";document.body.append(c);const x=c.getContext("2d");c.width=innerWidth;c.height=innerHeight;
  const F=Array.from({length:140},()=>({x:Math.random()*c.width,y:-Math.random()*c.height,s:Math.random()*3+2,v:Math.random()*2+1.5,col:["#fde68a","#fff","#f472b6","#34d399","#60a5fa"][Math.floor(Math.random()*5)]}));let t0=performance.now();
  (function f(t){x.clearRect(0,0,c.width,c.height);F.forEach(p=>{p.y+=p.v;p.x+=Math.sin((t+p.s*500)/500);x.fillStyle=p.col;x.fillRect(p.x,p.y,p.s*2,p.s)});if(t-t0<6000)requestAnimationFrame(f);else c.remove()})(t0)}
function win(){upd();cert();certDone=true;snow();document.getElementById("seif").scrollIntoView({behavior:"smooth"})}
if(st&&st.end){cert();certDone=true}'''

