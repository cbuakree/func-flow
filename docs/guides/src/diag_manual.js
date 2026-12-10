// Simple process / relationship diagrams for the user manual, drawn as HTML and captured by headless Chrome
// (the browser shapes Thai text correctly). Run: node docs/guides/src/diag_manual.js
const path = require("path");
const {fs, launch} = require(path.resolve(__dirname, "../../../qa-work/common"));
const OUT = path.join(__dirname, "img_manual"); fs.mkdirSync(OUT, {recursive: true});

const CSS = `body{margin:0;font-family:Tahoma,"Leelawadee UI",sans-serif;font-size:14px;color:#1f3347;background:#fff}
.d{display:inline-block;padding:18px 22px}
.row{display:flex;align-items:stretch;gap:0;justify-content:center}
.col{display:flex;flex-direction:column;align-items:center}
.b{border:2px solid #0b6e8a;background:#e6f1f6;border-radius:10px;padding:8px 12px;text-align:center;min-width:120px;max-width:230px;line-height:1.35}
.b small{display:block;color:#5a6b7a;font-size:12px;margin-top:2px}
.g{border-color:#2e7d4f;background:#dff3e6}.o{border-color:#b86e00;background:#fff1d6}.p{border-color:#5b4bb0;background:#e9e6f7}
.r{border-color:#b5502e;background:#fbe7e1}.n{border-color:#5a6b7a;background:#f1f3f5}.t{border-radius:30px}
.dm{border:2px solid #b86e00;background:#fff1d6;transform:none;border-radius:4px;clip-path:polygon(50% 0,100% 50%,50% 100%,0 50%);padding:22px 34px;min-width:150px;text-align:center}
.ah{display:flex;align-items:center;color:#1f3347;font-size:20px;padding:0 6px}
.av{color:#1f3347;font-size:20px;line-height:22px;text-align:center}
.lb{font-size:12px;color:#b86e00;font-weight:bold}
.grp{border:1.5px dashed #9fb3c4;border-radius:12px;padding:10px 12px 12px;margin:4px;background:#fbfdfe}
.grp>.h{font-weight:bold;font-size:13px;color:#0b6e8a;margin-bottom:8px;text-align:center}
.gap{width:18px}.vgap{height:10px}
.tri{display:grid;grid-template-columns:1fr auto 1fr;align-items:center;align-self:stretch}.tri>.l{justify-self:end;display:flex;align-items:center}.tri>.rr{justify-self:start;display:flex;align-items:center}`;
const B = (t, s = "", c = "") => `<div class="b ${c}">${t}${s ? `<small>${s}</small>` : ""}</div>`;
const R = (...x) => `<div class="row">${x.join("")}</div>`;
const C = (...x) => `<div class="col">${x.join("")}</div>`;
const AH = (l = "") => `<div class="ah">${l ? `<span class="lb">${l}&nbsp;</span>` : ""}→</div>`;
const AV = (l = "") => `<div class="av">↓${l ? ` <span class="lb">${l}</span>` : ""}</div>`;
const AL = (l = "") => `<div class="ah">←${l ? `<span class="lb">&nbsp;${l}</span>` : ""}</div>`;
const T3 = (left, center, right) => `<div class="tri"><div class="l">${left||""}</div><div>${center}</div><div class="rr">${right||""}</div></div>`;
const DM = t => `<div class="dm">${t}</div>`;
const G = (h, ...x) => `<div class="grp"><div class="h">${h}</div>${x.join("")}</div>`;

