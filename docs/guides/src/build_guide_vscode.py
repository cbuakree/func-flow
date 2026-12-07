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
OUT = sys.argv[1] + f"/คู่มือ_ย้ายงานไป_VSCode_{STAMP}.docx"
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


KIT = os.environ.get("KITNAME", f"func-flow-vscode-kit_{STAMP}.zip")
fp = d.sections[0].footer.paragraphs[0]; fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
fr = fp.add_run(f"คู่มือย้ายงานไปทำใน VS Code + Claude Code · Rules & Flow Builder · Ver {VER}"); fr.font.size = Pt(8); fr.font.color.rgb = RGBColor(0x80,0x80,0x80)

d.add_paragraph().add_run().add_break()
tp = d.add_paragraph(style='Title'); tp.add_run("คู่มือย้ายงานไปทำต่อใน VS Code")
sp = d.add_paragraph(); r = sp.add_run("ใช้ Claude Code ใน VS Code ทำงาน Rules & Flow Builder ต่อ พร้อมบริบททั้งหมดของโปรเจกต์"); r.font.size = Pt(12); r.font.color.rgb = NAVY
T(["หัวข้อ", "รายละเอียด"], [
    ["เวอร์ชันเอกสาร", f"Ver {VER} (เวลากรุงเทพฯ)"],
    ["หน้าเว็บล่าสุด", "Ver 2026-12-06 03:12 (ไฟล์ index_20261206-0312.html)"],
    ["Repository", "https://github.com/cbuakree/func-flow (ไฟล์หลัก index.html)"],
    ["หน้าเว็บ", "https://cbuakree.github.io/func-flow/"],
    ["ชุดไฟล์ที่ใช้คู่กับคู่มือนี้", f"`{KIT}` (โฟลเดอร์ vscode-kit ในโปรเจกต์)"],
    ["เครื่องที่ใช้", "Windows 10/11"],
], [4.5, 12.5])

H("1. ภาพรวม: อะไรเปลี่ยน อะไรเหมือนเดิม", 1)
P("ต่อไปจะแก้หน้าเว็บด้วย Claude Code ใน VS Code บนเครื่องของคุณ แล้วส่งขึ้น GitHub ด้วยคำสั่ง push แทนการดาวน์โหลดไฟล์แล้วอัปโหลดผ่านหน้าเว็บ GitHub")
T(["เรื่อง", "เดิม (claude.ai)", "ใหม่ (VS Code)"], [
    ["คนแก้หน้าเว็บ", "Claude ในโปรเจกต์ claude.ai", "Claude Code ใน VS Code"],
    ["ส่งขึ้น GitHub", "ดาวน์โหลด index_YYYYMMDD-HHMM.html เปลี่ยนชื่อ แล้ว Upload files", "แก้ index.html ตรง ๆ แล้ว Commit + Push (ไม่ต้องเปลี่ยนชื่อไฟล์แล้ว)"],
    ["เลขเวอร์ชันในหน้าเว็บ", "Ver YYYY-MM-DD HH:MM", "เหมือนเดิม Claude Code อัปเดตให้ทุกครั้งที่แก้ และใส่ใน Commit message"],
    ["ประวัติเวอร์ชัน", "ไฟล์ index_… หลายไฟล์", "ประวัติ Commit ใน Git (ย้อนกลับได้ทุกเวอร์ชัน)"],
    ["ความรู้เรื่องโปรเจกต์", "ความจำของโปรเจกต์ claude.ai", "ไฟล์ **CLAUDE.md** ใน repo ซึ่ง Claude Code อ่านเองทุกครั้งที่เริ่มงาน"],
    ["ไฟล์ Excel, Flow, คู่มือ", "Project files", "โฟลเดอร์ `docs/` ใน repo"],
    ["ลิงก์หน้าเว็บ, Firebase, ข้อมูลกฎและ Flow", "cbuakree.github.io/func-flow + Firestore", "**เหมือนเดิมทุกอย่าง** ไม่ต้องตั้งค่า Firebase ใหม่"],
], [4, 6, 7])
NOTE("ข้อมูลกฎและ Flow ที่บันทึกไว้อยู่ใน Firebase Firestore ไม่ได้อยู่ในไฟล์ index.html การย้ายมาใช้ VS Code จึงไม่กระทบข้อมูล")

