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
- `index.html` = the whole app: **Rules & Flow Builder**, one self-contained HTML file (~5,070 lines, ~880 KB, plain JS, no build step).
- Code comments in `index.html` are in Thai (Ver 2026-12-15 12:42): a banner `===== หมวด: … =====` per section (CSS `/* */`,
  HTML `<!-- -->`, script `//`) and 1–3 lines above every function (what it does, inputs, return value, side effects).
  New or changed code must keep this style. Comments go on their own line ABOVE the code, never inside a template
  literal, string, regex or generated HTML/CSS/XML/docx/draw.io text.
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

- Scenario decisions 2026-12-07: two scenario types, **E2E UAT** (business run with real test data and document numbers;
  it crosses flows and continues from one flow to the next until the end, e.g. Receiving → Putaway) and **System
  scenario** (test cases per function). Scenarios are NOT part of the Spec PDF/Word: they are a separate document per
  function, with a sign-off section for the user/customer.
- Confirmed by the user 2026-12-08: scenario import skips a scenario that has an Error (others in the file import;
  Warnings import and are shown). Two scenario template files (E2E / System), available in both TH and EN. Sign-off
  docs: E2E and System separate; an E2E run crossing several functions = one combined E2E document. Sign-off roles:
  prepared by / tested by / approved by customer. Templates in the public repo use fictitious example data, never client
  data. Long flow PDF = several A3 pages in ONE document. Decision main lines that don't enter the target box centred,
  or bend across lanes, are acceptable.

## Writing conditions (user's required format, 2026-12-08)
Every condition / calculation logic in rules and flows (Condition text, Flow Note, spec text) is written like this, in Thai:
- A title line: `เงื่อนไข<เรื่อง>` e.g. "เงื่อนไขการแยก Customer Order (CO)".
- Numbered steps, each a heading `ขั้นที่ n <ชื่อขั้น>` followed by one or two plain sentences of what to do.
- Use `•` bullets inside a step for sub-rules; use a small table (tab-separated columns with a header row) for
  input → result lookups.
