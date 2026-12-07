# CLAUDE.md — func-flow (Rules & Flow Builder)

Handoff from the claude.ai project "Functional spec & business rules" (worked on 2026-11-29 to 2026-12-07).
This file carries the context of that project so Claude Code in VS Code can continue the same work.

## Working with the user
- The user is Thai. **Reply in formal Thai.** Keep code identifiers, column keys and file names in English.
- The user designs WMS/OMS and ERP/POS interfaces with client-specific business rules
  (e.g. "ship-to AA: stock age from MFG ≤ 900 days") and writes Functional Specs from them.
- Ask before guessing a business rule. Mark open questions in rule text as `[รอยืนยัน]`.
- Times are Asia/Bangkok (UTC+7) everywhere: file names, version stamps, commit messages.
  Get the time with PowerShell `(Get-Date).ToUniversalTime().AddHours(7).ToString('yyyy-MM-dd HH:mm')`; Git Bash
  `TZ=Asia/Bangkok date` returns UTC on this machine (caused Ver 2026-12-07 11:49 to be 7 hours early).

## What this repo is
- `index.html` = the whole app: **Rules & Flow Builder**, one self-contained HTML file (~2,550 lines, plain JS, no build step).
- Live at **https://cbuakree.github.io/func-flow/** (GitHub Pages, repo `cbuakree/func-flow`, public, branch `main`, served from root).
- Plan: embed the page in the company SharePoint with the Embed web part (SharePoint account ≠ GitHub account).
  If embedded, the SharePoint domain must be added to Firebase Authorized domains.
- CDN libraries (pinned): elkjs 0.9.3 (flow layout), xlsx 0.18.5, jszip 3.10.1, html2canvas 1.4.1, jspdf 2.5.1,
  Firebase compat SDK `FB_V = "10.12.2"`, Firebase AI Logic modular SDK 12.0.0 (gstatic).
- `docs/` = working files (Excel templates, client rule files, draw.io flows, specs, guides). Not served by the app.
  The repo is PUBLIC: `docs/clients/` and `docs/samples/` are in `.gitignore` (client data stays local). Never add client
  files to git unless the user says so.

## Product goals (stated by the user 2026-12-07)
- Input from two sources: external users upload prepared files; the owner generates flows to discuss with the Dev team.
- Whole team uses it with Email login; each user sees ONLY the clients they are entitled to.
- Rules + Flows; each flow step carries its rule(s).
- Per Flow, generate test scenarios: AI suggestion, manual steps, or import a scenario file that the system checks
  for basic conflicts with the Flow.
- Documents can be exported for every function: scenarios, flows, functional spec.
- Decisions 2026-12-07: login = Google sign-in only (for now). External users get their own account and upload in the app
  themselves. Access is per client with two levels: ดูอย่างเดียว (view) / แก้ไขได้ (edit), enforced by Firestore Rules.

## Version stamp (required on every change to index.html)
- The header shows the build time: `<span class="ver" ...>Ver YYYY-MM-DD HH:MM</span>` inside `<h1>Rules &amp; Flow Builder …`.
- On every change to `index.html`, update that stamp to the current Bangkok time and use the same text in the
  commit message, e.g. `Ver 2026-12-07 16:05: <what changed>`.
- With git, edit `index.html` directly. The old routine (write `github-upload/index_YYYYMMDD-HHMM.html`, user renames
  to `index.html` and uploads by web) is no longer needed; git history replaces the dated copies.
  Only write a dated copy if the user asks for one.
- Other generated files for the user (Excel, PDF, Word, draw.io, PNG) are always named `<name>_YYYYMMDD-HHMM.<ext>`
  (Bangkok build time). Never overwrite an older dated file.
- Last build carried over: **Ver 2026-12-06 03:12** (`index_20261206-0312.html`). Latest: **Ver 2026-12-07 21:22** (per-client access with invitations + member privacy + import preview).

## Git rules
- Always `git pull` before starting work. The user may also have uploaded files on the GitHub website.
- Never push without the user saying so. Show the diff summary first, then commit and push when asked.
- Never commit secrets. The Firebase web config inside `index.html` (`FB_CONFIG`, apiKey etc.) is public by design;
  security comes from Firestore Rules. A page can override it with `window.RFB_FIREBASE`.