H("2. สิ่งที่ต้องมี", 1)
B("เครื่อง Windows 10 (1809 ขึ้นไป) หรือ Windows 11 และอินเทอร์เน็ต")
B("บัญชี GitHub ที่เป็นเจ้าของ repo **cbuakree/func-flow**")
B("บัญชี Claude แบบเสียเงิน (Pro, Max, Team หรือ Enterprise) สำหรับเข้าสู่ระบบ Claude Code")
B(f"ชุดไฟล์ `{KIT}` ดาวน์โหลดจากโปรเจกต์ (โฟลเดอร์ vscode-kit)")

H("3. ติดตั้งโปรแกรม (ทำครั้งเดียว)", 1)
H("3.1 Git for Windows", 2)
N([
    "เปิด https://git-scm.com/downloads/win แล้วดาวน์โหลดตัวติดตั้งแบบ 64-bit",
    "ติดตั้งโดยกด Next ตามค่าเริ่มต้นจนจบ (ได้ทั้ง Git และ Git Bash ซึ่ง Claude Code ใช้รันคำสั่ง)",
    "เปิด PowerShell แล้วพิมพ์ `git --version` ถ้าขึ้นเลขเวอร์ชันแสดงว่าติดตั้งสำเร็จ",
    "ตั้งชื่อผู้แก้ไขที่จะแสดงใน Commit (ทำครั้งเดียว):",
])
CODE('git config --global user.name "ชื่อของคุณ"\ngit config --global user.email "อีเมลที่ใช้กับ GitHub"')
H("3.2 VS Code", 2)
P("เครื่องนี้มี VS Code อยู่แล้ว ให้ตรวจที่เมนู **Help → About** ว่าเวอร์ชัน **1.94 ขึ้นไป** ถ้าเก่ากว่าให้กด **Help → Check for Updates** หรือดาวน์โหลดใหม่ที่ https://code.visualstudio.com")
H("3.3 ส่วนขยาย Claude Code", 2)
N([
    "ใน VS Code กด **Ctrl+Shift+X** ค้นหา `Claude Code` เลือกตัวที่ผู้เผยแพร่คือ **Anthropic** แล้วกด **Install**",
    "เปิดแผง Claude Code โดยกดไอคอนรูปประกาย (Spark) มุมขวาบนของหน้าไฟล์ หรือที่แถบซ้าย หรือกด **✻ Claude Code** ที่มุมขวาล่าง",
    "ครั้งแรกจะมีหน้าเข้าสู่ระบบ เลือกเข้าสู่ระบบด้วยบัญชี Claude แล้วอนุญาตในเบราว์เซอร์",
    "ถ้าไอคอนไม่ขึ้นหลังติดตั้ง ให้กด **Ctrl+Shift+P** พิมพ์ `Developer: Reload Window`",
])
P("(ไม่บังคับ) ถ้าต้องการพิมพ์คำสั่ง `claude` ใน Terminal ด้วย ให้ติดตั้งตัว CLI ใน PowerShell:")
CODE("irm https://claude.ai/install.ps1 | iex")
H("3.4 ส่วนขยาย Live Server (ดูตัวอย่างหน้าเว็บในเครื่อง)", 2)
P("กด **Ctrl+Shift+X** ค้นหา `Live Server` (ผู้เผยแพร่ Ritwick Dey) แล้วกด **Install** หลังวางชุดไฟล์แล้ว VS Code จะแนะนำส่วนขยายทั้งสองตัวนี้ให้เองด้วย")

H("4. ดึง repo func-flow ลงเครื่อง (Clone)", 1)
N([
    "สร้างโฟลเดอร์เก็บงาน เช่น `C:\\Users\\<ชื่อผู้ใช้>\\Documents\\GitHub`",
    "ใน VS Code กด **Ctrl+Shift+P** พิมพ์ `Git: Clone` แล้ววาง `https://github.com/cbuakree/func-flow.git`",
    "เลือกโฟลเดอร์จากข้อ 1 แล้วกด **Open** เมื่อ VS Code ถาม",
    "ถ้ามีหน้าต่างให้เข้าสู่ระบบ GitHub ให้เข้าสู่ระบบด้วยบัญชีเจ้าของ repo แล้วกด Authorize (ทำครั้งแรกครั้งเดียว)",
    "ถ้าถามว่า **Do you trust the authors?** ให้กด **Yes, I trust the authors**",
])
P("หรือใช้ Terminal ใน VS Code (**Ctrl+`**):")
CODE("cd $HOME\\Documents\\GitHub\ngit clone https://github.com/cbuakree/func-flow.git\ncode func-flow")

