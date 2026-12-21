# Готовият .pptx с примерното решение на „Анимирана коледна картичка“ (7. клас, k42.py).
# Фигурите се правят с python-pptx, а анимациите (Пулсиране, Път на движение – линии надолу, Избледняване,
# всички „С предишния“, повторение „До края на слайда“) се записват направо като XML в <p:timing>.
from pptx import Presentation
from pptx.util import Emu, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from lxml import etree
import math, io

U = 12700  # 1 единица от картинката 960×540 = 12700 EMU (слайд 16:9 = 12192000 × 6858000)
NSP = "http://schemas.openxmlformats.org/presentationml/2006/main"
NSA = "http://schemas.openxmlformats.org/drawingml/2006/main"
STARS = [[60, 40], [150, 90], [210, 30], [420, 60], [520, 110], [560, 40], [640, 80], [760, 30], [820, 150], [910, 200], [700, 170], [480, 180], [90, 190], [30, 300], [930, 330], [600, 250]]


def rgb(h): return RGBColor.from_string(h.lstrip("#").upper())


def shape(sl, kind, x, y, w, h, fill, name, line=None):
    s = sl.shapes.add_shape(kind, Emu(round(x * U)), Emu(round(y * U)), Emu(round(w * U)), Emu(round(h * U)))
    s.name = name
    s.fill.solid(); s.fill.fore_color.rgb = rgb(fill)
    if line: s.line.color.rgb = rgb(line[0]); s.line.width = Pt(line[1])
    else: s.line.fill.background()
    s.shadow.inherit = False
    return s


def poly(sl, pts, name, fill=None, line=None, closed=True):
    fb = sl.shapes.build_freeform(round(pts[0][0] * U), round(pts[0][1] * U), scale=1.0)
    fb.add_line_segments([(round(x * U), round(y * U)) for x, y in pts[1:]], close=closed)
    s = fb.convert_to_shape(); s.name = name
    if fill: s.fill.solid(); s.fill.fore_color.rgb = rgb(fill)
    else: s.fill.background()
    if line: s.line.color.rgb = rgb(line[0]); s.line.width = Pt(line[1])
    else: s.line.fill.background()
    s.shadow.inherit = False
    return s


def wave(x0, x1, y, amp, n=40, k=3):
    return [(x0 + (x1 - x0) * i / n, y + amp * math.sin(i / n * k * 2 * math.pi)) for i in range(n + 1)]