- End with a worked example (`ตัวอย่าง …`) showing the inputs, the result per item, and what is sent back.
- Plain words, short sentences; system/field names stay in English (QTY, Package, CO, Tracking, SKU).
Reference example (Crossmax Split Order, client data — don't copy into public templates):
  เงื่อนไขการแยก Customer Order (CO) → ขั้นที่ 1 รวมจำนวน … ขั้นที่ 7 ส่งกลับ Platform, table "QTY รวม | กล่องที่ได้",
  example P1 = 48, P2 = 32 ⇒ CO1 (32) = P1 32; CO2 (24) = P1 16 + P2 8; CO3 (24) = P2 24; P1 → Tracking CO1, P2 → CO2.
How the app keeps and shows it (Ver 2026-12-08 17:41, `ctParse` / `ctHTML` / `ctDocx` / `ctDioHTML`):
- Recognised blocks: first line `เงื่อนไข…` = title; `ขั้นที่ n` (also `ขั้นตอนที่ n`, `Step n`) = bold heading; lines starting
  `•` (or `- ` `* ` `·`) = bullets; consecutive lines with a TAB = table, first row = header; a line starting `ตัวอย่าง`
  (or `Example`) starts the example block to the end. Text without these markers keeps its old plain look.
- Cells Condition / Action / Exception / Implementation Detail / Description / Remark / Flow Note: multi-line textarea;
  long text shows ~5 lines (faded) until focused; ⤢ opens a large editor + live preview (Tab types a column separator,
  ⎘ inserts a skeleton; viewers get it read-only). Step names keep line breaks in the box.
- Flow note box: bold title/headings, hanging bullets, table columns aligned with a rule under the header, dashed line
  above the example. draw.io note = HTML (bold + table) and is read back to the same text (tabs and lines kept).
- Excel export keeps lines and tabs and sets wrap text on multi-line cells; import normalises CR LF.
- Exported documents keep structured text INSIDE the table, never in blocks under it (user 2026-12-15, Ver 2026-12-15 17:32):
  Spec PDF / Word = the rule / step cell shows the title line only; right under that row a full-width row (all columns
  merged, light background, small label "รายละเอียดเงื่อนไข · <ID>") holds the full text per field (bold "Condition (IF)" /
  "Action (THEN)" / "Exception" / "Implementation Detail"; steps "รายละเอียด" / "Flow Note"): bold ขั้นที่, bullets, real
  tables, shaded example (`ctRowHTML` / `ctRowDocx` + dTable). Excel unchanged. FRD / SRS: see Form documents.
- Tables are never split across pages when they fit on one page (user 2026-12-15, Ver 2026-12-15 17:42; ALL exports, PDF +
  Word): not enough room left ⇒ the whole table starts on the next page, with the heading right above it (no orphan heading).
  A table taller than one page continues where it is (confirmed by the user 2026-12-15, no forced new page), breaks ONLY between rows, repeats its header rows (PDF draws the
  thead again; Word tblHeader), and a rule/step row stays with its detail row. Only a single row taller than a page is cut
  inside (PDF between text lines). PDF: `reportPdf` (fit tables = one block, `fine` breaks only as fallback). Word: every
  row cantSplit; `wRows` puts keepNext on all rows but the last when the table is estimated to fit (`wLines` estimate),
  else only on header rows and row+detail pairs; `docxSave` gives keepNext to a text paragraph right before a table.
  Exception (QA-23, Ver 2026-12-17 10:50): a Word row estimated (`wLines`) taller than ~80 % of a page has NO cantSplit
  (Word drops the overflow of a cantSplit row taller than a page); every other row keeps cantSplit.
- No orphan headings (QA-25, Ver 2026-12-17 10:50): PDF never cuts between a heading and the first content under it; headings
  right before a flow picture that gets its own page (Spec "2.g <Main> (n Flow)", FRD "2.2 Process Flow", SRS "3. Process
  Flow") are printed on that picture page / inside its Word section (`S.pre`, `dSoloFlow(..., pre)`). Solo flow pictures in
  PDF are JPEG ~200 DPI on white (QA-24: Spec PDF 132 MB → ~7 MB).
- A detail row is made only when the structured text holds more than the title line the cell already shows (`ctMore`, QA-28).
- AI prompt asks for this format (`\n` lines, `\t` tables). The rules template Instructions sheet has a short FICTITIOUS
  example (shipping fee by weight), never client data.

## Version stamp (required on every change to index.html)
- The header shows the build time: `<span class="ver" ...>Ver YYYY-MM-DD HH:MM</span>` inside `<h1>Rules &amp; Flow Builder …`.
- On every change to `index.html`, update that stamp to the current Bangkok time and use the same text in the
  commit message, e.g. `Ver 2026-12-07 16:05: <what changed>`.
- With git, edit `index.html` directly. The old routine (write `github-upload/index_YYYYMMDD-HHMM.html`, user renames
  to `index.html` and uploads by web) is no longer needed; git history replaces the dated copies.
  Only write a dated copy if the user asks for one.
- Other generated files for the user (Excel, PDF, Word, draw.io, PNG) are always named `<name>_YYYYMMDD-HHMM.<ext>`
  (Bangkok build time). Never overwrite an older dated file.
- Last build carried over: **Ver 2026-12-06 03:12** (`index_20261206-0312.html`). Latest: **Ver 2026-12-23 11:28** (Flow steps table: new column order, Step ID under #, Next Step "ไปที่ขั้นตอนถัดไป" = chips + step picker with branch lines, typing kept via ⌨). Before: Ver 2026-12-23 10:23 (invitation rows: ✉ ส่งทาง Gmail first, mailto renamed ✉ โปรแกรมอีเมล). Before: Ver 2026-12-23 10:18 (Flow detail button 💾 บันทึกและอัปเดตแผนภาพ + unsaved indicator; Ctrl+S / 💾 on the Flow detail do the same). Before: Ver 2026-12-23 10:02 (bug fix F06: a non-Decision step with 2+ Next Steps keeps its branches in Next Step order left → right / top → bottom, own port per line). Before: Ver 2026-12-22 12:17 (login fix: popup first, redirect only on popup-blocked / not-supported, persistent Thai sign-in errors, in-app browser notice). Before: Ver 2026-12-22 12:15 (invitations: the app sends NO e-mail; pending member rows get ✉ ส่งอีเมลเชิญ (mailto) and ⎘ คัดลอกข้อความเชิญ). Before: Ver 2026-12-21 14:36 (bug fix: an imported / just-viewed flow hidden by the search or Site / user filter no longer vanishes from the list: `filtReveal` clears the filters after import and on ← back, with a message). Before: Ver 2026-12-17 17:38 (login page restyled: full-screen dark page, accent glow, flow icon, Google pill button). Before: Ver 2026-12-17 16:54 (Customer → Project phase 1: login page, top bar ลูกค้า ▾ / โครงการ ▾ / role badge, management pages ลูกค้า / โครงการ / ผู้ใช้ & สิทธิ์, project data in config/state, one project admin per project with handover, Owner-only legacy data). Before: Ver 2026-12-17 11:21 (Flow PDF one-page pictures centred below the header). Before: Ver 2026-12-17 11:16 (Flow PDF option "รูปแบบ PDF": พอดี 1 หน้า default / อ่านง่าย แบ่งหลายหน้า A3). Before: Ver 2026-12-17 11:09 (Next Step number = table row; swimlane merge lines ordered so they do not cross; Step ID label avoids lines; empty Status counted as Draft; Level "1.1" → 2 in the app + warning; inferred Main shown at once). Before: Ver 2026-12-17 10:50 (FRD fields left blank; QA-23..29 export fixes: Word long rows may split, compressed flow pictures in PDF, no orphan headings, UAT overall rule, scenario row Flow round trip). Before: Ver 2026-12-16 15:10 (UI re-layout phase 5: Scenario page = list grouped E2E / System → scenario detail page that replaces the editor modal, `openScen()` deep links). Before: Ver 2026-12-16 14:41 (UI re-layout phase 4: Flow page = list grouped by Main Function → flow detail page, `openFlow()` deep links). Before: Ver 2026-12-16 14:12 (UI re-layout phase 3: rules page = list grouped by Main Function → rule detail page; ☰ รายการ / ▤ ตาราง toggle). Before: Ver 2026-12-16 12:34 (decision branches laid out in Next Step order: TD left → right, LR top → bottom). Before: Ver 2026-12-16 12:23 (UI re-layout phase 2: page 5 = one export hub of cards; one smart ⤒ นำเข้าไฟล์ with drag-and-drop; 🔎 ค้นหาและแทนที่; no "ติ๊ก" in code comments / AI prompt asks for formal wording). Before: **Ver 2026-12-16 11:25** (Flow "ทั้งคู่" side by side from content width ≥ 940 px, container query). Before: **Ver 2026-12-16 11:12** (UI re-layout phase 1: top bar + left sidebar by work step, pages ข้อมูลโครงการ and นำเข้า / แม่แบบ & คู่มือ). Before: Ver 2026-12-15 17:42 (tables never split across pages if they fit one page; long tables break between rows with repeated header). Before: Ver 2026-12-15 17:32 (structured condition text inside the tables: FRD / SRS Rule details row, Spec rule / step detail rows). Before: Ver 2026-12-15 16:55 (FRD Alternative / Exception flow rows; UAT Control ID pattern). Before: Ver 2026-12-15 15:14 (form documents FRD / SRS / UAT / CR, PDF + Word, CR item form). Before: Ver 2026-12-15 12:42 (Thai code comments: section headers + every function; no code change). Before: Ver 2026-12-15 10:47 (formal UI wording: no 'ติ๊ก'). Before: Ver 2026-12-10 16:36 (QA-20 import name-first, QA-21 flow PDF no sliver pages, QA-22 CO helper rule, OBS-1 readable-picture note, OBS-3 Confirm wording). Before: Ver 2026-12-10 15:50 (Spec flow picture = 1 page; 15:44 📘 manual download; 15:38 ↩ pill placement; plus 12:05: scenario editor selects, Users text, CO calc box rule). Before: Ver 2026-12-09 18:35 (DOCTYPE standards mode; dark-on-white exports). Before: Ver 2026-12-09 17:57 (QA-16..19: light export tables, scenario import merge/ID-name warning, sign-off version + numbering). Before: Ver 2026-12-08 17:41 (batch D scenarios; QA-10..15; structured condition text).

## Git rules
- Always `git pull` before starting work. The user may also have uploaded files on the GitHub website.
- Never push without the user saying so. Show the diff summary first, then commit and push when asked.
- Never commit secrets. The Firebase web config inside `index.html` (`FB_CONFIG`, apiKey etc.) is public by design;
  security comes from Firestore Rules. A page can override it with `window.RFB_FIREBASE`.

## Firebase (project id `func-flow`)
- Auth: Google sign-in. Authorized domain `cbuakree.github.io` (unchanged by moving to VS Code/git).
- Customer → Project model (phase 1, Ver 2026-12-17 16:54; rules `docs/firebase/firestore-rules-projects_20261217-1651.txt`,
  replaces the clients rules once published; design `docs/design/Design_CustomerProject_20261217-1514.md`, local only):
  - Roles: Owner (fixed uid `<OWNER_UID>` in the rules; the page detects it by a successful get of `meta/owner`) · Admin
    (`admins/{email}`, Owner adds / removes) · per project: ผู้ดูแลโครงการ (admin) / แก้ไขได้ (editor) / ดูอย่างเดียว (viewer).
  - Paths: `customers/{cid}` {code (read-only after create), nameTh, nameEn, address, taxId, status, sites[], workers[{name, role,
    sites[]}], contacts[{name, position, email, phone, note}]} · `customers/{cid}/projectCodes/{code}` {pid} (unique code, Admin) ·
    `customers/{cid}/access/{email}` {projects:{pid: role}, touch} · `customers/{cid}/projects/{pid}` {code, nameTh, nameEn, scope,
    systems[WMS/OMS/ERP/POS], siteCodes[], start, end, status, pm, docVersion, preparedBy, projectAdmin} · `.../members/{email}`
    {role, status pending|accepted|declined, invitedBy, ...} · `.../config/state` = the whole project data as ONE blob (dataJSON, phase 1
    only; all pages / imports / exports / undo / save unchanged; profile id `pj:<pid>`) · `userProfiles/{email}` {defaultCustomer}.
  - Decisions (user 2026-12-17): rule library readable customer-wide (filtering in the UI only); project admins update / delete
    published flows directly; editors add rules to a project but never write ruleUse; migratedFrom may set a new role (Admin only).
  - ONE project admin per project at most (user 2026-12-17): `projectAdmin` on the project doc must equal the single member with role
    admin after every batch. Admin / Owner set or change it (old admin → editor, keeps access, same batch). The project admin may HAND
    OVER to an accepted member (target → admin, self → editor, projectAdmin changed, one batch). Nobody else promotes to admin; project
    admins manage viewer / editor only. Removing / demoting the admin clears projectAdmin in the same batch.
  - Default customer: set ONLY by Admin / Owner (inviting as Admin sets it for a user without one); users switch customers in the top
    bar (remembered per e-mail in this browser) without changing it. Open order after sign-in: last project in this browser → last
    customer → default customer → first customer with projects; none ⇒ "ยังไม่มีโครงการ" card, read-only.
  - Accepting an invitation = member status + access in one batch. Sites / workers of a project come from the customer master;
    edits (Site dialog, Excel import, .json restore) go back to the master when the user is Admin or a project admin of that customer,
    else the master values are restored with a message. Info fields client / project / ver / by are read-only and show master values.
  - Old workspaces (personal, old clients, old team data) are reachable ONLY by the Owner via ⚙ 🗄 ข้อมูลเดิม (↩ กลับไปโครงการ);
    other users never see them. Old invitations are answered only in that mode.
  - Before pushing a build that uses this model: publish the new rules (replace `<OWNER_UID>`), keep the collection-group index on
    members.email. Headless tests: `qa-work/fbmock-projects.js` + `p1_common.js` (mock Firebase checked by the rules port),
    `t_p1_main.js`, old scripts inside a project via `p1run/`.
- The section below describes the OLD per-client model (still in the code for the Owner's legacy mode).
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
- ตัวอย่าง (sample) opens as a NEW unsaved profile (asks about unsaved work first); only in the personal workspace, hidden
  for viewers/client workspaces; a banner marks it. 🧹 เริ่มใหม่ = new blank unsaved profile (never empties a saved one).
- App undo (↶ / Ctrl+Z, 40 steps) covers cell edits, add/delete/move steps and rules, recode, renumber, Flow ID change and
  Excel import; it is cleared when the profile or workspace changes.
- Sites + Users: Site column on rules and steps; filter bar; Excel sheets Sites/Users. The Users list is reference data
  (lanes / actors / site filter), not accounts or permissions (access = Google sign-in + per-client roles).
Rules
- Columns include Rule ID, `Main Function (กฎหลัก)` (k=main), `Sub Function (กฎย่อย)` (k=sub), Condition (ship-to scope
  goes here; there is no Ship-to column), Implementation (Static + Implementation Detail), Status (empty ⇒ Draft, also in the status count, CORE-05).
- Rule IDs = 3-letter prefix from Main Function: Split Order → `SPL-001`, Packing → `PCK-001`; "(XXX)" in the Main name
  forces the prefix; no Latin letters → `R-001`. "Packing (PAK)" groups with "Packing". Button 🔤 จัดรหัสตามกฎหลัก recodes old IDs + step refs.
- Deleting a rule that flows use asks first. Rule ID/Basis hint text under the rules table was removed (user).
  Bulk delete lists the flows that use the rules too. Renaming a rule turns steps that refer to it by NAME into its Rule ID.
Flows
- Every Flow belongs to a Main Function (Steps column `Main Function / ฟังก์ชันหลัก (กฎหลัก)`, after Flow Name;
  empty = inferred from the rules the flow uses).
- Steps: Seq, Next Step (Seq numbers / step IDs), Rule (Rule ID or Rule Name), Lane, Level (outline 1/1.1/1.1.1),
  `Flow Note` (k=note, yellow note box on chart/PDF/draw.io). 12 ISO flowchart symbols, elkjs layout.
- Decision branches are laid out IN NEXT STEP ORDER (user 2026-12-16, replaces "first branch = straight down / right"):
  TD left → right, LR top → bottom; the target boxes and their chains follow, so lines don't cross. Each branch leaves
  from its own point on the lower (TD) / right (LR) outline (`decKeys` / `portPt`, ELK FIXED_POS ports): 2 branches =
  bottom + right (TD; first still straight down), 3 = left, bottom, right, 4+ = left, points on the lower edges, right.
  Swimlanes keep lanes first (branches into lanes on the left, same lane, lanes on the right), Next Step order inside
  each group. A loop pill on the left (TD) / top (LR) vertex shifts the drawing so it fits. Manual routes (`state.routes`)
  and draw.io layouts are unchanged. No upward lines: loops become `↩ ไปที่` pills.
  Same rule for ANY non-Decision step with 2+ forward Next Steps (parallel lines, bug F06 2026-12-23, Ver 2026-12-23 10:02):
  each line has its own fixed point on the lower (TD) / right (LR) edge at u = 1/(n+1) … n/(n+1) in Next Step order
  (`forkIds`, ELK FIXED_POS), so branches keep the cell order even with different lengths, a later merge or a Flow Note on the
  fork step (the shared note port let ELK reorder them). Swimlanes already did this (lanes first); draw.io layouts unchanged.
  Swimlanes (CORE-02/03, Ver 2026-12-17 11:09): the horizontal level of each line above its target row is chosen per row gap
  (rightward lines by target x far-right first, leftward mirrored; a line goes below every earlier line it overlaps), so
  lines merging into one box or fanning out of one decision do not cross.
  Lane + TD swimlanes. ✎ แก้ไข Flow = drag segments / re-link boxes (`state.routes`).
- Draw.io export/import (layout kept in `state.dlayout[flow]`). Export PDF of one flow.
- Flow ID is NOT required in an import file: the code used by Step IDs / Next Steps is the source prefix and is
  remapped (no Step IDs ⇒ F01-07 = 7th row). `repairNextRefs()` fixes saved broken flows on load/profile open/import.
- Deleting a step asks first, lists the steps that point to it and can re-link them to its next step (never back into the
  pointing step itself; every labelled branch is kept).
- ＋ เพิ่มขั้นตอน inserts after the selected (last focused) row and links prev → new → old next; no selection = before the
  last End. Rows move ↑ / ↓. The Rule cell has a pick list; a step NAME typed in Next Step becomes its Step ID.
  Next Step picker (user 2026-12-23, Ver 2026-12-23 11:28; `nxCellHTML`, `nxOpen`, `nxEdit`): the cell shows each target as a chip
  "→ <row #> <step name> ▾" (Step ID in the tooltip; unknown ref = red "⚠ text"). Chip / ▾ (Enter, Space, ↓) opens a list of the
  flow's other steps "# · name · Step ID" with a search box (row #, name, ID, Type; ↑↓ Enter Esc; fixed popup kept inside the viewport,
  above the chip when there is no room below). Decision, 2+ outputs or any label ⇒ one line per branch: label input (`: ; , > =` are
  stripped) + chip + ↑ ↓ (branch order = Next Step order = diagram order) + ✕; ＋ เพิ่มทาง opens the picker and appends a branch (its
  label input is focused; 2+ outputs without labels ⇒ toast + the usual warning). End with no output = "—". Each pick / add / move /
  delete = one undo step (label typing = one step per field), save + scheduleDiagram + the 💾 badge as before. The stored text format
  is unchanged ("ป้าย:รหัส; รหัส", same as typing the Step ID then leaving the cell), so import / export / draw.io / scenarios /
  remapRefs / repairNextRefs / the diagram are untouched. Typing stays: ⌨ พิมพ์ in a cell = the old textarea for that row (back to
  chips on leaving it), toolbar ⌨ พิมพ์ Next Step = textarea in every row (remembered, localStorage `rfb-nxtype`). Viewers see
  read-only chips (no picker / inputs).
  A plain number typed in Next Step = the ROW NUMBER (#) of the flow table (user 2026-12-17, CORE-01), turned into that row's
  Step ID on leaving the cell (later re-sorting does not change it); a number with no such row stays as typed (warning).
  Import already reads plain numbers as row positions (unchanged).
  Clicking a row highlights its box in the diagram. A non-Decision step with 2+ outputs must label them (warning; drawing a
  2nd line asks for a label).
- Level = heading depth 1 / 2 / 3 (template drop-down; "1.1" in a file → 2). Shown as "F01-03 · L2" above the box and in
  the Spec step table. In the app (CORE-06, Ver 2026-12-17 11:09): "1.1" → 2, "1.1.1" → 3 on leaving the cell (toast); other
  values (4, x) stay and the diagram warns. The label is placed where no line / arrowhead / note covers it (`idLabelAt`:
  top-right, top-left, beside the centre line, outside the corners, below).
- ID changes go through `remapRefs()` (step.rule/next, routes + dlayout keys, docEx, scenarios: flow, ruleTarget, row
  flow/steps/rules); `pruneRefs()` drops refs to deleted rules/flows/steps but never touches scenarios (the checker flags them). Import resets a flow's saved layout only when its steps changed (preview says so).
- ↩ pills (Ver 2026-12-10 15:38): branch labels are placed first, then each pill hangs off its OWN source box; a pill on a line
  or label is ruled out (heavy penalty), stubs avoid crossing lines, longer stubs (16/34/56 px) are tried before giving in.
- Diagram: notes are part of the ELK node (TD right of the box, LR below it), never over boxes/lines. Swimlanes in TD and LR
  (LR = transposed swimlanes, lane names on the left); decision branches follow Next Step order (see Flows above). ↩ pills and branch labels are placed to avoid boxes, notes, lines and each other.
- Flow pictures never print below ~8 pt (0.217 mm per drawing px): Flow PDF = one A4/A3 page if readable, else A3 pages cut
  in gaps between boxes (lane names repeated, "หน้า n/N · แถว · คอลัมน์"); (this readable multi-page rule is for the Flow card's ⤓ PDF (old "PDF เฉพาะ Flow นี้") only.)
  A3 orientation = fewest boxes cut by a page edge, then no thin pieces (< 15 % of a page), then fewest pages; with no gap
  the cut goes where the fewest boxes are crossed (QA-21, Ver 2026-12-10 16:36).
- Flow PDF layout option (user 2026-12-17, Ver 2026-12-17 11:16): page 5 card ภาพ Flow has "รูปแบบ PDF" (`#exFlowMode`,
  localStorage `rfb-flowpdf`): **พอดี 1 หน้า** (default) / อ่านง่าย (แบ่งหลายหน้า A3) = the readable rule above, unchanged.
  พอดี 1 หน้า: readable on one A4/A3 page ⇒ same page as today; else `flowPdfFit` = whole flow on ONE A3 page (landscape or
  portrait, whichever is larger), never cropped, 10 mm margins, header drawn at fixed size (Flow ID + name, meta, "ทั้ง Flow ย่อให้
  พอดี 1 หน้า"; below ~8 pt one more line: text is small, zoom in the PDF or choose อ่านง่าย for printing); picture = JPEG 0.85 on
  white at 2.5 px per drawing px (svgToPng caps 12000 px / 60 Mpx). The picture is CENTRED in the free area below the
  header, vertically and horizontally (user 2026-12-17, Ver 2026-12-17 11:21); the readable one-page A4/A3 page centres its picture the
  same way (header stays at the top). อ่านง่าย multi-page, Spec / FRD / SRS pictures and draw.io unchanged.
- Spec PDF / Word flow pictures (user 2026-12-10, replaces "split into parts / never below ~8 pt" for the Spec): ONE
  picture per flow. Fits at full size ⇒ stays in the text with a caption. Too big ⇒ a page of its own (PDF page /
  Word section) with the heading, the whole flow scaled to fit that page (landscape or portrait, whichever shows it
  larger), margins kept, never cropped, caption "ภาพ Flow … (ทั้ง Flow ย่อให้พอดี 1 หน้า)"; the text goes on landscape. When the picture prints below ~8 pt
  (< 0.217 mm per drawing px) a second caption line says to use ⤓ PDF เฉพาะ Flow นี้ for a readable picture (OBS-1).
- draw.io lanes keep their orientation (`horizontal=0` ⇒ LR lane, header on the left; old layouts inferred by `dioHz`);
  the lane strip on cut pages follows the lane origin (QA-10). Drop-down menus are kept inside the viewport (QA-13).
Scenario / AI (batch D, Ver 2026-12-08 17:41)
- One entity `state.scenarios[]` for manual, AI and imported scenarios: type E2E (`E2E-NNN`, crosses flows) or SYS
  (`SYS-<rule prefix>-NNN`, per function); rows = stage, flow, Step IDs, branch, actor/lane, rules, input, doc in/out,
  expected, actual, result, defect, tester, date. `state.signoff[]` = signers per Main Function. Old `state.aiGuides` are
  migrated into SYS scenarios on load. AI prompt asks for real Step IDs + branch labels.
- One checker `scCheck` (badges ✓ / ⚠ / ✕, re-run when flows change): A file/header, B refs (step / rule / flow exists,
  rule attached to the step = warning), C path (transition allowed, skipped steps, decision branch label, End), D lane /
  actor / system, E documents (used only after produced, temp `#GR1` → real number), F results / sign-off status,
  H E2E hand-off (into a non-start step = Error, from mid-flow = Warning, cross-function = Info). A decision that ends a
  row takes that row's branch first, else the next row's.
- 🧪 Scenario page (list → detail since phase 5, see UI "Page 4 Scenario"): ＋ เพิ่ม Scenario (E2E / System → detail page), 🤖 AI / ตัวช่วย, ⤒ นำเข้า Scenario (preview; a scenario with an
  Error is skipped, warnings import and show; merge by ID then by type + name, never deletes), ⤓ แม่แบบ Scenario
  (UAT E2E / Test Case System, TH or EN, Lists drop-downs: Result / CaseType stop, others warn; orange fictitious examples),
  ⤓ Excel Test Scenarios, ⤓ เอกสารรับรองผล (PDF / Word, `Signoff_<E2E|SYS>_<Client>_<Main|CrossFunction>`). List filters
  type / main / flow / check / status, size line "~xx KB / 240 KB", coverage per flow (decision branches, rules, steps).
  Viewers: view + export only. A scenario file opened via ⤒ นำเข้า Excel is passed to the scenario import.
- Excel Test Scenarios, System sheet (QA-29, Ver 2026-12-17 10:50): first row Flow = the test case flow, later rows = the
  row's own Flow; import keeps each row's Flow cell as the row flow (round trip keeps row flows).
- Scenario import merge (Ver 2026-12-09 17:57, QA-17/18): header fields the file leaves blank keep the stored values and
  the check runs on that merged result (steps-only update files work); a match by name keeps the stored name (case);
  same ID + different name ⇒ preview warns, per-row choice เพิ่มเป็นรายการใหม่ (default, new ID) / อัปเดต (an option
  whose check has an Error is disabled; if "add as new" has an Error the default becomes อัปเดต). Confirmed by the user
  2026-12-09.
- Sign-off docs (QA-19): empty document version = "1" on cover and history; E2E docs keep section "5. ความครอบคลุม"
  (text: not used for E2E) so numbering matches System docs (6 Defect, 7 open points, 8 sign-off). Confirmed by the
  user 2026-12-09.
- Exported documents are always dark text on white, whatever the app theme (user, Ver 2026-12-09 18:35): `#report` body
  #1a1a1a, headings dark navy #13263a bold with size by level (h1 26 / h2 18 underlined / h3 15 / h4 13 px), table
  headers white on #1f3347, condition-block headings navy, captions/meta #333; flow PDF caption #333 and exported flow
  pictures use darker grey labels (screen colours unchanged). Word: every run has an explicit colour (1A1A1A default,
  headings 13263A, header cells FFFFFF), docDefaults colour 1A1A1A.
- `index.html` starts with `<!DOCTYPE html>` (standards mode, user 2026-12-09). Compatibility CSS keeps the old look:
  `table{line-height:normal}` (compact rows as before), `#warnBox .okmsg{display:block}`, `.ctta{display:block}`,
  `#report .fig img{display:block}`. Tables without their own font-size now inherit it (14 px instead of quirks 16 px).
- Size: ~50 scenarios × 10 rows can pass the 240 KB profile limit; proposed (not built) = scenarios in a separate doc.
- 🧪 สร้าง Scenario dialog (old): topic Flow / กฎหลัก / Rule; tabs ✍ manual ("Step 2 = Low 2 : text @Lane",
  Low = Level, not yet confirmed by user), 🤖 AI (relevant:false ⇒ warning "เนื้อหาไม่สัมพันธ์"), 📦 CO calc.
  AI results become SYS scenarios; → Flow.
- Helper tabs are guides only, shown only when a matching rule exists (CO calc ← rule text "กล่อง 32 / 24 / 16"),
  and vanish when that rule is deleted. CO calc (QA-22): only ONE rule that states the box list itself (distinct sizes
  joined by / or ,) counts; sums ("= กล่อง 32, 32, 16", "32 + 16") and example blocks (from a line starting ตัวอย่าง /
  Example) are ignored; the rule with the longest list is used and the sizes come from that rule only.
- The flow made by the CO helper ends with "ส่ง Confirm ราย Package เมื่อ CO ของ Tracking เบอร์แรกของ Package นั้น
  Delivered" (generic wording, user 2026-12-10, OBS-3).
- 📦 CO calc helper (`boxPlan`, Ver 2026-12-10 12:05) follows the Box split rule with the sizes found in the rule text:
  fewest boxes, exact sum, most large boxes first; QTY not on the size step (gcd, e.g. 8) is rounded up (min = smallest
  box) and the last box holds the shortfall (65 → 32+24+16, CO3 = 9). Packages fill COs in input order; default
  example P1 48 + P2 32 → CO1 = P1 32, CO2 = P1 16 + P2 16, CO3 = P2 16. Enter only the packages that are split.
- Scenario editor selects store the full list value (fixed 2026-12-10). Old single-letter values from the bug are
  repaired on load only when exactly one list item starts with that letter; anything else is left for scCheck (A04).
Import / Export
- Every import (Excel, draw.io) shows a PREVIEW first: target client + profile, per sheet added / updated (old → new) /
  unchanged; nothing is written until ✓ ยืนยันนำเข้า, then merge + save (new profile if none open). View-only users can't import.
  Empty Main Function = inferred value (not an update). draw.io import targets the OPEN flow (selectable in the preview, page
  code F01 into F02 is matched F01-xx → F02-xx) and warns when the page code/name doesn't match the target.
- Import is a MERGE, never a replace. Same ID ⇒ update that item; items not in the file stay untouched.
  Empty/unknown ID ⇒ match by NAME ⇒ update (no duplicates); otherwise create with new IDs.
  Per row, NAME first (QA-20, Ver 2026-12-10 16:36): a rule / flow whose name matches an existing one updates that one
  (its file ID is remapped), never the item whose ID only collides. Same ID + different name + no name match = conflict:
  the modal lists them per sheet (กฎ / Flow) with its own choice, default ALWAYS เพิ่มเป็นรายการใหม่ (new IDs, step refs
  remapped); "อัปเดตของเดิมตามรหัส" only when the user picks it. Confirmed by the user 2026-12-10: same ID + new name
  must ALWAYS ask first (this modal), never update silently. Re-importing a file never duplicates or overwrites an
  unrelated rule. Cover info fills only empty fields unless "replace" is ticked.
- Templates are CREATE files: no ID columns needed, Steps Seq is a formula, headers matched by name (TH or EN, first line,
  old 2-language headers also accepted). Orange Example sheets are never imported.
- The import preview lists problems per sheet/row: unknown headers, missing required columns/values, unknown list values
  (nearest suggested; Type near-miss is mapped, else Process), case fixes, rule refs with no rule, Next Step refs with no
  step, numeric Next Steps without Step IDs (row-order dependent), diagram warnings. Next Step may use step names.
- Export Excel asks TH or EN (single-language headers). PDF/Word: section 1 Function Summary + chapters per Main Function;
  section 2 flows grouped 2.g Main → 2.g.m Flow. 📄 เอกสาร Spec tab: tick which Main Functions/rules go into the spec
  (`state.docEx` = excluded rule IDs, saved with profile); flows using a chosen rule follow; file name gets `_<Main>` suffix.
- Excel edits outside the app: change raw XML; openpyxl drops the x14 dropdowns.
Form documents (เอกสารตามแบบฟอร์ม, user decisions 2026-12-15, Ver 2026-12-15 15:14)
- 📄 เอกสาร Spec tab → panel "เอกสารตามแบบฟอร์ม" (step 4): cards FRD / SRS / UAT / CR, each with a scope picker and
  ⤓ PDF / ⤓ Word. FRD / SRS scope = Main Function select ("" = all) + Flow checkboxes; UAT = scenario checkboxes (default
  all E2E, else all); scope is kept in memory only (`FMS`), not saved. Viewers can export, not edit CR items.
- Layout follows the user's sample documents (client files: layout reference ONLY, never copy names/data into the repo):
  A4 portrait, navy title band, navy table headers with white text, light-blue FR / group rows, label cells grey-blue,
  footer "Doc No. / title | Page x of y" (PDF via `reportPdf(html,name,{orient:"p",footer})`, Word via
  `docxSave(...,{orient:"p",footer})` = footer1.xml with PAGE / NUMPAGES). One block model (`frdModel` / `srsModel` /
  `uatModel` / `crModel`) → `fmHTML` (PDF) and `fmDocx` (Word). Big flow pictures get their own page (`dSoloFlow(..., "p")`).
- Data the app does not have is LEFT BLANK on purpose (empty cells / "________" / ___/___/______): Doc No., CR No.,
  priority, names, definitions, interface table, screenshots (dashed placeholder boxes), purpose, sign-off dates.
  Filled from: info (project, client, version, date, prepared by), rules, flows, steps (lane = Actor, step System),
  scenarios, `state.signoff` (UAT signers), flow pictures. CR General Information fills Project Name + Customer from info.
- FR mapping: FR = each Level-1 step of a flow; its Level-2/3 steps until the next Level-1 = Main flow / Process
  (Decision steps list their branches); Actor = lanes, rules of those steps = Business rules (ID + name + condition
  title); Source = "F01 Step a–b". A flow with NO Level-2/3 steps = ONE FR
  for the whole flow (chosen as cleaner than one FR per step). FRD numbers FR-01, SRS FR-001.
- FRD left blank for the user to fill in Word (user 2026-12-17, Ver 2026-12-17 10:50): Document Information Project and
  Version, Revision History first-row Version, footer "(Version ________)", 1.2 Scope and 2.1 Process Summary (heading +
  blank lines like 1.1 Purpose). 2.2 Process Flow pictures and 2.3 Process Step Description stay generated.
- FRD only (user 2026-12-15, Ver 2026-12-15 16:55): FR detail rows Main flow → Alternative flow → Exception flow.
  Main flow: a Decision shows ONLY its main line (first Next Step), e.g. "ตรวจ… (Seller own fleet → แบ่ง CO)" (`fmMainLine`).
  Alternative flow = every other branch of the FR's Decision steps, A1, A2…: "<decision> = <label> → <target>", + " (FR-xx)"
  when the target is in another FR, target at or before the decision in row order ⇒ "→ ↩ กลับไปที่ <target>" (`fmAltLines`).
  Exception flow = Exception of the FR's rules, E1, E2…: "<Rule ID>: <title / brief>" (`fmExcLines`); structured text
  goes into the Rule details row (below). None ⇒ empty cell. SRS Process keeps all branches (`fmStepLine`).
- FRD / SRS FR table (user 2026-12-15, Ver 2026-12-15 17:32): last row "Rule details" (FRD) / "Rule Details:" (SRS) holds the
  structured text (Condition / Action / Exception / Implementation Detail) of the FR's rules: bold "<Rule ID> <name> · <field>"
  + the text, full width of the value cell (Word: nested table limited to the cell width). Plain text is not repeated (it is in
  Business rules). A rule field already printed in an earlier FR ⇒ one line "<Rule ID> · <field>: ดูรายละเอียดที่ FR-xx".
  Nothing to show ⇒ no row (`fmRuleDetail`). No condition blocks under the FR tables.
- SRS 6 Acceptance Criteria = SYS scenarios with a row on the FR's steps (Given = precondition / input, When = row
  names, Then = expected, Expected = scenario expected / expected status); none ⇒ blank Given / When / Then.
- UAT: Test Summary counts Pass / Fail / N/A per scenario; Overall ☑ only when derivable (every row Pass or N/A AND at
  least one Pass ⇒ ผ่านทั้งหมด, user 2026-12-17 OBS-6; any Fail ⇒ ไม่ผ่าน; all N/A ⇒ `scOverall` "N/A", nothing checked); Defect log from row defects else 4 blank rows; Test Execution Scripts Control ID `<ID>-NN` + Step n,
  Result ☐/☑ Pass / Fail / N/A, Remark = doc-out "TYPE#" + real number or ________.
- CR: `state.crItems = [{part "A"|"B", module, func, detail}]` saved with the profile (undo / backup / sync like other
  state). Form ✎ รายการ CR: add / edit / delete / ↑↓, detail multi-line (structured condition format, Tab = column);
  ＋ เพิ่มจากกฎ / Flow: rule → Module = Main Function, Function = Sub Function or rule name, detail = Condition;
  flow → Module = Main Function, Function = flow name, detail = Level-1 steps as bullets. To-Be table grouped
  "ส่วนที่ A — มีค่าใช้จ่าย (n รายการ)" / "ส่วนที่ B — ไม่มีค่าใช้จ่าย (n รายการ)"; everything else in the CR is blank.
  Vendor sign-off role = "ผู้ประเมิน (Functional Consultant)" (same term as FRD, user 2026-12-17 OBS-8).
- UAT Control ID pattern (user 2026-12-15): input "รูปแบบ Control ID" on the UAT card with live preview (first selected
  scenario, row 1) and token help; saved as `state.info.uatIdFmt` (empty ⇒ `{ID}-{NN}` = old IDs; not on the Excel cover
  sheet; one undo step per field edit; viewers read only). Tokens {ID}, {S}/{SS} scenario order in the document, {N}/{NN}
  row number, {STEP} first Step ID of the row (`fmCtlId`), e.g. SR{SS}-{NN} → SR01-01. Used in Test Execution Scripts
  (second line "Step n" kept) and the Defect / Issue Log.
- Confirmed by the user 2026-12-15 (all choices kept as built): a flow with no Level-2/3 steps = one FR; CR section 1
  fills Project Name + Customer from info; System column = the step's System value; one screenshot frame per FR (FRD /
  SRS section 5); interface table headers Transaction / Trigger / Target Document / Direction / Note; FRD Approval roles
  Business Owner, Key User, Functional Consultant, Project Manager; loop-back wording "<decision> = <label> → ↩ กลับไปที่
  <target>"; "earlier step" = row order in the flow table (not the diagram).
- File names: FRD_<Client>_<Main|All>, SRS_<Client>_<Main|All>, UAT_<Client>_<scenario ID | mains | Selected>,
  CR_<Client>_<Project> + `_YYYYMMDD-HHMM`.
UI (2026-12-08 regroup; user wants less crowding, functions grouped by task in workflow order, rounded corners, primary
add buttons on the left, dark theme with light exports; the user will say what to change)
- UI wording is formal (user 2026-12-15): never 'ติ๊ก'; use 'เลือก' (also 'ใด' / 'หาก' rather than 'ไหน' / 'ถ้า').
  User 2026-12-16: the word must not appear anywhere (UI, code comments, exports, AI output); use "เลือก", or English
  "Checked" (e.g. table cells). Only the find & replace presets and the AI prompt's ban line name the word itself.
- 🔎 ค้นหาและแทนที่ (⋯ โปรไฟล์ menu, editors only, Ver 2026-12-16 12:23): ค้นหา / แทนที่ด้วย, presets "ติ๊ก → Checked" /
  "ติ๊ก → เลือก", scope checkboxes กฎ / ขั้นตอนและ Flow Note / Scenario / รายการ CR / ข้อมูลหน้าปก (default all); literal,
  case-sensitive match anywhere inside string fields (tabs / newlines kept). Never touches IDs or refs (`FR_SKIP`: rule /
  step / flow / scenario IDs, Next Step, Rule, Flow, Step IDs, branch, list values). Preview table (item · field · before →
  after · count) → ✓ ยืนยันแทนที่ = one undo step, profile becomes unsaved (user presses 💾).
- Re-layout approved by the user 2026-12-16 (mockup `qa-work/mock/project/Main.dc.html`), built in phases; the user is the only
  user for now, so each phase may be pushed when done. Phase 1 (Ver 2026-12-16 11:12) = shell; phase 2 (12:23) = smart import /
  export hub; phase 3 (14:12) = rules list → detail; phase 4 (14:41) = flows list → detail; phase 5 (15:10) = scenarios list → detail (all 5 phases built).
- Login page (Ver 2026-12-17 16:54): before sign-in the page shows ONLY a sign-in card (`body.gate`, `#loginPage`, 🔑 เข้าสู่ระบบด้วย
  Google); nothing else and no data. Signing out returns to it and clears the screen and browser copies.
- Login page style (user 2026-12-17, Ver 2026-12-17 17:38; style taken from a reference mockup, never its name/logo/text):
  full-screen page, radial glow in the accent colour at the top centre, faint dot grid, faint concentric rings around an
  original inline-SVG flow icon; centred column max 400 px: "Rules & Flow Builder" (accent) · heading "เข้าสู่ระบบ" · muted
  description · ONE full-width pill button (52 px, accent fill, official multicolour Google G in a white circle) "เข้าสู่ระบบ
  ด้วย Google" · note "ใช้บัญชี Google ที่ได้รับคำเชิญ · ผู้ที่ยังไม่มีสิทธิ์โปรดติดต่อผู้ดูแลระบบ" · status line `#lgMsg` small
  muted · Ver at the bottom (`#lgVer`, copied from the top-bar stamp). Google sign-in ONLY: no e-mail / password, sign-up,
  remember-me or forgot-password. App palette (dark navy + teal), light theme = same layout on a light background.
  Auth logic unchanged (`#lgIn` uses the `#fbIn` handler, popup → redirect fallback).
- Sign-in errors (bug 2026-12-22, Ver 2026-12-22 12:17; invitees came back to the login page still signed out): popup first; redirect ONLY
  on auth/popup-blocked or operation-not-supported-in-environment (sessionStorage `rfb-auth-redirect` set first); popup closed / cancelled
  = message, no redirect. `getRedirectResult()` runs at init. Back from a redirect still signed out ⇒ persistent explanation (browser
  blocked sign-in data: use Chrome / Edge on a computer, allow pop-ups + third-party cookies, turn off Block third-party cookies / Safari
  Prevent cross-site tracking) + ↻ retry (popup only). Every error stays in `#lgMsg.err` in Thai (`lgErrHTML`: popup-blocked, closed,
  unauthorized-domain names the hostname, network, web-storage-unsupported, user-disabled, in-app / disallowed_useragent). In-app
  browsers (UA Line/ FBAN FBAV Instagram MicroMessenger Teams wv, `lgInApp`) show `#lgInApp` "กรุณาเปิดลิงก์นี้ใน Chrome / Safari" + ⎘ คัดลอกลิงก์.
- Project mode top bar (`body.pjmode`): ลูกค้า ▾ (Admin = all customers, others = customers with an accepted project) · โครงการ ▾
  (accepted memberships; Admin = all) · role badge (Owner / Admin / ผู้ดูแลโครงการ / แก้ไขได้ / ดูอย่างเดียว) · 💾 บันทึก · ⋯ เครื่องมือ
  · 👥 ผู้ใช้ & สิทธิ์ (+ invitation count) · account · ⚙. Profile controls are hidden (`.pfonly`); a project has one data set.
- Sidebar group "การจัดการ": ลูกค้า (Admin and project admins only) · โครงการ · ผู้ใช้ & สิทธิ์; list → detail pages in the same style
  as rules / flows. ลูกค้า: master fields (Admin), Sites / ผู้ปฏิบัติงาน / ผู้ติดต่อ (Admin + project admins of that customer), its projects.
  โครงการ: Admin creates (customer, code, names, scope, systems, sites in scope, dates, status, PM, doc version, prepared by); project admin
  edits all but code; ▶ เปิดโครงการนี้; 👥 สมาชิก. ผู้ใช้ & สิทธิ์: my invitations (accept / decline), my projects, members of a project
  (invite, role, re-invite, remove, hand over / set the project admin), default customer per user (Admin), Admins (Owner).
  Invitations send NO e-mail (user 2026-12-22): every pending member row (seen by whoever can manage the project) has ✉ ส่งอีเมลเชิญ
  (`mailto:` from `pjInvMsg` / `pjMailto`: subject "คำเชิญเข้าร่วมโครงการ <code> · <name> — Rules & Flow Builder", body = inviter, customer,
  project, role, link location.origin + pathname, 4 steps; CRLF) and ⎘ คัดลอกข้อความเชิญ (same text, `pjCopy` clipboard → execCommand fallback);
  invite / re-invite toasts and the help text say to use them. Legacy client invitations: not added (edit-then-save modal).
  Gmail button (user 2026-12-23, Ver 2026-12-23 10:23): buttons per pending row = ✉ ส่งทาง Gmail (FIRST; `pjGmail`: window.open(
  `https://mail.google.com/mail/?authuser=<my e-mail>&view=cm&fs=1&to=&su=&body=`, "_blank", "noopener"), same subject / body as the mailto,
  `\n` line breaks) · ✉ โปรแกรมอีเมล (the old mailto, tooltip "เปิดโปรแกรมอีเมลที่ตั้งไว้ในเครื่อง เช่น Outlook") · ⎘ คัดลอกข้อความเชิญ.
  Dangerous buttons need a second click. Old (legacy) mode: description below.
- Top bar (one row, wraps when narrow): app name + Ver · ลูกค้า select (+ owner e-mail for clients I don't own) · โปรไฟล์ select ·
  💾 บันทึก · ⋯ โปรไฟล์ (name / new / copy / ⇢ copy to / 🧹 start over / delete) · status (ellipsis) | right: 👥 ลูกค้า & สิทธิ์
  (signed in only) · the ONLY Google sign-in place: 🔑 button, or 👤 e-mail menu (ออกจากระบบ) · ⚙ (👀 ดูข้อมูลตัวอย่าง,
  ⓘ วิธีเริ่มใช้งาน, theme). The pfWarn prompt is a full-width row of the top bar. No 📁 ไฟล์ / ⤓ ดาวน์โหลดแม่แบบ menus any more.
- Left sidebar (`nav.sidenav`, buttons with `data-nav`, `aria-current="page"` on the open page; above the content below 900 px):
  1 ข้อมูลโครงการ · 2 กฎทางธุรกิจ (count) · 3 Flow (count) · 4 Scenario (count) · 5 เอกสาร & ส่งออก, then ⤒ นำเข้าไฟล์ (data-ro)
  and ⤓ แม่แบบ & คู่มือ (⤒ นำเข้าไฟล์ opens the file picker directly (smart import); ⤓ แม่แบบ & คู่มือ opens the นำเข้า page). Pages = `pane-info|rules|flow|scen|doc|io`, opened by `showTab()`;
  the last page is remembered (`rfb-tab`). Any element with `data-nav="<page>"` opens that page.
- Page 2 กฎทางธุรกิจ (phase 3, Ver 2026-12-16 14:12; user: "หัวข้อที่หน้า overview แล้วกดเข้า detail"): bar = ＋ เพิ่มกฎ · 🔤 จัดรหัสตามกฎหลัก ·
  🗑 ลบที่เลือก (same confirm, lists flows) · ↶ · status counts | right: seg ☰ รายการ / ▤ ตาราง (remembered `rfb-rview`) + 👁 มุมมองตาราง (table
  only). ☰ รายการ (default, `#rulesList`) = groups by `mainKey(main)` (collapsible `<details>`, count), one row per rule: checkbox · Rule ID ·
  name (empty ⇒ Sub Function) + second line Sub Function · condition title (first line) · Site (empty ⇒ ทุก Site) · "ใช้ใน n Flow" · Status
  chip (empty ⇒ Draft) · ›; search + Site/user filter apply. Click = detail. ▤ ตาราง = the old full editable table, unchanged. Only the
  shown view is rendered. Detail (`RV.open` = Rule ID, `#ruleDetail`, `openRule(id)` from anywhere, `closeRule()`): ← กลับไปรายการกฎ ·
  breadcrumb กฎทางธุรกิจ › Main › ID · ↶ · ‹ ก่อนหน้า n / N ถัดไป › (list order after filters) · title card (ID, name, Status, 🗑 ลบกฎ) · cards
  ข้อมูลหลัก / เงื่อนไขและผลลัพธ์ / วิธีดำเนินการ / การควบคุมและอ้างอิง with ALL rule columns (same keys, data-k/data-i ⇒ same save,
  one undo step per field, rename-rule logic). Long fields (CT_KEYS) show the structured preview (ctHTML); click / Enter = edit in place
  (Tab = column), leaving the field shows the preview again; ⤢ ขยาย = the big editor. Side cards "ใช้ใน Flow" (flow → steps; click opens
  the flow and flashes the step row, `gotoStep`) and "Scenario" (ruleTarget or row rules; click opens the scenario editor). Esc (not in a
  field) / sidebar "กฎทางธุรกิจ" = back to the list; ＋ เพิ่มกฎ in list view opens the new rule's detail (name focused); Flow "ดูกฎของ
  Flow นี้" filters the list. Viewers: fields read-only, add / delete / checkboxes hidden, empty long fields show "(ว่าง)".
  [รอยืนยัน] list columns, field grouping, Esc / sidebar behaviour; no ↻ เรียงรหัส for rules (it exists only for steps).
- Page 1 ข้อมูลโครงการ: cover-info form (#infoGrid) + card Site & ผู้ใช้งาน (sites with user counts; 🏬 button opens the dialog).
- Page 5 เอกสาร & ส่งออก = the ONLY place for exports (phase 2, Ver 2026-12-16 12:23): cover summary + link to page 1, then
  cards in a grid (3 columns, 2 below 1180 px, 1 below 640 px), each = group label · title · one-line description · scope ·
  download buttons at the bottom. Groups: ข้อมูล (Excel กฎและขั้นตอน TH/EN · Excel Test Scenarios · สำรองข้อมูลทั้งหมด .json,
  card hidden for viewers) · Flow (ภาพ Flow: flow select `#exFlow`, default = the open flow, ⤓ PDF = the old "PDF เฉพาะ Flow
  นี้" + ⤓ draw.io, using the Flow page's direction / Lane; exporting another flow does not change the open flow) · เอกสาร
  (เอกสาร Spec with its scope/outline in a collapsed "เลือกขอบเขต / ตรวจโครงเอกสาร ▾" (opened = full-row card) · FRD · SRS ·
  UAT (Control ID pattern) · CR (✎ รายการ CR) · เอกสารรับรองผล (sign-off dialog)). No sticky export bar, no 1-2-3 steps.
  Flow page keeps only "⤓ ส่งออก…" (→ page 5 Flow card with the open flow selected, `goExport()`) and ⤒ draw.io; Scenario page
  keeps "⤒ นำเข้า / ⤓ แม่แบบ…" (→ import page) and "⤓ ส่งออก…" (→ page 5). Viewers may use every export except .json.
- Page นำเข้า / แม่แบบ & คู่มือ: ONE ⤒ นำเข้าไฟล์ drop zone (`#smartIn`, .xlsx .xls .drawio .xml .svg .json, drag-and-drop on the
  card); `smartImport()` detects the type and hands off to the unchanged importers: .json → backup restore (`pfRestoreFile`),
  .drawio/.xml/.svg → draw.io import into the open flow (no flow ⇒ Thai toast), Excel with rules/steps/info/sites/users
  sheets → Excel import (`xlImportFile`), with UAT Steps / Test Cases sheets → scenario import, with both ⇒ small modal
  (นำเข้ากฎและขั้นตอน / นำเข้า Scenario), unknown ⇒ message listing the sheet names. Secondary links under it: "หรือเลือกชนิดเอง:
  Excel กฎและขั้นตอน · Scenario · ไฟล์สำรอง .json". Hidden for viewers (note instead). Templates unchanged. ⤓ แม่แบบ Excel,
  ⤓ แม่แบบ Scenario, 📘 คู่มือการใช้งาน (PDF) / (Word) (visible to everyone). Welcome / sample-bar ⤒ นำเข้า Excel open the
  smart picker. The app reads `docs/guides/manual_latest.json` {version, pdf, docx}
  (relative paths, fallback built in) and downloads the dated file by its own name; 404 / offline ⇒ Thai toast.
- Sample bar, welcome card and the search + Site/user filter bar sit at the top of the content; the filter bar shows only
  on the rules and Flow pages.
- Welcome card (1 ⤓ template → 2 fill → 3 ⤒ import; + add rule / flow / sample) while the open data is empty.
  Accepting an invitation switches to that client. Importing with no open profile asks for the profile name (default = file name).
- Single-item 🛠 menus became buttons
  (🔤 จัดรหัสตามกฎหลัก, ↻ เรียงรหัส).
- Page 3 Flow (phase 4, Ver 2026-12-16 14:41; user: "ทำหน้า overview เหมือน function กฎทางธุรกิจ … กดแล้วเข้าไปที่ detail"): default =
  list (`#flowListBox`, bar ＋ เพิ่ม Flow · ↶ · "ทั้งหมด n Flow · n ขั้นตอน") grouped by Main Function (`flGroups`, explicit or inferred,
  mainKey; collapsible `<details>`, count, `FV.closed`), one row per flow: Flow ID · name + second line Main Function ("(อัตโนมัติจากกฎ)"
  when inferred) · first step → … → last step · n ขั้นตอน · n Decision · n กฎ · Scenario n / "ยังไม่มี Scenario" (scenarios whose flow,
  row flow or row Step IDs point to it, `scFlowsOf`) · ›; search + Site/user filter apply. No bulk delete (delete stays in the detail).
  Detail (`FV.open` + `curFlow`, `#flowDetail`): `#fdTop` = ← กลับไปรายการ Flow · breadcrumb Flow › Main › ID · ↶ · ‹ ก่อนหน้า n / N
  ถัดไป › (`flowOrder()` = filtered list order, the open flow always kept) · view seg ตาราง / ทั้งคู่ / แผนภาพ; then the unchanged
  "Flow นี้" bar (ID, name, Main Function, ดูกฎ, ลบ Flow, ⤓ ส่งออก… (→ page 5), ⤒ draw.io), steps table, diagram toolbar, edit mode.
  "ทั้งคู่" = table left (scrolls sideways) + sticky diagram right when the Flow page content is ≥ 940 px wide (container query on
  `#pane-flow`, ≈ window ≥ 1200 px with the sidebar; user 2026-12-16), narrower = stacked. The old flow picker (`#flowChips`) is
  hidden; Ctrl+K picker still works and opens the detail. `openFlow(id, stepId?)` opens a flow detail from anywhere (rule detail
  "ใช้ใน Flow" via `gotoStep` = row flashed + box highlighted, scenario list Flow IDs `data-openflow`, ＋ เพิ่ม Flow (name selected),
  Ctrl+K, helper-made flows, draw.io import target); `closeFlow()` = back to the list with the row flashed. Esc (not in a field, no
  modal / menu / pick list / diagram edit or selection) and sidebar "Flow" = back to the list; deleting the flow = back to the list.
  Excel import only updates `curFlow` (no page switch). Filters never hide what was just imported or viewed (bug 2026-12-21,
  Ver 2026-12-21 14:36): after an Excel / draw.io import, and on leaving a flow / rule detail, items hidden by the search or Site / user
  filter clear ALL filters with a message (`filtReveal`); the search box has autocomplete off (no restored search after reload). List vs detail is not remembered across reload (same as rules); profile /
  workspace change (`undoClear`) returns to the list. Viewers: add / delete / ↶ hidden, fields read-only.
  Save + refresh (user 2026-12-23, Ver 2026-12-23 10:18): `#fdTop` has 💾 บันทึกและอัปเดตแผนภาพ (`#flowSave`, data-ro, all three
  views). `flowSaveNow()` = blur the focused field (Next Step row numbers → Step IDs, Level, Main Function), `repairNextRefs`, redraw
  head / table / warnings / diagram at once, then the SAME `pfSave` as 💾 บันทึก (checks + messages; success toast "บันทึกแล้ว และอัปเดต
  แผนภาพตามตารางแล้ว"). Ctrl+S and the top 💾 on the Flow detail call it (`saveSmart`). Badge "มีการแก้ไขที่ยังไม่บันทึก" + amber ring
  while the flow's steps / routes differ from the last manual save (`FV.sig`, `flowSig`; auto-save does not clear it). The diagram
  still redraws live 350 ms after each edit; while typing in a Next Step cell a plain number is drawn as the row it will become (`nextToIds`).
  Confirmed by the user 2026-12-23: the top-bar 💾 acts like this button on the Flow page; the badge clears only on a manual save;
  the button sits next to the view switch.
  Steps table (user 2026-12-23, Ver 2026-12-23 11:28; screen only, `STEP_VIEW_ORDER`): # (checkbox + row number, Step ID small
  under it, click = copy; no Step ID column) · Step Name · Type · Next Step / ไปที่ขั้นตอนถัดไป (picker, see Flows) · Lane · System ·
  Rule · Flow Note · Description · Remark · Site · Level (last). Default widths Name 170 / Type 100 / Next 264 so the Next Step cell
  is visible in "ทั้งคู่" without scrolling (user widths / hidden columns in 👁 มุมมอง still apply). Excel / template / import
  column order and headers are unchanged (STEP_COLS). The "ขั้นใหม่จะต่อจาก …" hint only uses the free space of the toolbar
  (it no longer wraps the bar and shifts the table on the first click in a row).
  [รอยืนยัน] Description / Remark placed after Flow Note (not named by the user); row ⌨ พิมพ์ returns to chips on leaving the cell.
  [รอยืนยัน] list columns, first → … → last path text, Esc / sidebar behaviour, no bulk delete.
- Page 4 Scenario (phase 5, Ver 2026-12-16 15:10; user "ได้เลย"): default = list. Bar (left): ＋ เพิ่ม Scenario ▾ (E2E UAT / System
  Test Case → `scAdd` creates it at once with its ID (SYS = prefix of the open flow's Main Function) and opens its detail with the name
  focused) · 🤖 AI / ตัวช่วย · ⤒ นำเข้า / ⤓ แม่แบบ… (→ import page) · ⤓ ส่งออก… (→ page 5) · ↶ · 🗑 ลบที่เลือก (n) (confirm, one undo
  step) · "ทั้งหมด n Scenario · E2E n · System n". Then the filters (type / main / flow / status / check) + size line "~xx KB / 240 KB",
  the list (`#scenList`) grouped E2E UAT Scenario / System Test Case (collapsible `<details>`, count, `SV.closed`; System has a
  sub-heading per Main Function), one row per scenario: checkbox · ID · name (bold) + second line Main Function · Flow IDs (links,
  `data-openflow` = flow detail) · case type · source · n ขั้น · check badge ✓ / ⚠ / ✕ with Error / คำเตือน counts (scChk) · result
  chips Pass / Fail / Blocked / N/A / Not Run counts · status · ›; then the collapsible Coverage card (unchanged).
  Detail (`SV.open` = scenario ID, `#scenDetail`) REPLACES the old editor modal (`scOpen` removed) [รอยืนยัน]: top bar ← กลับไปรายการ
  Scenario · breadcrumb Scenario › E2E|System › ID · ↶ · ‹ ก่อนหน้า n / N ถัดไป › (`scenOrder()` = filtered list order); title card
  (ID, name, type, check badge, result chips, status, 🗑 ลบ Scenario = old confirm `scDelete`) + the AI note for AI-made ones; card of
  header fields (same fields as the modal, E2E / System sets, `scHeadHTML`); steps table (`SC_EDCOLS`, `scRowsHTML`, ＋ เพิ่มแถว, ↑ ↓ ✕);
  side panels ผลตรวจกับ Flow (scCheck of a normalised copy, live 300 ms; an issue with a row = click → row flashed + focused),
  Flow ที่เกี่ยวข้อง (flow + the steps it passes → `gotoStep` = flow detail with step flash), กฎที่ทดสอบ (ruleTarget + row rules →
  `openRule`). Edits are LIVE in state (no 💾 บันทึก Scenario button any more): one undo step per field (UNDO_BOX), row add / move /
  delete = one undo step; leaving a Step / Rule / Flow cell turns it into IDs; leaving the detail (`scFinish`: back, Esc, sidebar,
  prev / next, another openScen) normalises the scenario and drops empty rows. A new System scenario re-gets its ID when its Flow /
  Main Function changes to another prefix, only while it was created in this page session (`SV.fresh`). An empty name = A02 Error
  in the check (no blocking). `openScen(id)` opens a scenario from anywhere (rule detail "Scenario" panel `data-goscen` = ID).
  Esc (not in a field, no modal / menu) and sidebar "Scenario" = back to the list (row flashed); deleting = back to the list;
  profile / workspace change (`undoClear`) = list. Viewers: add / AI / select / delete / ↶ / row buttons hidden, fields read-only.
  `openRule()` now always renders the rule page (fix: opening a rule from another page showed an empty rules page).
  [รอยืนยัน] detail replaces the modal with live edits (no save button), list columns, System sub-headings, bulk delete.
- Every downloaded file gets `_YYYYMMDD-HHMM` (Bangkok) before the extension unless it already has one.
- Templates: Type and Level drop-downs block other values; other drop-downs warn (Excel "warning" style, preview flags them).

## Client: Crossmax (PRIME WMS) — keep rule sets separate
Rule sets must not be mixed: Split Order, Packing and STO each live in their own file/profile.
Split Order (SPL, 15 rules, flow "Platform → Fuze", file `docs/clients/crossmax/Business_Rules_Crossmax_SplitOrder_*`)
- Delivery type: **Seller own fleet** / **Platform own fleet**. Only Seller own fleet sends order data to Fuze and gets
  delivery status back; Platform own fleet uses the Platform tracking, creates CO 1:1 directly (never via Fuze), and OMS
  polls Get status from the Platform until delivered.
- Box split (CO calc), decided by the user 2026-12-09 17:23 (replaces "each 8 of spare turns 32→24 first"):
  n = ceil(QTY/32) boxes (fewest boxes); pick sizes 32/24/16 that add up to QTY exactly, using as many 32 as possible,
  then 24, then 16. 40 = 24+16, 48 = 32+16, 56 = 32+24, 64 = 32+32, 72 = 32+24+16, 80 = 32+32+16, 88 = 32+32+24,
  96 = 32+32+32. Boxes sorted big→small (CO1, CO2, …). Fill order of Packages/SKUs is not required; the quantity per
  CO must match its box size.
  QTY not a multiple of 8: the LAST box may be not full (user 2026-12-09). Applied as: round QTY up to the next multiple
  of 8 (min 16), pick boxes as above, the last (smallest) box gets the shortfall, e.g. 65 → 32+24+16 with CO3 = 9;
  10 → one 16 box with 10; 100 → 32+32+24+16 with CO4 = 12. Confirmed by the user 2026-12-09 ("กล่องสุดท้ายเป็นกล่องเศษ").
- 1 Package = 1 Tracking. A CO can span packages; some COs share a package. Per Platform package send ONE tracking =
  tracking of the lowest-seq CO containing it (RTS and Confirm); status goes back to the original Platform package.
- CO goes to WMS as soon as it is created (no stock check). Cancel before Start Pick ⇒ Confirm Pick blocked; cancel
  before/during Pack ⇒ Confirm Pack blocked. Pack Completed ⇒ GI per CO. Invoice request + AR Invoice only after ALL
  COs of the Sale Order are Pack Completed, then RTS. Tracking fail = Delay, then continue (no loops).
- Seller own fleet after RTS: Fuze pushes status to OMS, then Confirm to Platform.
- Answers from the user 2026-12-09:
  - Filling boxes: no required order of Packages or SKU lines; only the quantity per CO must match the box size.
  - Delivery status is not part of the split logic: COs are packed and sent to OMS; when all COs of the Sale Order are
    packed, delivery comes after shipping is complete.
  - One Sale Order can contain both Seller own fleet and Platform own fleet packages.
  - Platform own fleet never splits: 1 Package = 1 CO, whatever the quantity.
  - Fuze: the order is sent once; on an error response there is no automatic retry. The user tells the Fuze admin to fix
    it, then we re-send manually.
  - Cancel is for the whole Order only (no partial cancel by Package or SKU).
  - OMS polls Get status from the Platform about every 5–10 minutes.
  - Data sent to Fuze (2026-12-09): mainly the Order number, product (SKU) and QTY.
  - Seller own fleet after Confirm Pack + Invoice (2026-12-10): Fuze picks up at the warehouse and sends pick-up data ⇒
    we set Shipment status = Pick up; after delivery Fuze sends delivery data ⇒ we update the Shipment (delivered);
    then Confirm goes to the Platform. Fuze error on sending the order: user informs the Fuze admin, then re-sends
    manually (no auto retry). Mixed SO: both fleet branches join one step "wait until all COs of the SO are Pack
    Completed" and request the Invoice once.
  - Answers 2026-12-10: F01-09 re-send loops back to "ขอ Tracking" (↩ pill is fine). The Platform takes Confirm BY
    PACKAGE: Seller own fleet = we get the data from Fuze and send Confirm ourselves; Platform own fleet = the Platform
    handles Confirm itself (we send none). Fuze sends Pick up / Delivery per tracking line (per CO). A mixed SO is
    complete only when both fleet types are done; Invoice only after ALL x COs from the split are Pack Completed.
  - Each CO = 1 Tracking; only the FIRST tracking of a Seller own fleet package goes to the Platform (user 2026-12-10).
    Applied as: a package's Confirm is sent when the CO of that first tracking is Delivered (other COs holding the
    same package are not awaited).
  - A Sale Order with both fleet types waits until ALL its COs (both types) are Pack Completed before the Invoice
    request (confirmed 2026-12-09).
  - Confirmed 2026-12-09: the total QTY used for the box split counts ONLY Seller own fleet packages (Platform own fleet
    never splits). Delivery status has nothing to do with the CO split; Confirm is sent after shipping is complete.
Packing (PCK, 10 rules + flow F01 26 steps; manual 4.3: Web / Web+Inventory / Pack Direct / Cancel Pack)
- Answers 2026-12-09: Group pick cannot be short — the pick method locks at 100% (no partial pick case). Pack Direct
  also passes through status Packing.
STO (Stock Transfer Order)
- "STO" = system allocates automatically: FEFO for expiry-controlled items, else FIFO by GR Date. "STO w Pick" = user picks manually.
- STO To ≠ STO From, STO To required, QTY ≤ Stock. Status Draft → New (Submit) → Completed (after Pick & Pack).
  STO To ≠ STO From is checked from the moment the STO is being created (answer 2026-12-09).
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
- User manual (คู่มือการใช้งาน): when docs-writer makes a new dated manual PDF/Word in `docs/guides/`, it updates
  `docs/guides/manual_latest.json` (version + both relative paths) so the app's 📘 button serves it; no index.html edit.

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

Way of working (user decision 2026-12-09, replaces "test every build")
1. Dev phase: `tool-dev` builds feature by feature, per function. No QA run after each build.
2. QA comes later and tests ONLY the named function(s) with targeted cases (no full regression), to save time.
3. While Dev works, BA (and docs) do nothing; each team works on its own part, and the outputs are merged only at the
   Final step (BA updates client files, docs update guides, QA final check) when the user calls it.

Typical routing
- "แก้/เพิ่มฟีเจอร์ …" → `tool-dev` only; `qa-tester` later on the named function when the user asks.
- "ทำ Spec ของ …" → `docs-writer`. Hosting/Firebase/way-of-working changed → also `docs-writer` to update the guides.
- "… ทำงานยังไง / กฎ … คืออะไร" → `system-qna`.
- "เขียนกฎ / ออกแบบ Flow ของลูกค้า …" → `ba-analyst` (then the user imports the file into the app).
- The user gives overall orders to the coordinator (decided 2026-12-07); they call an agent directly only for special work.
- The user can also call one directly: "ใช้ agent tool-dev …" or type `@` and pick the agent.
Only one agent edits `index.html` at a time. Nobody pushes unless the user says so.
