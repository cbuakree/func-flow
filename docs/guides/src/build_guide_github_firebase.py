import os
import datetime, sys
from docx import Document
from docx.shared import Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

now = datetime.datetime.utcnow() + datetime.timedelta(hours=7)
STAMP = os.environ.get("GSTAMP") or now.strftime("%Y%m%d-%H%M")
VER = STAMP[:4]+"-"+STAMP[4:6]+"-"+STAMP[6:8]+" "+STAMP[9:11]+":"+STAMP[11:13]
OUT = sys.argv[1] + f"/คู่มือ_GitHub_Firebase_{STAMP}.docx"
FONT = os.environ.get("GFONT","Tahoma"); NAVY = RGBColor(0x1F,0x3A,0x5F)

d = Document()
for s in d.sections:
    s.left_margin = s.right_margin = Cm(2); s.top_margin = s.bottom_margin = Cm(1.8)
def setfont(style, size=None, bold=None, color=None):
    st = d.styles[style]; st.font.name = FONT
    rpr = st.element.get_or_add_rPr(); rf = rpr.find(qn('w:rFonts'))
    if rf is None: rf = OxmlElement('w:rFonts'); rpr.append(rf)
    for a in ('w:ascii','w:hAnsi','w:cs','w:eastAsia'): rf.set(qn(a), FONT)
    if size: st.font.size = Pt(size)
    szcs = OxmlElement('w:szCs'); szcs.set(qn('w:val'), str(int((size or 10)*2))); rpr.append(szcs)
    if bold is not None: st.font.bold = bold
    if color: st.font.color.rgb = color
setfont('Normal', 10)
setfont('Title', 20, True, NAVY)
setfont('Heading 1', 14, True, NAVY); setfont('Heading 2', 12, True, NAVY); setfont('Heading 3', 10.5, True, NAVY)
for st in ('List Bullet','List Number'): setfont(st, 10)
d.styles['Normal'].paragraph_format.space_after = Pt(4)

def shade(cell, hexc):
    tcPr = cell._tc.get_or_add_tcPr(); sh = OxmlElement('w:shd')
    sh.set(qn('w:val'),'clear'); sh.set(qn('w:color'),'auto'); sh.set(qn('w:fill'),hexc); tcPr.append(sh)

def rich(p, text):
    # **bold** and `code`
    import re
    for part in re.split(r'(\*\*[^*]+\*\*|`[^`]+`)', text):
        if not part: continue
        if part.startswith('**'): r = p.add_run(part[2:-2]); r.bold = True
        elif part.startswith('`'):
            r = p.add_run(part[1:-1]); r.font.name = 'Consolas'; r.font.color.rgb = RGBColor(0xA0,0x30,0x30)
        else: p.add_run(part)
    return p
def P(t): return rich(d.add_paragraph(), t)
def B(t, lvl=0):
    p = rich(d.add_paragraph(style='List Bullet'), t)
    if lvl: p.paragraph_format.left_indent = Cm(0.63*(lvl+1))
    return p
def N(items):
    for i, t in enumerate(items, 1):
        p = d.add_paragraph(); p.paragraph_format.left_indent = Cm(0.8); p.paragraph_format.first_line_indent = Cm(-0.6)
        rich(p, f"{i}.  " + t)
def H(t, l): d.add_heading(t, l)
def T(head, rows, widths=None):
    t = d.add_table(rows=1, cols=len(head)); t.style = 'Table Grid'
    for i, h in enumerate(head):
        c = t.rows[0].cells[i]; c.text = ''; r = c.paragraphs[0].add_run(h); r.bold = True
        r.font.color.rgb = RGBColor(0xFF,0xFF,0xFF); shade(c, '1F3A5F')
    for row in rows:
        cs = t.add_row().cells
        for i, v in enumerate(row): cs[i].text = ''; rich(cs[i].paragraphs[0], v)
    if widths:
        for row in t.rows:
            for i, w in enumerate(widths): row.cells[i].width = Cm(w)
    d.add_paragraph()