## Firebase (project id `func-flow`)
- Auth: Google sign-in. Authorized domain `cbuakree.github.io` (unchanged by moving to VS Code/git).
- Firestore (per-client access + invitations, Ver 2026-12-07 21:22; rules `docs/firebase/firestore-rules-clients_20261207-2122.txt`,
  replaces `firestore-rules-team_20261205-0219.txt`; user decisions 2026-12-07):
  - `users/{uid}/rfb/{doc}` personal (field `dataJSON`); rules allow ONLY this path under users/{uid} (no forged collections). `teams/{ownerUid}/clients/{cid}` = {owner, ownerEmail, name}, OWNER-ONLY
    (no e-mail lists). `teams/{ownerUid}/clients/{cid}/members/{emailLower}` = one invite per e-mail {email, role editor|viewer,
    status pending|accepted|declined, clientName, owner, ownerEmail}; readable only by the owner and that e-mail ⇒ members see
    only their own e-mail/role, never other members. Data `teams/{ownerUid}/clients/{cid}/rfb`.
  - Profiles: read = own member doc status accepted, write = accepted + role editor; owner = everything; `email_verified` required;
    `ownerEmail == ` writer's lowercase e-mail (no spoofed admin). Admin = the owner only (no extra admin list).
  - Invitations: adding an e-mail creates a pending invite; the invitee sees it on sign-in (client, role, invited by) and must
    ยอมรับ / ปฏิเสธ (invitee may change only status + respondedAt). Owner sees รอตอบรับ / ยอมรับแล้ว / ปฏิเสธ, can cancel or
    re-invite (→ pending), change role without re-accept, remove = delete doc = access revoked. Owner can't forge "accepted".
    The invitee may answer only while status == pending (decline is final until the owner re-invites). Access also needs the
    client doc to exist.
  - Discovery: collectionGroup `members where email == <my email>` (needs a collection-group single-field index on members.email).
    The app trusts only results whose path is exactly teams/{owner}/clients/{cid}/members/{my email}; owner/cid come from the path.
  - Client docs from the first build (memberEmails arrays) are migrated by the owner's page into pending invites.
  - Old team profiles `teams/{ownerUid}/rfb` are owner-only ("ข้อมูลทีมเดิม") until the owner moves them to a client
    (👥 ลูกค้า & สิทธิ์ → ย้าย). Old team members can be invited into a client.
  - UI: profile bar select "ลูกค้า" lists only entitled clients; ดูอย่างเดียว ⇒ `body.ro`: no edit, import, save
    (controls hidden + click/change blocked + cells read-only). Viewers export ONLY via the app's exports (Excel / PDF / Word /
    flow PDF / draw.io / Test Scenarios); no raw copy: ⤓ สำรองข้อมูลทั้งหมด (.json), ทำสำเนา and ⇢ คัดลอก are disabled.
    Confirmed by the user 2026-12-07: no per-Main-Function export permission is needed.
    Role is re-read on permission-denied
    and every ~2 min; a downgraded editor switches to read-only with a message.
  - Switching workspace cancels pending saves and always shows the NEW workspace (its last/newest profile or an empty
    page); data on screen remembers its workspace (`rfb-state-ws`). Auto-save only updates an open profile, never creates one.
    Copying a profile to another client/personal is only the explicit ✎ จัดการ → ⇢ คัดลอกไปพื้นที่อื่น (source → target confirmed).
- AI on the GitHub page = Gemini via Firebase AI Logic (default model `gemini-2.5-flash`, override in localStorage
  `rfb-gemini-model`; user must enable AI Logic in the console). On the old Claude artifact link AI = Claude.
- Old Claude artifact (separate storage, not synced): https://claude.ai/artifact/Vv7Bk3geXBDX71PmgKDJFe.
  Move data with ⤓ สำรองข้อมูลทั้งหมด (.json) → ⤒ นำเข้าข้อมูลสำรอง.

## App features and design decisions (keep them)
Data and profiles
- Profiles + 💾 บันทึก (Ctrl+S). Sync per Google account; conflict prompt (load other device / keep this one).
  localStorage fallback when signed out. Backup/restore whole data as .json.
- Sites + Users: Site column on rules and steps; filter bar; Excel sheets Sites/Users.
Rules
- Columns include Rule ID, `Main Function (กฎหลัก)` (k=main), `Sub Function (กฎย่อย)` (k=sub), Condition (ship-to scope
  goes here; there is no Ship-to column), Implementation (Static + Implementation Detail), Status (empty ⇒ Draft).
- Rule IDs = 3-letter prefix from Main Function: Split Order → `SPL-001`, Packing → `PCK-001`; "(XXX)" in the Main name
  forces the prefix; no Latin letters → `R-001`. "Packing (PAK)" groups with "Packing". Button 🔤 จัดรหัสตามกฎหลัก recodes old IDs + step refs.