const D = {
  d1_data: R(
    C(B("ลูกค้า / พื้นที่ทำงาน", "ส่วนตัว หรือ ลูกค้า (สิทธิ์ต่ออีเมล)", "g t"), AV(), B("โปรไฟล์", "ข้อมูล 1 ชุด ≤ 240 KB", "g"), AV(),
      G("ภายในโปรไฟล์",
        R(C(B("ข้อมูลเอกสาร", "หน้าปก Spec", "n")), `<div class="gap"></div>`, C(B("Site & ผู้ใช้งาน", "ใช้กรองกฎ / Flow", "n"))),
        `<div class="vgap"></div>`,
        R(C(B("กฎทางธุรกิจ", "Main Function → Sub Function → กฎ (Rule ID)"), AV("อ้างด้วยช่อง Rule"),
              B("Flow", "อยู่ใต้ Main Function · ขั้นตอน (Step ID) อ้างกฎ", "p"), AV("อ้าง Flow / Step / Rule"),
              B("Scenario", "E2E UAT (ข้าม Flow) · System Test Case (1 Flow)", "o"))))),
    `<div class="gap"></div>`,
    C(`<div class="vgap" style="height:150px"></div>`, G("เอกสารที่ส่งออก",
      B("เอกสาร Spec PDF / Word", "กฎ + Flow ที่เลือก (docEx)", "r"), `<div class="vgap"></div>`,
      B("PDF เฉพาะ Flow / draw.io", "Flow ที่เปิดอยู่", "r"), `<div class="vgap"></div>`,
      B("Excel ข้อมูลปัจจุบัน", "กฎ ขั้นตอน Site ผู้ใช้", "r"), `<div class="vgap"></div>`,
      B("Excel Test Scenarios", "ทุก Scenario พร้อมผล", "r"), `<div class="vgap"></div>`,
      B("เอกสารรับรองผล (Sign-off)", "Scenario + ผู้ลงนาม", "r")))),

  d2_workflow: R(B("⤓ ดาวน์โหลดแม่แบบ", "ไทย / English", "g t"), AH(), B("กรอกใน Excel", "ชีทกฎ / ขั้นตอน"), AH(), B("⤒ นำเข้า Excel", "พรีวิว → ยืนยัน"), AH(),
    B("ปรับกฎ / Flow ในแอป", "ตาราง + แผนภาพ", "p"), AH(), B("สร้าง Scenario", "เอง / AI / นำเข้า", "o"), AH(), B("ส่งออกเอกสาร", "Spec · Sign-off · Excel", "r t")),

  d3_import: C(B("เลือกไฟล์ Excel", "📁 ไฟล์ → ⤒ นำเข้า Excel", "g t"), AV(),
    B("อ่านชีทตามชื่อ", "กฎ / ขั้นตอน / ข้อมูลเอกสาร / Site / ผู้ใช้งาน · ชีทตัวอย่างสีส้มไม่อ่าน"), AV(),
    T3("", DM("เป็นไฟล์ Scenario?"), AH("ใช่")+B("ส่งต่อไปหน้านำเข้า Scenario", "แท็บ 🧪 Scenario", "o")), AV("ไม่ใช่"),
    B("ตรวจหัวคอลัมน์และค่า", "คอลัมน์ไม่รู้จัก · ช่องบังคับว่าง · ค่านอก Dropdown · Type / Level"), AV(),
    B("จับคู่รายการ", "รหัสตรง = อัปเดต · ชื่อกฎ / ชื่อ Flow ตรง = อัปเดต · อื่น ๆ = เพิ่มใหม่"), AV(),
    T3("", DM("รหัสตรงแต่ชื่อต่าง?"), AH("ใช่")+B("เลือก: อัปเดตตามรหัส หรือ เพิ่มเป็นรายการใหม่", "", "o")), AV(),
    B("หน้าพรีวิว", "ปลายทาง (ลูกค้า + โปรไฟล์) · ⚠ รายการต้องตรวจ · เพิ่ม / อัปเดต (เดิม → ใหม่)", "p"), AV(),
    T3(B("ยกเลิก", "ไม่มีอะไรเปลี่ยน", "n")+AL(), DM("ผู้ใช้ตัดสินใจ"), AH()+B("✓ ยืนยันนำเข้า", "รวมข้อมูล + บันทึกโปรไฟล์ (ใหม่ถ้ายังไม่มี) · ย้อนกลับได้ด้วย Ctrl+Z", "g"))),

  d4_invite: C(B("ผู้ดูแลสร้างลูกค้า", "👥 ลูกค้า & สิทธิ์ → ＋ เพิ่มลูกค้า", "g t"), AV(),
    B("เพิ่มอีเมล + เลือกสิทธิ์", "ดูอย่างเดียว / แก้ไขได้ → บันทึกลูกค้า"), AV(),
    B("สถานะ: รอตอบรับ", "", "o"), AV(),
    B("ผู้ถูกเชิญเข้าสู่ระบบ Google", "ด้วยอีเมลที่ถูกเชิญ · เห็นหน้าต่างคำเชิญ"), AV(),
    R(C(B("ยอมรับ", "", "g"), AV(), B("ยอมรับแล้ว", "เห็นลูกค้าในช่องลูกค้า ตามสิทธิ์ · ระบบเปิดลูกค้านั้นให้", "g")),
      `<div class="gap"></div>`,
      C(B("ปฏิเสธ", "", "r"), AV(), B("ปฏิเสธ", "ตอบใหม่ไม่ได้ จนกว่าผู้ดูแลกด ↻ เชิญอีกครั้ง", "r"))), AV(),
    B("ผู้ดูแลจัดการต่อ", "เปลี่ยนสิทธิ์ (ไม่ต้องตอบรับใหม่) · ✕ นำออก = ถอนสิทธิ์ทันที · ยกเลิกคำเชิญ", "p")),

  d5_scen: C(R(B("เขียนเอง", "＋ เพิ่ม Scenario", "o"), `<div class="gap"></div>`, B("AI", "🤖 AI / ตัวช่วย", "o"), `<div class="gap"></div>`, B("นำเข้าไฟล์", "⤒ นำเข้า Scenario", "o")), AV(),
    B("ปรับรหัสอ้างอิง", "ขั้นตอน → Step ID · กฎ → Rule ID · Flow → Flow ID · ค่าในรายการ"), AV(),
    B("ตัวตรวจ (A–H)", "A ไฟล์/ช่องบังคับ · B อ้างอิง · C เส้นทาง · D Lane/ระบบ · E เอกสาร · F ผลทดสอบ · H ส่งต่อข้าม Flow", "p"), AV(),
    R(B("✕ Error", "นำเข้า: ไม่นำเข้า Scenario นั้น", "r"), `<div class="gap"></div>`, B("⚠ Warning", "นำเข้าได้ แสดงที่ป้าย", "o"), `<div class="gap"></div>`, B("✓ ผ่าน", "", "g")), AV(),
    B("แก้ Flow / กฎภายหลัง", "ป้ายตรวจถูกคำนวณใหม่ทุกครั้งที่เปิดแท็บ Scenario", "n t")),

  d6_save: C(B("แก้ไขข้อมูลบนหน้าจอ", "", "g t"), AV(),
    B("เก็บในเบราว์เซอร์ทันที", "ป้องกันข้อมูลหายเมื่อปิดหน้า"), AV(),
    T3("", DM("เปิดโปรไฟล์อยู่?"), AH("ไม่")+B("กด 💾 บันทึก", "ตั้งชื่อ → สร้างโปรไฟล์ใหม่", "o")), AV("ใช่"),
    B("บันทึกอัตโนมัติ / 💾 บันทึก (Ctrl+S)", "ส่งขึ้น Firestore ตามพื้นที่ทำงาน", "p"), AV(),
    T3("", DM("อีกเครื่องบันทึกใหม่กว่า?"), AH("ใช่")+B("เลือก: โหลดของอีกเครื่อง หรือ ใช้ของเครื่องนี้ (บันทึกทับ)", "", "o")), AV("ไม่"),
    B("ซิงก์แล้ว", "ทุกเครื่อง / ทุกคนที่มีสิทธิ์เห็นข้อมูลชุดเดียวกัน", "g t")),
};

(async () => {
  const browser = await launch(); const page = await browser.newPage({viewport: {width: 1600, height: 1200}, deviceScaleFactor: 2});
  for (const [k, html] of Object.entries(D)){
    await page.setContent(`<!DOCTYPE html><html><head><meta charset="utf-8"><style>${CSS}</style></head><body><div class="d" id="d">${html}</div></body></html>`);
    await page.waitForTimeout(150);
    await (await page.$("#d")).screenshot({path: path.join(OUT, k + ".png")}); console.log("diagram", k);
  }
  await browser.close();
})();