H("5. วางชุดไฟล์ CLAUDE.md และ docs/ ลงใน repo", 1)
N([
    f"ดาวน์โหลด `{KIT}` จากโปรเจกต์ แล้วคลิกขวา → **Extract All**",
    "เปิดโฟลเดอร์ที่แตกออกมา จะเห็น `func-flow-repo` และไฟล์ `index_20261206-0312.html`",
    "คัดลอก**ทุกอย่างข้างใน** `func-flow-repo` (CLAUDE.md, docs, .vscode, .gitignore, .gitattributes) ไปวางในโฟลเดอร์ func-flow ที่ Clone มา (ระดับเดียวกับ index.html)",
    "ตรวจเวอร์ชันหน้าเว็บ: เปิด index.html ใน VS Code กด **Ctrl+F** ค้นหา `Ver 2026` ถ้า**เก่ากว่า** `Ver 2026-12-06 03:12` ให้นำ `index_20261206-0312.html` จากชุดไฟล์มาเปลี่ยนชื่อเป็น index.html แล้ววางทับ",
    "กด **Ctrl+Shift+G** (Source Control) พิมพ์ข้อความ `เพิ่ม CLAUDE.md และ docs` กด **Commit** แล้วกด **Sync Changes** เพื่อ Push ขึ้น GitHub",
])
T(["ไฟล์/โฟลเดอร์", "คืออะไร"], [
    ["CLAUDE.md", "สรุปบริบททั้งหมดของโปรเจกต์: กฎการตั้งชื่อไฟล์และเลข Ver, Firebase, ฟีเจอร์และการตัดสินใจของเครื่องมือ, กฎของลูกค้า Crossmax (Split Order, กล่อง 32/24/16, Packing, STO), วิธี QA และเอกสาร Claude Code อ่านไฟล์นี้อัตโนมัติ"],
    ["docs/templates/", "Template TH/EN ล่าสุด (20261206-0222)"],
    ["docs/clients/crossmax/", "ไฟล์กฎ Split Order (20261205-1449), Packing (20261205-1710), STO, OMS001 และ Spec Split Order"],
    ["docs/clients/crossmax/flows/", "แผนภาพ draw.io ล่าสุด: OMS001_Platform_Fuze_20261204-1540, Packing_Flow_20261205-1710"],
    ["docs/firebase/", "Firestore Rules ชุดทีม (20261205-0219)"],
    ["docs/guides/", "คู่มือ GitHub + Firebase (20261206-0259) และสคริปต์สร้างคู่มือ"],
    ["docs/qa/, docs/samples/", "รายงาน QA ล่าสุด และตัวอย่างรูปแบบเอกสาร Export"],
    ["docs/README.md", "รายการไฟล์ทั้งหมดและบอกว่าไฟล์ไหนเป็นฉบับล่าสุด"],
    [".gitignore", "กันไฟล์ลูกค้า (docs/clients, docs/samples) ไม่ให้ขึ้น GitHub แบบ Public"],
    [".vscode/extensions.json", "ให้ VS Code แนะนำส่วนขยาย Claude Code และ Live Server"],
], [5, 12])
NOTE("Repo นี้เป็น **Public** (GitHub Pages แบบฟรีต้องเป็น Public) ไฟล์ของลูกค้าจึงถูกตั้งให้**อยู่ในเครื่องเท่านั้น ไม่ถูก Push**: ไฟล์ `.gitignore` ในชุดไฟล์กัน `docs/clients/` และ `docs/samples/` ไว้ Claude Code ยังอ่านไฟล์เหล่านี้ได้ตามปกติ แต่ต้องสำรองโฟลเดอร์นี้เอง (เช่น OneDrive) ถ้าต้องการให้ขึ้น GitHub ด้วย ให้ลบบรรทัดนั้นใน .gitignore", 'FDE2E1')

