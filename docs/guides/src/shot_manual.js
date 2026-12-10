// Screenshots for the user manual (คู่มือการใช้งาน Rules & Flow Builder).
// FICTITIOUS data only: the app's own sample (Client A) and the template example rows; client "ACME Warehouse", e-mails @example.com.
// Uses the QA Playwright setup (qa-work/common.js: CDN libraries served locally, Firebase replaced by a rules-enforcing mock).
// Run:  node docs/guides/src/shot_manual.js <filled-template.xlsx>
process.env.QA_MOCK = "fbrules2122-mock.js";
const path = require("path");
const {fs, sleep, launch, ctxFor, watch, errs} = require(path.resolve(__dirname, "../../../qa-work/common"));
const OUT = path.join(__dirname, "img_manual"); fs.mkdirSync(OUT, {recursive: true});
const XFILE = process.argv[2];
const U = (uid, email) => ({uid, email, emailVerified: true});
const mem = (email, role, status) => ({email, role, status, clientName: "ACME Warehouse", owner: "own", ownerEmail: "owner@example.com", invitedAt: "2026-12-01T01:00:00Z"});
let store = [
  ["teams/own/clients/c1", {owner: "own", ownerEmail: "owner@example.com", name: "ACME Warehouse"}],
  ["teams/own/clients/c1/members/staff@example.com", mem("staff@example.com", "editor", "accepted")],
  ["teams/own/clients/c1/members/viewer@example.com", mem("viewer@example.com", "viewer", "accepted")],
  ["teams/own/clients/c1/members/new@example.com", mem("new@example.com", "viewer", "pending")],
];
const shot = async (p, n, sel) => { await sleep(500);
  if (sel){ const el = await p.$(sel); if (el){ await el.screenshot({path: path.join(OUT, n + ".png")}); console.log("shot", n, sel); return; } }
  await p.screenshot({path: path.join(OUT, n + ".png")}); console.log("shot", n); };
const modalShot = (p, n) => shot(p, n, "#mdBack .fm");