def speaker_png():
    """иконката на звука (по време на показване е скрита)"""
    from PIL import Image, ImageDraw
    im = Image.new("RGBA", (128, 128), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.polygon([(18, 48), (44, 48), (74, 20), (74, 108), (44, 80), (18, 80)], fill=(255, 255, 255, 255))
    for r in (22, 40): d.arc((74 - r, 64 - r, 74 + r, 64 + r), -50, 50, fill=(255, 255, 255, 255), width=8)
    b = io.BytesIO(); im.save(b, "PNG"); b.seek(0); return b


def add_audio(sl, mp3, dur):
    """вгражда .mp3 в слайда като звук (както „Вмъкване → Аудио → Аудио на моя компютър“); връща id на фигурата"""
    from pptx.opc.package import Part
    from pptx.opc.packuri import PackURI
    part = sl.part
    media = Part(PackURI("/ppt/media/media1.mp3"), "audio/mpeg", part.package, open(mp3, "rb").read())
    r_link = part.relate_to(media, "http://schemas.openxmlformats.org/officeDocument/2006/relationships/audio")
    r_emb = part.relate_to(media, "http://schemas.microsoft.com/office/2007/relationships/media")
    _, r_img = part.get_or_add_image_part(speaker_png())
    sid = max(int(e.get("id")) for e in sl._element.iter("{%s}cNvPr" % NSP)) + 1
    NSR = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
    pic = etree.fromstring(f'''<p:pic xmlns:p="{NSP}" xmlns:a="{NSA}" xmlns:r="{NSR}"><p:nvPicPr>
<p:cNvPr id="{sid}" name="Коледна мелодия"><a:hlinkClick r:id="" action="ppaction://media"/></p:cNvPr>
<p:cNvPicPr><a:picLocks noChangeAspect="1"/></p:cNvPicPr>
<p:nvPr><a:audioFile r:link="{r_link}"/><p:extLst><p:ext uri="{{DAA4B4D4-6D71-4841-9C94-3DA2B3DF9D8B}}"><p14:media xmlns:p14="http://schemas.microsoft.com/office/powerpoint/2010/main" r:embed="{r_emb}"/></p:ext></p:extLst></p:nvPr>
</p:nvPicPr><p:blipFill><a:blip r:embed="{r_img}"/><a:stretch><a:fillRect/></a:stretch></p:blipFill>
<p:spPr><a:xfrm><a:off x="{904 * U}" y="{14 * U}"/><a:ext cx="{40 * U}" cy="{40 * U}"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom></p:spPr></p:pic>''')
    sl.shapes._spTree.append(pic)
    return sid


# ---------- анимации ----------
class T:
    def __init__(s): s.n = 4; s.items = []; s.bld = []; s.extra = ''
    def id(s): s.n += 1; return s.n
    def tgt(s, sp): return f'<p:tgtEl><p:spTgt spid="{sp}"/></p:tgtEl>'

    def pulse(s, sp, dur, delay, scale=1.35):
        """Пулсиране (подчертаване), повторение „До края на слайда“"""
        a, b, c = s.id(), s.id(), s.id(); d = round(dur * 1000)
        s.items.append(f'<p:par><p:cTn id="{a}" presetID="26" presetClass="emph" presetSubtype="0" repeatCount="indefinite" fill="hold" grpId="0" nodeType="withEffect">'
            f'<p:stCondLst><p:cond delay="{round(delay * 1000)}"/></p:stCondLst><p:childTnLst>'
            f'<p:animEffect transition="out" filter="fade"><p:cBhvr><p:cTn id="{b}" dur="{d}" tmFilter="0, 0; .2, .5; .8, .5; 1, 0"/>{s.tgt(sp)}</p:cBhvr></p:animEffect>'
            f'<p:animScale><p:cBhvr><p:cTn id="{c}" dur="{d // 2}" autoRev="1" fill="hold"/>{s.tgt(sp)}</p:cBhvr><p:by x="{round(scale * 100000)}" y="{round(scale * 100000)}"/></p:animScale>'
            '</p:childTnLst></p:cTn></p:par>')
        s.bld.append(f'<p:bldP spid="{sp}" grpId="0" animBg="1"/>')

    def down(s, sp, dur, delay, dy):
        """Път на движение: Линии, надолу (dy – част от височината на слайда), без плавно начало/край, повторение"""
        a, b = s.id(), s.id()
        s.items.append(f'<p:par><p:cTn id="{a}" presetID="42" presetClass="path" presetSubtype="0" repeatCount="indefinite" fill="hold" grpId="0" nodeType="withEffect">'
            f'<p:stCondLst><p:cond delay="{round(delay * 1000)}"/></p:stCondLst><p:childTnLst>'
            f'<p:animMotion origin="layout" path="M 0 0 L 0 {dy:.4f} E" pathEditMode="relative" rAng="0" ptsTypes="AA"><p:cBhvr>'
            f'<p:cTn id="{b}" dur="{round(dur * 1000)}" fill="hold"/>{s.tgt(sp)}<p:attrNameLst><p:attrName>ppt_x</p:attrName><p:attrName>ppt_y</p:attrName></p:attrNameLst>'
            f'</p:cBhvr><p:rCtr x="0" y="{round(dy * 50000)}"/></p:animMotion></p:childTnLst></p:cTn></p:par>')
        s.bld.append(f'<p:bldP spid="{sp}" grpId="0" animBg="1"/>')

    def fade(s, sp, dur, delay, text=True):
        """Избледняване (влизане)"""
        a, b, c = s.id(), s.id(), s.id()
        s.items.append(f'<p:par><p:cTn id="{a}" presetID="10" presetClass="entr" presetSubtype="0" fill="hold" grpId="0" nodeType="withEffect">'
            f'<p:stCondLst><p:cond delay="{round(delay * 1000)}"/></p:stCondLst><p:childTnLst>'
            f'<p:set><p:cBhvr><p:cTn id="{b}" dur="1" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst></p:cTn>{s.tgt(sp)}'
            '<p:attrNameLst><p:attrName>style.visibility</p:attrName></p:attrNameLst></p:cBhvr><p:to><p:strVal val="visible"/></p:to></p:set>'
            f'<p:animEffect transition="in" filter="fade"><p:cBhvr><p:cTn id="{c}" dur="{round(dur * 1000)}"/>{s.tgt(sp)}</p:cBhvr></p:animEffect>'
            '</p:childTnLst></p:cTn></p:par>')
        s.bld.append(f'<p:bldP spid="{sp}" grpId="0"{"" if text else " animBg=\"1\""}/>')

    def media(s, sp, dur):
        """звук: пуска се „С предишния“ (автоматично), повтаря се до спиране, скрит по време на показване"""
        a, b, c = s.id(), s.id(), s.id()
        s.items.append(f'<p:par><p:cTn id="{a}" presetID="1" presetClass="mediacall" presetSubtype="0" fill="hold" nodeType="withEffect">'
            '<p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>'
            f'<p:cmd type="call" cmd="playFrom(0.0)"><p:cBhvr><p:cTn id="{b}" dur="{round(dur * 1000)}" fill="hold"/>{s.tgt(sp)}</p:cBhvr></p:cmd>'
            '</p:childTnLst></p:cTn></p:par>')
        s.extra += (f'<p:audio><p:cMediaNode vol="80000" showWhenStopped="0"><p:cTn id="{c}" repeatCount="indefinite" fill="hold" display="0">'
            '<p:stCondLst><p:cond delay="indefinite"/></p:stCondLst><p:endCondLst><p:cond evt="onStopAudio" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:endCondLst>'
            f'</p:cTn>{s.tgt(sp)}</p:cMediaNode></p:audio>')

    def xml(s):
        return (f'<p:timing xmlns:p="{NSP}"><p:tnLst><p:par><p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot"><p:childTnLst>'
                '<p:seq concurrent="1" nextAc="seek"><p:cTn id="2" dur="indefinite" nodeType="mainSeq"><p:childTnLst>'
                '<p:par><p:cTn id="3" fill="hold"><p:stCondLst><p:cond delay="indefinite"/><p:cond evt="onBegin" delay="0"><p:tn val="2"/></p:cond></p:stCondLst><p:childTnLst>'
                '<p:par><p:cTn id="4" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>' + ''.join(s.items) +
                '</p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn>'
                '<p:prevCondLst><p:cond evt="onPrev" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:prevCondLst>'
                '<p:nextCondLst><p:cond evt="onNext" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:nextCondLst></p:seq>' + s.extra +
                '</p:childTnLst></p:cTn></p:par></p:tnLst><p:bldLst>' + ''.join(s.bld) + '</p:bldLst></p:timing>')


def make(path, lights, snow, greet, audio=None):
    pr = Presentation(); pr.slide_width = Emu(960 * U); pr.slide_height = Emu(540 * U)
    sl = pr.slides.add_slide(pr.slide_layouts[6])  # празен слайд
    sl.background.fill.solid(); sl.background.fill.fore_color.rgb = rgb("#0B1D4A")
    O = MSO_SHAPE
    for i, (x, y) in enumerate(STARS): shape(sl, O.OVAL, x - 2, y - 2, 4, 4, "#E0E7FF", f"Звездичка {i + 1}")
    shape(sl, O.OVAL, 826, 44, 68, 68, "#FEF3C7", "Луна"); shape(sl, O.OVAL, 846, 38, 60, 60, "#0B1D4A", "Сянка на луната")
    poly(sl, [(x, y) for x, y in wave(0, 960, 488, 8, 48, 2)] + [(960, 540), (0, 540)], "Сняг на земята", fill="#F8FAFC")
    shape(sl, O.RECTANGLE, 276, 418, 48, 58, "#7C4A24", "Ствол")
    for name, (ay, by, hw, col, cap) in [("Триъгълник 3 (долу)", (230, 420, 160, "#166534", 7)), ("Триъгълник 2", (172, 332, 125, "#15803D", 6)), ("Триъгълник 1 (горе)", (122, 252, 90, "#16A34A", 5))]:
        shape(sl, O.ISOSCELES_TRIANGLE, 300 - hw, ay, 2 * hw, by - ay, col, name)
        poly(sl, wave(300 - hw + 6, 300 + hw - 4, by - 6, 4, 24, 2), "Сняг по " + name.split(" (")[0].lower(), line=("#F8FAFC", cap * .75), closed=False)
    star = shape(sl, O.STAR_5_POINT, 273, 93, 54, 52, "#FACC15", "Звезда", line=("#FDE68A", 1.5))
    T_ = T(); T_.pulse(star.shape_id, 1.5, 0, 1.2)
    for i, l in enumerate(lights):
        s = shape(sl, O.OVAL, l["x"] - 8, l["y"] - 8, 16, 16, l["c"], f"Лампичка {i + 1}", line=("#FFFFFF", 1)); T_.pulse(s.shape_id, l["dur"], l["dl"])
    for i, f in enumerate(snow):
        r = f["r"]; s = shape(sl, O.OVAL, f["x"] - r, -40 - r, 2 * r, 2 * r, "#FFFFFF", f"Снежинка {i + 1}")
        T_.down(s.shape_id, f["dur"], f["dl"], 630 / 540)
    # поздрав (WordArt): златист преливащ цвят с тъмночервен контур
    tb = sl.shapes.add_textbox(Emu(430 * U), Emu(170 * U), Emu(520 * U), Emu(150 * U)); tb.name = "Поздрав (WordArt)"
    tf = tb.text_frame; tf.word_wrap = True; tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    for k, (txt, sz) in enumerate([("Весела Коледа!", 46), ("Честита Нова 2027 година!", 22)]):
        p = tf.paragraphs[0] if k == 0 else tf.add_paragraph(); p.alignment = PP_ALIGN.CENTER
        r = p.add_run(); r.text = txt; f = r.font; f.size = Pt(sz); f.italic = True; f.bold = k == 0; f.name = "Georgia"
        rp = r._r.get_or_add_rPr()
        for e in list(rp): rp.remove(e)
        fill = ('<a:gradFill><a:gsLst><a:gs pos="0"><a:srgbClr val="FDE68A"/></a:gs><a:gs pos="55000"><a:srgbClr val="F59E0B"/></a:gs><a:gs pos="100000"><a:srgbClr val="B45309"/></a:gs></a:gsLst><a:lin ang="5400000" scaled="0"/></a:gradFill>'
                if k == 0 else '<a:solidFill><a:srgbClr val="F8FAFC"/></a:solidFill>')
        ln = '<a:ln w="15875"><a:solidFill><a:srgbClr val="7F1D1D"/></a:solidFill></a:ln>' if k == 0 else ''
        for e in etree.fromstring(f'<x xmlns:a="{NSA}">{ln}{fill}<a:latin typeface="Georgia"/></x>'): rp.append(e)
    T_.fade(tb.shape_id, greet["dur"], greet["dl"])
    if audio: T_.media(add_audio(sl, *audio), audio[1])
    # анимациите: <p:timing> след <p:clrMapOvr>
    sld = sl._element
    sld.append(etree.fromstring(T_.xml()))
    pr.save(path)