def NOTE(t, color='FFF4D6'):
    tb = d.add_table(rows=1, cols=1); tb.style = 'Table Grid'; c = tb.rows[0].cells[0]; shade(c, color)
    c.text = ''; rich(c.paragraphs[0], t); d.add_paragraph()
def CODE(text):
    tb = d.add_table(rows=1, cols=1); tb.style = 'Table Grid'; c = tb.rows[0].cells[0]; shade(c, 'F2F2F2'); c.text = ''
    p = c.paragraphs[0]
    for i, line in enumerate(text.split('\n')):
        r = p.add_run(line); r.font.name = 'Consolas'; r.font.size = Pt(8)
        if i < len(text.split('\n'))-1: r.add_break()
    d.add_paragraph()

# footer
fp = d.sections[0].footer.paragraphs[0]; fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
fr = fp.add_run(f"คู่มือการใช้งาน GitHub และ Firebase · Rules & Flow Builder · Ver {VER}"); fr.font.size = Pt(8); fr.font.color.rgb = RGBColor(0x80,0x80,0x80)

# ===== Cover
d.add_paragraph().add_run().add_break()
tp = d.add_paragraph(style='Title'); tp.add_run("คู่มือการใช้งาน GitHub และ Firebase")
sp = d.add_paragraph(); r = sp.add_run("สำหรับเครื่องมือ Rules & Flow Builder (หน้าเว็บ cbuakree.github.io/func-flow)"); r.font.size = Pt(12); r.font.color.rgb = NAVY
T(["หัวข้อ", "รายละเอียด"], [
    ["เอกสาร", "คู่มือการใช้งานและดูแลระบบ GitHub Pages และ Firebase"],
    ["เวอร์ชันเอกสาร", f"Ver {VER} (เวลากรุงเทพฯ)"],
    ["ใช้กับหน้าเว็บ", "Ver 2026-12-06 02:48 ขึ้นไป (ไฟล์ index_20261206-0248.html)"],
    ["หน้าเว็บ (GitHub Pages)", "https://cbuakree.github.io/func-flow/"],
    ["Repository", "cbuakree/func-flow (Public) ไฟล์หลักชื่อ index.html"],
    ["Firebase Project", "func-flow (Authentication: Google · Firestore Database)"],
    ["ผู้ใช้เอกสาร", "เจ้าของระบบ ผู้ดูแลการอัปเดตหน้าเว็บ และสมาชิกทีม"],
], [4.5, 12.5])

# ===== 1
H("1. ภาพรวมระบบ", 1)
P("เครื่องมือ Rules & Flow Builder เปิดใช้งานได้ 2 ช่องทาง แต่ละช่องทางเก็บข้อมูลคนละที่ และใช้บัญชีต่างกัน ดังนี้")
T(["ช่องทาง", "ใช้บัญชี", "ข้อมูลเก็บที่", "AI Scenario ใช้"], [
    ["**หน้า GitHub** cbuakree.github.io/func-flow", "Google (เข้าสู่ระบบในหน้าเว็บ)", "Firebase Firestore โปรเจกต์ func-flow", "Gemini ผ่าน Firebase AI Logic"],
    ["**ลิงก์ Claude** (Artifact)", "claude.ai", "ที่เก็บของ claude.ai แยกตามผู้ใช้", "Claude"],
    ["ยังไม่ได้เข้าสู่ระบบ", "-", "เบราว์เซอร์เครื่องนั้นเท่านั้น", "-"],
], [4.5, 3.5, 4.5, 4.5])
P("บทบาทของแต่ละบริการ")
B("**GitHub** ใช้วางไฟล์หน้าเว็บ (index.html) เท่านั้น ไม่ได้เก็บข้อมูลกฎหรือ Flow บัญชี GitHub จึงไม่จำเป็นต้องเป็นบัญชีเดียวกับบัญชีที่ใช้เข้าสู่ระบบในหน้าเว็บ")
B("**Firebase Authentication** ให้ผู้ใช้เข้าสู่ระบบด้วยบัญชี Google")
B("**Firebase Firestore** เก็บโปรไฟล์ กฎ และ Flow เพื่อให้ทุกเครื่องเห็นข้อมูลชุดเดียวกัน ทั้งพื้นที่ส่วนตัวและพื้นที่ทีม")
B("**Firebase AI Logic** ให้หน้า GitHub เรียกใช้ Gemini สำหรับ AI Scenario โดยไม่ต้องมี Server และไม่ต้องใช้ API Key แยก")
NOTE("**สำคัญ:** ข้อมูลบนลิงก์ Claude และบนหน้า GitHub เป็นคนละที่เก็บกัน ถ้าจะย้ายข้อมูลระหว่างสองที่ ให้ใช้ ⤓ สำรองข้อมูลทั้งหมด และ ⤒ นำเข้าข้อมูลสำรอง (หัวข้อ 3.5)")

