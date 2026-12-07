# docs/ — ไฟล์งานของโปรเจกต์ (ฉบับล่าสุด ณ 2026-12-07)

ไฟล์ในโฟลเดอร์นี้เป็นไฟล์ทำงาน ไม่ได้ถูกใช้โดยหน้าเว็บ (หน้าเว็บคือ `index.html` ที่โฟลเดอร์บนสุด)
ไฟล์เวอร์ชันเก่าทั้งหมดยังอยู่ในโปรเจกต์บน claude.ai ถ้าต้องการย้อนดู

| โฟลเดอร์ | ไฟล์ | ใช้ทำอะไร |
|---|---|---|
| templates/ | Business_Rules_Template_TH_20261206-0222.xlsx, _EN_ | Template สร้างกฎและ Flow ใหม่ (ไม่ต้องใส่ ID) ล่าสุด |
| clients/crossmax/ | Business_Rules_Crossmax_SplitOrder_TH/EN_20261205-1449.xlsx | Split Order (SPL) 15 กฎ + Flow Platform → Fuze ล่าสุด |
| clients/crossmax/ | Business_Rules_Crossmax_Packing_TH/EN_20261205-1710.xlsx | Packing (PCK) 10 กฎ + Flow F01 26 ขั้น ล่าสุด |
| clients/crossmax/ | Business_Rules_STO_Crossmax.xlsx | STO และ Flow จาก WMS User Manual v2.7 (INB/MOV/OUT/INV/PRD/INT) |
| clients/crossmax/ | Business_Rules_Crossmax_20261204-1639.xlsx | OMS001 Platform → Fuze ฉบับ dev-spec (ก่อนแยกเป็นชุด Split Order) |
| clients/crossmax/ | Spec_Crossmax_SplitOrder_20261205-1438.pdf | Functional Spec ของ Split Order |
| clients/crossmax/flows/ | OMS001_Platform_Fuze_20261204-1540.drawio, Packing_Flow_20261205-1710.drawio (+pdf/png) | แผนภาพ draw.io ล่าสุด |
| firebase/ | firestore-rules-team_20261205-0219.txt | Firestore Rules ชุดทีมที่ใช้อยู่ |
| guides/ | คู่มือ_GitHub_Firebase_20261206-0259.docx/.pdf + src/ | คู่มือ GitHub Pages + Firebase และสคริปต์สร้างคู่มือ |
| qa/ | QA_Report_index_20261206-0248_20261206-0258.md | รายงาน QA ล่าสุด |
| samples/ | ตัวอย่าง_Export.docx/.pdf | ตัวอย่างรูปแบบเอกสารที่ใช้อ้างอิง (ฟอนต์ Tahoma) |

หมายเหตุ: ไฟล์ Excel ของลูกค้าให้สร้างใหม่ด้วยปุ่ม Export Excel ในหน้าเว็บเมื่อมีการแก้ ไม่ต้องแก้ด้วย openpyxl (Dropdown จะหาย)

> `clients/` และ `samples/` อยู่ใน .gitignore จึงอยู่ในเครื่องเท่านั้น ไม่ขึ้น GitHub (repo เป็น Public)