H("6. เริ่มทำงานกับ Claude Code", 1)
N([
    "เปิดโฟลเดอร์ func-flow ใน VS Code (File → Open Folder) แล้วเปิดแผง Claude Code",
    "ข้อความแรกที่แนะนำ: `อ่าน CLAUDE.md แล้วสรุปให้ฟังว่าเครื่องมือทำอะไรได้บ้าง และมีเรื่องไหนที่ยังรอยืนยัน`",
    "สั่งงานเหมือนที่เคยสั่งในโปรเจกต์ เช่น `เพิ่มคอลัมน์ … ในตารางกฎ` หรือ `แก้บั๊กตามรายงาน QA ใน docs/qa`",
    "Claude Code จะแสดงไฟล์ที่จะแก้ให้ดูก่อน กด **Accept** เพื่อยอมรับ หรือพิมพ์บอกให้แก้ต่อ",
    "เมื่อมีการตัดสินใจใหม่ที่ต้องจำ ให้พิมพ์ `บันทึกเรื่องนี้ลง CLAUDE.md` แล้ว Commit พร้อมกัน เพื่อให้ครั้งหน้ายังจำได้",
])
NOTE("CLAUDE.md คือ\"ความจำ\"ของโปรเจกต์ใน VS Code ประวัติแชตในโปรเจกต์ claude.ai จะไม่ย้ายตามมาเอง สิ่งที่สำคัญทั้งหมดสรุปไว้ใน CLAUDE.md แล้ว")

H("7. ดูตัวอย่างหน้าเว็บในเครื่องด้วย Live Server", 1)
N([
    "คลิกขวาที่ index.html → **Open with Live Server** (หรือกด **Go Live** ที่มุมขวาล่าง)",
    "เบราว์เซอร์จะเปิด http://127.0.0.1:5500/index.html หน้าเว็บจะรีเฟรชเองเมื่อบันทึกไฟล์",
    "ถ้าจะทดสอบ**เข้าสู่ระบบ Google** ให้เปลี่ยนลิงก์เป็น http://localhost:5500/index.html เพราะ Firebase อนุญาต localhost ไว้ตั้งแต่ต้น (ถ้ายังขึ้น auth/unauthorized-domain ให้เพิ่ม `localhost` ใน Authorized domains)",
])
NOTE("เมื่อเข้าสู่ระบบในหน้าที่เปิดจากเครื่อง จะใช้ข้อมูลจริงใน Firestore ชุดเดียวกับหน้าเว็บจริง ถ้าจะทดลองฟีเจอร์ที่อาจทำข้อมูลเสีย ให้สำรองข้อมูลก่อน (📁 ข้อมูล → ⤓ สำรองข้อมูลทั้งหมด) หรือทดสอบในโปรไฟล์ทดลอง", 'FDE2E1')

H("8. ส่งงานขึ้นหน้าเว็บจริง (Commit + Push)", 1)
N([
    "ตรวจว่าเลข Ver ในหน้า Live Server เป็นเวลาล่าสุด (Claude Code อัปเดตให้ตาม CLAUDE.md)",
    "กด **Ctrl+Shift+G** ดูรายการไฟล์ที่เปลี่ยน คลิกแต่ละไฟล์เพื่อดูส่วนที่แก้",
    "พิมพ์ Commit message เช่น `Ver 2026-12-07 16:05: เพิ่มคอลัมน์ Site ใน Export` แล้วกด **Commit**",
    "กด **Sync Changes** (หรือ ••• → Push) เพื่อส่งขึ้น GitHub",
    "รอ 1 ถึง 10 นาที เปิด https://cbuakree.github.io/func-flow/ กด **Ctrl+F5** แล้วตรวจเลข Ver",
])
P("หรือสั่ง Claude Code ว่า `commit และ push ให้หน่อย` ได้เลย (Claude Code จะไม่ push เองถ้าไม่ได้สั่ง)")
P("ย้อนกลับเวอร์ชัน: สั่ง Claude Code ว่า `ย้อน index.html กลับเป็น Ver …` หรือดูประวัติที่ Source Control → แท็บ **Timeline/Graph**")