# ===== 2
H("2. GitHub: การอัปเดตหน้าเว็บ", 1)
H("2.1 กติกาการตั้งชื่อไฟล์", 2)
B("ไฟล์หน้าเว็บทุกเวอร์ชันจะชื่อ `index_YYYYMMDD-HHMM.html` ตามวันเวลาที่สร้าง (เวลากรุงเทพฯ) เช่น `index_20261206-0248.html` เก็บอยู่ในโฟลเดอร์ github-upload ของโปรเจกต์")
B("ในหน้าเว็บจะมีเลขเวอร์ชันเดียวกันแสดงข้างชื่อเครื่องมือ เช่น **Ver 2026-12-06 02:48** ใช้ตรวจว่าหน้าที่เปิดอยู่เป็นเวอร์ชันไหน")
B("GitHub Pages ต้องใช้ไฟล์ชื่อ `index.html` จึงต้อง**เปลี่ยนชื่อก่อนอัปโหลด**ทุกครั้ง")
H("2.2 ขั้นตอนอัปโหลดเวอร์ชันใหม่", 2)
N([
    "ดาวน์โหลดไฟล์ `index_YYYYMMDD-HHMM.html` เวอร์ชันล่าสุด แล้วเปลี่ยนชื่อเป็น `index.html`",
    "เข้า https://github.com/cbuakree/func-flow แล้วเข้าสู่ระบบด้วยบัญชี GitHub ที่เป็นเจ้าของ Repository",
    "กด **Add file → Upload files** แล้วลากไฟล์ index.html ลงไป ไฟล์ใหม่จะแทนที่ไฟล์เดิมที่ชื่อเดียวกัน",
    "ช่อง Commit message ใส่เวอร์ชัน เช่น `Ver 2026-12-06 02:48` เพื่อดูย้อนหลังได้ แล้วกด **Commit changes**",
    "รอประมาณ 1 ถึง 10 นาที ให้ GitHub Pages เผยแพร่ (ดูสถานะได้ที่แท็บ Actions ของ Repository)",
    "เปิด https://cbuakree.github.io/func-flow/ แล้วกด **Ctrl+F5** (มือถือ: ปิดแท็บแล้วเปิดใหม่ หรือเติม `?v=0248` ท้ายลิงก์) จากนั้นตรวจว่าเลข Ver ตรงกับไฟล์ที่อัปโหลด",
])
NOTE("ข้อมูลกฎและ Flow **ไม่หาย**เมื่ออัปโหลดหน้าเว็บใหม่ เพราะข้อมูลอยู่ใน Firestore (หรือในเบราว์เซอร์) ไม่ได้อยู่ในไฟล์ index.html")
H("2.3 การย้อนกลับเวอร์ชันเดิม", 2)
P("ถ้าเวอร์ชันใหม่มีปัญหา ให้นำไฟล์ `index_…html` เวอร์ชันก่อนหน้า เปลี่ยนชื่อเป็น index.html แล้วอัปโหลดทับตามขั้นตอน 2.2 หรือดูประวัติไฟล์ได้ที่ปุ่ม History ในหน้าไฟล์ index.html บน GitHub")
H("2.4 ข้อควรระวัง", 2)
B("Repository ตั้งเป็น Public ทุกคนที่มีลิงก์เปิดหน้าเว็บได้ แต่**มองไม่เห็นข้อมูล** เพราะข้อมูลต้องเข้าสู่ระบบ Google และถูกจำกัดสิทธิ์ด้วย Firestore Rules")
B("ค่า firebaseConfig (apiKey, projectId ฯลฯ) ที่ฝังในหน้าเว็บไม่ใช่รหัสลับ เปิดเผยได้ตามปกติ ความปลอดภัยของข้อมูลมาจาก Firestore Rules")
B("ห้ามเปลี่ยนชื่อ Repository หรือชื่อผู้ใช้ GitHub เพราะลิงก์หน้าเว็บและ Authorized domain ใน Firebase จะใช้ไม่ได้")
B("กรณีฝังหน้าเว็บใน SharePoint (Embed web part) ต้องเพิ่มโดเมน SharePoint ของบริษัทใน Authorized domains (หัวข้อ 3.1) และหน้าต่างเข้าสู่ระบบ Google ภายในกรอบ SharePoint อาจถูกบล็อกตามนโยบายบริษัท ควรทดสอบก่อนใช้งานจริง")