(async () => {
  const browser = await launch(); const ctx = await ctxFor(browser, "mock");
  const as = async (u, theme) => { const p = await ctx.newPage(); watch(p, u.email); await p.goto("http://app.test/");
    await p.evaluate(([u, s, th]) => { localStorage.clear(); localStorage.setItem("__mockUser", JSON.stringify(u)); localStorage.setItem("__mockStore", JSON.stringify(s)); if (th) localStorage.setItem("rfb-theme", th); }, [u, store, theme]);
    await p.reload(); await sleep(2500); return p; };
  const keep = async p => { store = await p.evaluate(() => [...__store]); };

  /* ---------- owner, personal workspace ---------- */
  const p = await as(U("own", "owner@example.com"), "light");
  await p.evaluate(() => { document.documentElement.dataset.theme = "light"; });
  await shot(p, "01_sample");
  // 🧹 start from a blank page → welcome card
  await p.click("#sbBlank"); await sleep(500); await modalShot(p, "01c_blank_confirm");
  await p.click("#mdBack footer button:last-child"); await sleep(1200);
  await shot(p, "01b_welcome");
  await p.click("#mData summary"); await shot(p, "02_menu_file"); await p.keyboard.press("Escape");
  await p.click("#mSet summary"); await shot(p, "03_menu_set"); await p.keyboard.press("Escape");

  // Excel import preview
  await p.setInputFiles("#fileIn", XFILE); await sleep(1500);
  await modalShot(p, "04_import_preview");
  await p.evaluate(() => { const i = document.querySelector("#impPfName"); if (i){ i.value = "ACME · Outbound & Inbound"; i.dispatchEvent(new Event("input", {bubbles: true})); } });
  await p.click("#mdBack footer button.primary"); await sleep(2500);
  await shot(p, "05_rules");

  // structured condition + editor
  await p.evaluate(() => { state.rules[0].cond = "เงื่อนไขการคัดเลือก Lot ตามอายุสินค้า\nขั้นที่ 1 ตรวจ Ship-to\nตรวจว่า Ship-to ของ Order อยู่ในกลุ่มที่มีเงื่อนไข Shelf life หรือไม่\nขั้นที่ 2 คัดเลือก Lot\n• นับอายุจากวันที่ผลิต (MFG) ถึงวันที่ Allocate\n• สินค้าโปรโมชั่นไม่ต้องตรวจ\nอายุนับจาก MFG (วัน)\tผล\n≤ 900\tAllocate ได้\n> 900\tไม่ Allocate\nตัวอย่าง Lot A อายุ 850 วัน = Allocate ได้ · Lot B อายุ 920 วัน = ไม่ Allocate"; renderRules(); });
  await sleep(400); await p.click('#rulesTable [data-ctx="cond"][data-i="0"]'); await sleep(600);
  await shot(p, "06_ct_editor", "#mdBack .fm, .ctmodal, [role=dialog]");
  await p.keyboard.press("Escape"); await sleep(300);
  await p.evaluate(() => { if (typeof closeModal === "function") closeModal(); });

  // profile menu
  await p.click("#mProfile summary"); await shot(p, "07_menu_profile"); await p.keyboard.press("Escape");

  // Flow tab
  await p.click("#tab-flow"); await sleep(2000); await shot(p, "08_flow_both");
  await p.click('[data-fview="diagram"]'); await sleep(300); await p.check("#optLane"); await sleep(2500); await shot(p, "09_flow_lane");
  await p.uncheck("#optLane"); await p.click('[data-fview="both"]'); await sleep(1500);
  // delete step dialog (F01-04 is pointed to by F01-03)
  await p.evaluate(() => { const i = state.steps.findIndex(s => s.id === "F01-04"); delStep(i); }); await sleep(600);
  await modalShot(p, "10_del_step"); await p.evaluate(() => closeModal());

  // Scenarios (fictitious, on sample flow F02)
  await p.evaluate(() => {
    scEnsure();
    state.scenarios.push(
      {id: "SYS-RCV-001", type: "SYS", name: "รับสินค้าที่อายุคงเหลือผ่านเกณฑ์", main: "Receiving", flow: "F02", caseType: "Positive", priority: "High", ruleTarget: ["RCV-001"], precondition: "มี PO ในระบบ", status: "Ready", source: "manual",
        rows: [{...scBlankRow(), steps: ["F02-01", "F02-02"], name: "สแกนสินค้า Lot L1 อายุคงเหลือ 85%", actor: "Warehouse", input: "SKU=A100; QTY=50", expected: "ระบบบันทึก Lot / MFG / EXP"},
               {...scBlankRow(), steps: ["F02-03", "F02-04"], branch: "ผ่าน", name: "ระบบตรวจอายุคงเหลือ", actor: "WMS", rules: ["RCV-001"], expected: "ผ่านเกณฑ์ 70% ไป Putaway", result: "Pass", tester: "Tester A", testDate: "2026-12-05"},
               {...scBlankRow(), steps: ["F02-05", "F02-06"], name: "ส่ง GR ไป ERP", actor: "WMS", expected: "ERP ได้รับ GR", result: "Pass", tester: "Tester A", testDate: "2026-12-05"}]},
      {id: "SYS-RCV-002", type: "SYS", name: "อายุคงเหลือต่ำกว่าเกณฑ์ QA ไม่อนุมัติ", main: "Receiving", flow: "F02", caseType: "Rule Check", priority: "High", ruleTarget: ["RCV-001"], precondition: "", status: "Draft", source: "manual",
        rows: [{...scBlankRow(), steps: ["F02-01", "F02-02"], name: "สแกน Lot L2 อายุคงเหลือ 60%", actor: "Warehouse", input: "SKU=A100; QTY=10", expected: "บันทึก Lot"},
               {...scBlankRow(), steps: ["F02-03", "F02-07"], branch: "ไม่ผ่าน", name: "ระบบตรวจอายุคงเหลือ", actor: "WMS", rules: ["RCV-001"], expected: "Hold รอ QA", result: "Fail"},
               {...scBlankRow(), steps: ["F02-08"], branch: "ไม่อนุมัติ", name: "QA ไม่อนุมัติ", actor: "QA", expected: "ปฏิเสธการรับ"}]},
      {id: "E2E-001", type: "E2E", name: "รับเข้าแล้วส่งออก (ข้อมูลสมมติ)", objective: "ทดสอบรับเข้าต่อเนื่องถึงส่งมอบ", env: "UAT", round: "UAT-1", status: "In Progress", initialDocs: "PO:PO-0001", source: "manual",
        rows: [{...scBlankRow(), flow: "F02", steps: ["F02-01", "F02-02"], name: "รับสินค้าตาม PO", actor: "Warehouse", input: "SKU=A100; QTY=50", docIn: "PO:PO-0001", docOut: "GR:#GR1", expected: "สร้าง GR", actualDoc: "#GR1=GR-0001", result: "Pass", tester: "Tester A", testDate: "2026-12-06"},
               {...scBlankRow(), flow: "F02", steps: ["F02-03", "F02-04", "F02-05", "F02-06"], branch: "ผ่าน", name: "Putaway และส่ง GR", actor: "WMS", docIn: "GR:#GR1", expected: "Stock เข้าคลัง", result: "Pass", tester: "Tester A", testDate: "2026-12-06"},
               {...scBlankRow(), flow: "F01", steps: ["F01-01", "F01-02"], name: "รับ Order และสร้าง Wave", actor: "OMS", docOut: "SO:SO-0001", expected: "Order เข้า WMS"}]});
    state.signoff.push({main: "", role: "Prepared by", name: "ผู้จัดทำ (สมมติ)", position: "Business Analyst", org: "ACME", date: ""},
      {main: "", role: "Approved by (Customer)", name: "", position: "", org: "ลูกค้า", date: ""});
    save(); showTab("scen"); });
  await sleep(1500); await shot(p, "11_scen_list");
  await p.evaluate(() => { document.querySelector("#scCov").open = true; const s = document.querySelector("#scCovFlow"); s.value = "F02"; s.dispatchEvent(new Event("change")); });
  await sleep(600); await shot(p, "12_scen_cov", "#scCov");
  await p.click("#mScAdd summary"); await shot(p, "13_scen_add_menu"); await p.keyboard.press("Escape");
  await p.evaluate(() => scOpen(state.scenarios.findIndex(s => s.id === "SYS-RCV-002"))); await sleep(800);
  await modalShot(p, "14_scen_editor"); await p.evaluate(() => closeModal());
  await p.click("#scTpl"); await sleep(400); await modalShot(p, "15_scen_tpl"); await p.evaluate(() => closeModal());
  await p.click("#scSign"); await sleep(600); await modalShot(p, "16_signoff"); await p.evaluate(() => closeModal());
  await p.click("#addScen"); await sleep(600); await modalShot(p, "17_ai_modal"); await p.evaluate(() => { document.querySelector("#scBack, #mdBack, .fm-back")?.remove(); });
  // 📦 helper appears only when a rule mentions box sizes for splitting (fictitious rule, removed afterwards)
  await p.evaluate(() => { state.rules.push({...blankRow(RULE_COLS), id: "ORS-001", main: "Order Split (ตัวอย่างสมมติ)", name: "แบ่ง Order เป็น CO ตามขนาดกล่อง", cond: "Order ที่ต้องแบ่ง", action: "แบ่ง CO ตามกล่อง 32/24/16", status: "Draft"}); });
  await p.click("#addScen"); await sleep(600); await p.click('[data-sct="calc"]').catch(() => {}); await sleep(600);
  await modalShot(p, "17b_co_helper"); await p.evaluate(() => { closeModal(); state.rules = state.rules.filter(r => r.id !== "ORS-001"); renderRules(); });

  // Spec tab
  await p.click("#tab-doc"); await sleep(1000); await shot(p, "18_spec");
  // Sites & users
  await p.click("#btnSites"); await sleep(500); await modalShot(p, "19_sites"); await p.evaluate(() => closeModal());
  // Clients & permissions (owner)
  await p.click("#wsTeam"); await sleep(1200); await modalShot(p, "20_clients");
  await p.evaluate(() => { const b = [...document.querySelectorAll("#mdBack button")].find(x => /โปรไฟล์|สิทธิ์/.test(x.textContent) && x.closest("td")); b?.click(); }); await sleep(800);
  await modalShot(p, "21_client_members"); await p.evaluate(() => closeModal());

  // save a copy of the data into the client workspace so the viewer has something to see
  const data = await p.evaluate(() => JSON.stringify(state));
  await keep(p);
  store.push(["teams/own/clients/c1/rfb/p1", {kind: "rfb-profile", name: "ACME · Outbound & Inbound", client: "ACME Warehouse", updatedAt: "2026-12-06T03:00:00.000Z", dataJSON: data}]);
  store.push(["teams/own/clients/c1/rfb/_meta", {kind: "rfb-meta", cur: "p1"}]);
  await p.close();

  /* ---------- invitee with a pending invitation ---------- */
  const q = await as(U("u-new", "new@example.com"), "light"); await sleep(800);
  await modalShot(q, "22_invite"); await q.close();

  /* ---------- viewer ---------- */
  const v = await as(U("u-view", "viewer@example.com"), "light");
  await v.evaluate(() => closeModal?.());
  const opt = await v.$$eval("#wsSel option", o => o.map(x => x.value));
  const c = opt.find(x => x.startsWith("c:")); if (c){ await v.selectOption("#wsSel", c); await sleep(2500); }
  await v.evaluate(() => closeModal?.());
  await shot(v, "23_viewer");
  await v.click("#tab-flow"); await sleep(2000); await shot(v, "24_viewer_flow");
  await v.close();

  /* ---------- dark theme (to show screen theme vs light exports) ---------- */
  const d = await as(U("own", "owner@example.com"), "dark"); await shot(d, "25_dark"); await d.close();

  await browser.close();
  console.log("errors:", errs.length); errs.slice(0, 15).forEach(e => console.log("  ", e.slice(0, 200)));
})().catch(e => { console.error(e); process.exit(1); });