- Deleting a rule that flows use asks first. Rule ID/Basis hint text under the rules table was removed (user).
Flows
- Every Flow belongs to a Main Function (Steps column `Main Function / ฟังก์ชันหลัก (กฎหลัก)`, after Flow Name;
  empty = inferred from the rules the flow uses).
- Steps: Seq, Next Step (Seq numbers / step IDs), Rule (Rule ID or Rule Name), Lane, Level (outline 1/1.1/1.1.1),
  `Flow Note` (k=note, yellow note box on chart/PDF/draw.io). 12 ISO flowchart symbols, elkjs layout.
- Decision arrows leave the diamond in Next Step order (first = main line). No upward lines: loops become `↩ ไปที่` pills.
  Lane + TD swimlanes. ✎ แก้ไข Flow = drag segments / re-link boxes (`state.routes`).
- Draw.io export/import (layout kept in `state.dlayout[flow]`). Export PDF of one flow.
- Flow ID is NOT required in an import file: the code used by Step IDs / Next Steps is the source prefix and is
  remapped (no Step IDs ⇒ F01-07 = 7th row). `repairNextRefs()` fixes saved broken flows on load/profile open/import.
Scenario / AI
- 🧪 สร้าง Scenario (Flow tab): pick topic Flow / กฎหลัก / Rule; tabs ✍ manual ("Step 2 = Low 2 : text @Lane",
  Low = Level, not yet confirmed by user), 🤖 AI (relevant:false ⇒ warning "เนื้อหาไม่สัมพันธ์"), 📦 CO calc.
  AI scenarios saved in `state.aiGuides`; → Flow; Excel Test Scenarios.
- Helper tabs are guides only, shown only when a matching rule exists (CO calc ← rule text "กล่อง 32 / 24 / 16"),
  and vanish when that rule is deleted.
Import / Export
- Every import (Excel, draw.io) shows a PREVIEW first: target client + profile, per sheet added / updated (old → new) /
  unchanged; nothing is written until ✓ ยืนยันนำเข้า, then merge + save (new profile if none open). View-only users can't import.
  Empty Main Function = inferred value (not an update). draw.io import targets the OPEN flow (selectable in the preview, page
  code F01 into F02 is matched F01-xx → F02-xx) and warns when the page code/name doesn't match the target.
- Import is a MERGE, never a replace. Same ID ⇒ update that item; items not in the file stay untouched.
  Empty/unknown ID ⇒ match by NAME ⇒ update (no duplicates); otherwise create with new IDs.
  ID matches but name differs ⇒ modal warns and offers เพิ่มเป็นรายการใหม่ (new IDs, step refs remapped); when every
  matching ID has a different name, the default is "add as new". Cover info fills only empty fields unless "replace" is ticked.
- Templates are CREATE files: no ID columns needed, Steps Seq is a formula, headers matched by name (TH or EN, first line,
  old 2-language headers also accepted). Orange Example sheets are never imported.
- Export Excel asks TH or EN (single-language headers). PDF/Word: section 1 Function Summary + chapters per Main Function;
  section 2 flows grouped 2.g Main → 2.g.m Flow. 📄 เอกสาร Spec tab: tick which Main Functions/rules go into the spec
  (`state.docEx` = excluded rule IDs, saved with profile); flows using a chosen rule follow; file name gets `_<Main>` suffix.
- Excel edits outside the app: change raw XML; openpyxl drops the x14 dropdowns.
UI (20261206-0248 redesign, user wants less crowding, grouped functions, rounded corners, buttons in workflow order)
- Dark theme default; exports stay light. Top menus 📁 ข้อมูล and ⚙ ตั้งค่า; profile bar (select, ✎ จัดการ, 💾 บันทึก,
  team workspace, 👥 ทีม); pill tabs กฎ / Flow / 📄 เอกสาร Spec + search; per-table 👁 มุมมอง and 🛠 เครื่องมือ menus;
  Flow view ตาราง / ทั้งคู่ / แผนภาพ; primary add buttons on the left.

## Client: Crossmax (PRIME WMS) — keep rule sets separate
Rule sets must not be mixed: Split Order, Packing and STO each live in their own file/profile.
Split Order (SPL, 15 rules, flow "Platform → Fuze", file `docs/clients/crossmax/Business_Rules_Crossmax_SplitOrder_*`)
- Delivery type: **Seller own fleet** / **Platform own fleet**. Only Seller own fleet sends order data to Fuze and gets
  delivery status back; Platform own fleet uses the Platform tracking, creates CO 1:1 directly (never via Fuze), and OMS
  polls Get status from the Platform until delivered.