# ===== 3
H("3. Firebase: การตั้งค่าและการใช้งาน", 1)
P("Firebase Console: https://console.firebase.google.com เลือกโปรเจกต์ **func-flow** การตั้งค่าในหัวข้อ 3.1 ทำไว้แล้ว ใช้เป็นข้อมูลอ้างอิงเมื่อต้องตรวจหรือสร้างใหม่")
H("3.1 การตั้งค่าพื้นฐาน (ทำครั้งเดียว)", 2)
T(["เมนูใน Firebase Console", "ค่าที่ต้องตั้ง"], [
    ["Build → Authentication → Sign-in method", "เปิดใช้ **Google**"],
    ["Authentication → Settings → Authorized domains", "มี `cbuakree.github.io` (และโดเมน SharePoint ถ้าจะฝังหน้าเว็บ)"],
    ["Build → Firestore Database", "สร้างแบบ Production mode, Location `asia-southeast1 (Singapore)`"],
    ["Firestore → แท็บ Rules", "วาง Rules ชุดทีม (หัวข้อ 3.2) แล้วกด Publish"],
    ["Project settings → General → Your apps", "Web app ที่ให้ค่า firebaseConfig ซึ่งฝังในหน้าเว็บแล้ว"],
    ["AI Logic", "Get started → Gemini Developer API (หัวข้อ 3.6)"],
], [7, 10])
H("3.2 การวาง Firestore Rules (สิทธิ์การเข้าถึงข้อมูล)", 2)
P("Rules กำหนดว่าใครอ่านหรือเขียนข้อมูลส่วนไหนได้ ชุดปัจจุบันคือไฟล์ `firestore-rules-team_20261205-0219.txt` ซึ่งรองรับทั้งพื้นที่ส่วนตัวและโหมดทีม")
N([
    "Firebase Console → Firestore Database → แท็บ **Rules**",
    "ลบข้อความเดิมทั้งหมด แล้ววางข้อความทั้งหมดจากไฟล์ Rules",
    "กด **Publish** แล้วรอประมาณ 1 นาทีให้มีผล",
])
T(["ส่วนข้อมูล", "อ่านได้", "เขียนได้"], [
    ["`users/{uid}/…` พื้นที่ส่วนตัว", "เจ้าของบัญชีเท่านั้น", "เจ้าของบัญชีเท่านั้น"],
    ["`teams/{owner}` รายชื่อสมาชิกทีม", "เจ้าของทีมและสมาชิก", "เจ้าของทีมเท่านั้น"],
    ["`teams/{owner}/rfb/…` ข้อมูลทีม", "เจ้าของทีมและสมาชิกทุกคน", "เจ้าของทีมและสมาชิกสิทธิ์ แก้ไขได้"],
], [6, 5.5, 5.5])
P("ข้อความ Rules ชุดปัจจุบัน")
CODE(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'firebase', 'firestore-rules-team_20261205-0219.txt'), encoding='utf-8').read().strip())
H("3.3 การเข้าสู่ระบบและการซิงก์ข้อมูล", 2)
N([
    "เปิดหน้าเว็บ แล้วกด **🔑 เข้าสู่ระบบ Google** ที่แถวโปรไฟล์ หรือที่เมนู **⚙ ตั้งค่า → บัญชี Google**",
    "เลือกหรือสร้างโปรไฟล์ แล้วกด **💾 บันทึก** (Ctrl+S) ระบบจะซิงก์เฉพาะข้อมูลที่บันทึกเป็นโปรไฟล์แล้วเท่านั้น",
    "เมื่อซิงก์สำเร็จ ใต้แถวโปรไฟล์จะขึ้น **✓ ซิงก์แล้ว** พร้อมเวลา",
    "เครื่องอื่นเข้าสู่ระบบด้วย**บัญชี Google เดียวกัน** ระบบจะเปิดโปรไฟล์ล่าสุดให้ การแก้ไขจากเครื่องหนึ่งจะเห็นที่อีกเครื่องภายในประมาณ 30 วินาที หรือทันทีเมื่อสลับกลับมาที่หน้านั้น",
])
B("ถ้าสองเครื่องแก้พร้อมกัน ระบบจะให้เลือก **โหลดของอีกเครื่อง** หรือ **ใช้ของเครื่องนี้** ข้อมูลจะไม่ถูกทับโดยไม่แจ้ง")
B("กด **ออกจากระบบ** ได้ที่ ⚙ ตั้งค่า หลังออกจากระบบ ข้อมูลที่แก้จะเก็บในเบราว์เซอร์นั้นเท่านั้น")
H("3.4 โหมดทีม (ใช้ข้อมูลชุดเดียวกันหลายคน)", 2)
P("ต้องวาง Rules ชุดทีมตามหัวข้อ 3.2 ก่อน สิทธิ์ของสมาชิกมี 2 แบบ")
B("**แก้ไขได้** เปิดดู แก้ไข และบันทึกข้อมูลทีมได้")
B("**ดูอย่างเดียว** เปิดดูและ Export ได้ แต่บันทึกไม่ได้")
P("**เจ้าของทีม: สร้างทีม (ครั้งเดียว)**")
N([
    "เข้าสู่ระบบ Google แล้วกดปุ่ม **👥 ทีม** ข้างช่องพื้นที่ทำงาน",
    "ตั้งชื่อทีม ใส่อีเมล Google ของสมาชิกทีละคน เลือกสิทธิ์ กด ＋ เพิ่ม แล้วกด **สร้างทีม**",
    "ระบบจะสลับไปพื้นที่ทีมให้ กด **💾 บันทึก** หนึ่งครั้งเพื่อคัดลอกโปรไฟล์ที่เปิดอยู่เข้าทีม ถ้ามีหลายโปรไฟล์ให้สลับแล้วบันทึกทีละโปรไฟล์ หรือใช้สำรองและนำเข้าข้อมูลสำรองในพื้นที่ทีม",
    "เพิ่มหรือลบสมาชิกภายหลัง: กด 👥 ทีม แก้รายชื่อ แล้วกด **บันทึกทีม**",
])
P("**สมาชิก:** เปิดหน้าเว็บ เข้าสู่ระบบด้วยอีเมลที่เจ้าของเพิ่มไว้ แล้วเลือก **ทีม: …** ที่ช่องพื้นที่ทำงาน")
H("3.5 การย้ายข้อมูลระหว่างเครื่องหรือระหว่างลิงก์", 2)
N([
    "ในหน้าที่มีข้อมูลต้นทาง เปิดเมนู **📁 ข้อมูล → ⤓ สำรองข้อมูลทั้งหมด** จะได้ไฟล์ `RulesFlow_Backup_….json`",
    "ไปที่หน้าปลายทาง (เช่น หน้า GitHub ที่เข้าสู่ระบบแล้ว หรือพื้นที่ทีม) เปิด **📁 ข้อมูล → ⤒ นำเข้าข้อมูลสำรอง** แล้วเลือกไฟล์ .json",
    "ระบบจะเพิ่มโปรไฟล์เข้าไป ไม่ลบโปรไฟล์เดิม",
])
P("ทางเลือก: Export Excel จากต้นทาง แล้ว Import Excel ที่ปลายทาง จากนั้นกดบันทึกเป็นโปรไฟล์")
H("3.6 AI Scenario บนหน้า GitHub (Gemini ผ่าน Firebase AI Logic)", 2)
P("**ตั้งค่าครั้งเดียว**")
N([
    "Firebase Console → เลือกโปรเจกต์ func-flow → เมนู **AI Logic** → กด **Get started**",
    "เลือก **Gemini Developer API** แล้วกดเปิดใช้งาน (ไม่ต้องอัปเกรดเป็น Blaze และไม่ต้องสร้าง API Key เอง)",
    "ในหน้าเว็บต้องเข้าสู่ระบบ Google ก่อน ปุ่ม AI จึงจะใช้งานได้",
])
P("**การใช้งาน:** แท็บ Flow → **🧪 สร้าง Scenario** → เลือกหัวข้อ (Flow / กฎหลัก / Rule) → แท็บ 🤖 AI แล้วพิมพ์โจทย์")
B("รุ่นเริ่มต้นคือ `gemini-2.5-flash` ถ้า Google เลิกให้บริการรุ่นนี้ ให้เปลี่ยนชื่อรุ่นที่ช่อง **รุ่น Gemini** ในหน้าต่าง AI (ดูชื่อรุ่นปัจจุบันได้จากเอกสารของ Google)")
B("ใช้ฟรีตามโควตาของ Google ถ้าใช้ถี่มากอาจถูกจำกัดจำนวนครั้งต่อนาที")
NOTE("**ข้อควรระวังเรื่องข้อมูลลูกค้า:** Gemini แบบฟรี Google อาจนำข้อมูลที่ส่งไปใช้ปรับปรุงบริการ ถ้ากฎของลูกค้าเป็นความลับ แนะนำให้ใช้ AI บนลิงก์ Claude แทน หรืออัปเกรดเป็นแบบเสียเงิน", 'FDE2E1')
H("3.7 ค่าใช้จ่าย", 2)
B("Firebase แพ็กเกจฟรี (Spark) เพียงพอสำหรับการใช้งานของทีมขนาดเล็ก ทั้ง Authentication และ Firestore")
B("GitHub Pages สำหรับ Repository แบบ Public ใช้งานฟรี")
B("ดูปริมาณการใช้งานได้ที่ Firebase Console → Usage and billing ถ้าใกล้โควตา Firebase จะแจ้งเตือนทางอีเมล")