H("9. ข้อควรระวัง", 1)
B("**กด Pull (Sync) ก่อนเริ่มงานทุกครั้ง** โดยเฉพาะถ้าแก้จากหลายเครื่อง")
B("**อย่าใช้สองทางปนกันโดยไม่ Pull** ถ้ายังอัปโหลดไฟล์ผ่านหน้าเว็บ GitHub (Add file → Upload files) ต้องกด Pull ใน VS Code ก่อนแก้ต่อ ไม่อย่างนั้นจะเกิด conflict ตอน Push แนะนำให้เลิกอัปโหลดผ่านเว็บไปเลย")
B("ถ้ายังให้ Claude ในโปรเจกต์ claude.ai สร้างไฟล์ index_… ให้อีก ให้ Pull ก่อน แล้วค่อยวางไฟล์นั้นทับ index.html และ Commit อย่าแก้สองที่พร้อมกัน")
B("ถ้า Push แล้วขึ้น conflict ให้สั่ง Claude Code ว่า `ช่วยแก้ conflict ให้หน่อย` อย่ากด Force push")
B("ไฟล์อื่นที่สร้างให้ (Excel, PDF, Word, draw.io) ยังตั้งชื่อแบบ `<ชื่อ>_YYYYMMDD-HHMM` เหมือนเดิม")
B("ค่า firebaseConfig ใน index.html เปิดเผยได้ แต่ห้าม Commit รหัสผ่าน, API Key ส่วนตัว หรือไฟล์ .env")

H("10. Firebase", 1)
P("**ไม่ต้องแก้อะไร** หน้าเว็บยังอยู่ที่โดเมน `cbuakree.github.io` ซึ่งอยู่ใน Authorized domains แล้ว Firestore Rules, โหมดทีม และ AI Logic ใช้ได้เหมือนเดิม")
B("ต้องแก้เฉพาะเมื่อย้ายไปโดเมนอื่น เช่น ฝังใน SharePoint ให้เพิ่มโดเมนนั้นใน Authentication → Settings → Authorized domains")
B("รายละเอียด Firebase ทั้งหมดอยู่ใน `docs/guides/คู่มือ_GitHub_Firebase_20261206-0259.pdf`")

H("11. การแก้ปัญหาที่พบบ่อย", 1)
T(["อาการ", "วิธีแก้"], [
    ["`git` is not recognized", "ติดตั้ง Git ตามข้อ 3.1 แล้วปิดเปิด VS Code ใหม่"],
    ["ไม่เห็นไอคอน Claude Code", "Ctrl+Shift+P → Developer: Reload Window และตรวจว่า VS Code เป็น 1.94 ขึ้นไป"],
    ["Claude Code ขึ้น Not logged in", "เปิดแผงใหม่แล้วเข้าสู่ระบบด้วยบัญชี Claude แบบเสียเงิน"],
    ["Push ไม่ได้ (rejected / non-fast-forward)", "มีการแก้บน GitHub ที่เครื่องยังไม่มี กด Pull ก่อน แล้ว Push ใหม่"],
    ["Push ไม่ได้ (permission / 403)", "เข้าสู่ระบบ GitHub ด้วยบัญชีเจ้าของ repo: Ctrl+Shift+P → GitHub: Sign out แล้ว Push ใหม่"],
    ["หน้าเว็บจริงยังเป็นเวอร์ชันเก่า", "รอ 1–10 นาที ดูแท็บ Actions ของ repo แล้วกด Ctrl+F5"],
    ["Live Server เข้าสู่ระบบ Google ไม่ได้", "ใช้ localhost แทน 127.0.0.1 (ข้อ 7)"],
], [6, 11])

H("12. Checklist การทำงานแต่ละครั้ง", 1)
for t in [
    "☐  เปิดโฟลเดอร์ func-flow ใน VS Code แล้วกด Pull / Sync",
    "☐  สั่งงาน Claude Code และ Accept การแก้ไข",
    "☐  ตรวจในหน้า Live Server และเลข Ver",
    "☐  บันทึกการตัดสินใจใหม่ลง CLAUDE.md (ถ้ามี)",
    "☐  Commit ด้วยข้อความ `Ver YYYY-MM-DD HH:MM: …` แล้ว Push",
    "☐  เปิดหน้าเว็บจริง กด Ctrl+F5 ตรวจเลข Ver และแจ้งทีมให้รีเฟรช",
]: P(t)

H("13. ประวัติการปรับปรุงเอกสาร", 1)
T(["เวอร์ชัน", "รายละเอียด"], [[f"Ver {VER}", "ฉบับแรก: ติดตั้ง Git, VS Code, Claude Code, Live Server; Clone repo; วาง CLAUDE.md และ docs/; Commit/Push; ข้อควรระวัง"]], [4, 13])

d.save(OUT); print(OUT)