- Box split (CO calc): LARGEST box first. n = ceil(QTY/32), start with all 32; each 8 of spare turns 32→24 (then 24→16).
  80 = 32+24+24, 64 = 32+32, 96 = 32+32+32. Boxes sorted big→small, filled in package order.
- 1 Package = 1 Tracking. A CO can span packages; some COs share a package. Per Platform package send ONE tracking =
  tracking of the lowest-seq CO containing it (RTS and Confirm); status goes back to the original Platform package.
- CO goes to WMS as soon as it is created (no stock check). Cancel before Start Pick ⇒ Confirm Pick blocked; cancel
  before/during Pack ⇒ Confirm Pack blocked. Pack Completed ⇒ GI per CO. Invoice request + AR Invoice only after ALL
  COs of the Sale Order are Pack Completed, then RTS. Tracking fail = Delay, then continue (no loops).
- Seller own fleet after RTS: Fuze pushes status to OMS, then Confirm to Platform.
Packing (PCK, 10 rules + flow F01 26 steps; manual 4.3: Web / Web+Inventory / Pack Direct / Cancel Pack)
STO (Stock Transfer Order)
- "STO" = system allocates automatically: FEFO for expiry-controlled items, else FIFO by GR Date. "STO w Pick" = user picks manually.
- STO To ≠ STO From, STO To required, QTY ≤ Stock. Status Draft → New (Submit) → Completed (after Pick & Pack).
- Other flows from "WMS User Manual – Crossmax v2.7": INB/MOV/OUT/INV/PRD/INT (Master Data and Report not turned into flows).
- `build_oms.py` (old claude.ai scratch script) is outdated; regenerate client xlsx with the app's Export Excel.

## QA (headless)
- Playwright + Chrome. cdn.jsdelivr.net may be blocked: install xlsx@0.18.5 elkjs@0.9.3 jszip@3.10.1 html2canvas@1.4.1
  jspdf@2.5.1 locally and fulfil CDN URLs via `page.route`; serve with charset=utf-8. Firebase/AI can't be tested headless.
- Headless Chrome renames Thai download names to "download" (test quirk, not an app bug).
- Reports: `docs/qa/QA_Report_<build>_<YYYYMMDD-HHMM>.md`, formal Thai with repro steps.

## Documentation
- Functional Spec docs (Word/PDF) from rules/flows; Thai guide for GitHub Pages + Firebase, updated when hosting/Firebase changes.
- Docs are named `<name>_YYYYMMDD-HHMM.docx/.pdf`; font Tahoma (matches `docs/samples/ตัวอย่าง_Export.docx`).
  Generator: `docs/guides/src/build_guide_github_firebase.py` (python-docx; add a row to section 6 history on each update).

## Agents (team roles carried over from the claude.ai project)
In the claude.ai project the user gave combined orders in one chat and a coordinator routed each part to a thread.
Here the **main Claude Code session is the coordinator**: split the user's order into parts, send each part to the
right subagent in `.claude/agents/`, run independent parts in parallel, then reply with one combined summary in formal Thai.
Answer short questions yourself; delegate real work.

| Agent | Role | May edit |
|---|---|---|
| `tool-dev` | Develops the tool: features, UI, bug fixes, Ver stamp, CLAUDE.md decisions | `index.html`, `CLAUDE.md` (the ONLY one that edits index.html) |
| `docs-writer` | Functional Spec docs (Word/PDF) and Thai guides | `docs/guides/`, `docs/clients/` |
| `qa-tester` | Tests builds headlessly, writes QA reports in formal Thai with repro steps | `docs/qa/`, `qa-work/` (never the tool) |
| `system-qna` | Answers questions about the client systems, rules and the tool, citing files | nothing (read-only) |
| `ba-analyst` | Business Analyst: writes client rules and flows from requirements, checks consistency, makes import-ready Excel | `docs/clients/` |

Typical routing
- "แก้/เพิ่มฟีเจอร์ … แล้วทดสอบ" → `tool-dev`, then `qa-tester` on the new Ver; send QA failures back to `tool-dev`.
- "ทำ Spec ของ …" → `docs-writer`. Hosting/Firebase/way-of-working changed → also `docs-writer` to update the guides.
- "… ทำงานยังไง / กฎ … คืออะไร" → `system-qna`.
- "เขียนกฎ / ออกแบบ Flow ของลูกค้า …" → `ba-analyst` (then the user imports the file into the app).
- The user gives overall orders to the coordinator (decided 2026-12-07); they call an agent directly only for special work.
- The user can also call one directly: "ใช้ agent tool-dev …" or type `@` and pick the agent.
Only one agent edits `index.html` at a time. Nobody pushes unless the user says so.