# ===== 4
H("4. การแก้ปัญหาที่พบบ่อย", 1)
T(["อาการ", "สาเหตุที่เป็นไปได้", "วิธีแก้"], [
    ["หน้าเว็บยังเป็นเวอร์ชันเก่า (เลข Ver ไม่เปลี่ยน)", "GitHub ยังเผยแพร่ไม่เสร็จ หรือเบราว์เซอร์ใช้ cache", "รอ 1–10 นาที แล้วกด Ctrl+F5 หรือเติม `?v=…` ท้ายลิงก์"],
    ["กดเข้าสู่ระบบแล้วขึ้น error เรื่องโดเมน (auth/unauthorized-domain)", "โดเมนยังไม่อยู่ใน Authorized domains", "เพิ่มโดเมนตามหัวข้อ 3.1"],
    ["หน้าต่างเข้าสู่ระบบไม่ขึ้น", "เบราว์เซอร์บล็อก Pop-up", "อนุญาต Pop-up สำหรับ cbuakree.github.io ระบบจะลองเปิดแบบเปลี่ยนหน้าให้เองด้วย"],
    ["สองเครื่องเห็นข้อมูลไม่ตรงกัน", "ใช้คนละบัญชี Google, เวอร์ชันหน้าเว็บไม่ตรงกัน หรือยังไม่ได้บันทึกเป็นโปรไฟล์", "ตรวจเลข Ver, อีเมลที่เข้าสู่ระบบ, ชื่อโปรไฟล์ และสถานะ ✓ ซิงก์แล้ว บนทั้งสองเครื่อง"],
    ["ขึ้น “บันทึกทีมไม่สำเร็จ” หรือ permission-denied", "ยังไม่ได้ Publish Rules ชุดทีม หรืออีเมลไม่อยู่ในรายชื่อสมาชิก", "วาง Rules ตามหัวข้อ 3.2 และตรวจอีเมลสมาชิกใน 👥 ทีม"],
    ["สมาชิกบันทึกไม่ได้", "สมาชิกมีสิทธิ์ ดูอย่างเดียว", "เจ้าของทีมเปลี่ยนสิทธิ์เป็น แก้ไขได้ แล้วกด บันทึกทีม"],
    ["AI ขึ้นว่าใช้ไม่ได้ในหน้านี้", "ยังไม่ได้เข้าสู่ระบบ หรือยังไม่ได้เปิด AI Logic", "เข้าสู่ระบบ Google และทำตามหัวข้อ 3.6"],
    ["AI แจ้งว่าไม่พบรุ่น (model not found)", "Google เลิกให้บริการรุ่นนั้น", "เปลี่ยนชื่อรุ่นที่ช่อง รุ่น Gemini"],
    ["ข้อมูลบนลิงก์ Claude ไม่ขึ้นในหน้า GitHub", "เป็นคนละที่เก็บ", "ย้ายด้วยสำรองข้อมูลและนำเข้าข้อมูลสำรอง (หัวข้อ 3.5)"],
], [5, 5.5, 6.5])

# ===== 5
H("5. Checklist เมื่อมีหน้าเว็บเวอร์ชันใหม่", 1)
for t in [
    "☐  สำรองข้อมูล (📁 ข้อมูล → ⤓ สำรองข้อมูลทั้งหมด) ไว้ก่อนอัปเดต",
    "☐  เปลี่ยนชื่อไฟล์ `index_YYYYMMDD-HHMM.html` เป็น `index.html`",
    "☐  อัปโหลดขึ้น cbuakree/func-flow และใส่เลขเวอร์ชันใน Commit message",
    "☐  ถ้าข้อความแจ้งเวอร์ชันระบุว่ามี Firestore Rules ชุดใหม่ ให้วางและ Publish ก่อนใช้งาน",
    "☐  เปิดหน้าเว็บ กด Ctrl+F5 และตรวจเลข Ver",
    "☐  เข้าสู่ระบบ แล้วตรวจว่าโปรไฟล์และสถานะ ✓ ซิงก์แล้ว ขึ้นครบ",
    "☐  แจ้งสมาชิกทีมให้รีเฟรชหน้าเว็บ",
]: P(t)

# ===== 6
H("6. ประวัติการปรับปรุงเอกสาร", 1)
T(["เวอร์ชัน", "รายละเอียด"], [[f"Ver {VER}", "ฉบับแรก ครอบคลุมหน้าเว็บ Ver 2026-12-06 02:48: GitHub Pages, Firebase Auth/Firestore, โหมดทีม, สำรองข้อมูล, AI Logic"]], [4, 13])

d.save(OUT); print(OUT)
