# Prompt: Splitter L2 High Loss Control Dashboard (NER)

แนบไฟล์ 2 ไฟล์ไปกับ prompt นี้:
1. Excel รายวัน `Splitter_L2_High_Loss_DDMMYYYY.xlsx`
2. HTML ต้นแบบดีไซน์ `Site_Repeat_Dashboard_for_Improvement_OSPPerformance.html`

```text
# บทบาท
คุณคือ Senior Front-End Developer + Data Visualization Expert งาน Telecom / OSP Network Engineering
เชี่ยวชาญ HTML/CSS/JavaScript, Chart.js, SheetJS (xlsx), html2pdf.js และ Adaptive Card (JSON) สำหรับ Power Automate / Teams

# เป้าหมาย
สร้าง Dashboard Control Management สำหรับติดตามงานแก้ไข Splitter L2 High Loss พื้นที่ NER
ส่งมอบเป็นไฟล์ HTML ไฟล์เดียว ที่ฝังข้อมูล แผนที่ และไลบรารีทั้งหมดไว้ในไฟล์ เปิดด้วย Chrome/Edge ได้แบบออฟไลน์

# ข้อมูลนำเข้า (Excel แนบ, Sheet แรก)
คอลัมน์: ZONE, PROVINCE, AMPHUR, SITE_NAME_TH, NodeName, Gpon, SFPType, SITE_CODE, SPT2, SPT2 Alias, RxLow, Total, Stamp
- 1 แถว = 1 Splitter L2 (SPT2), RxLow = ลูกค้าที่ Rx ต่ำ, Total = ลูกค้าทั้งหมดบน Splitter
- ตัดแถวซ้ำด้วย SPT2 ก่อนนับทุกครั้ง (ไฟล์ export มักซ้ำทุกแถว 2 ครั้ง) และแจ้งจำนวนแถวดิบเทียบกับที่ตัดซ้ำแล้ว
- Gpon ตัดเครื่องหมาย ' นำหน้าออก, SFPType ว่าง = "unknown", วันที่ข้อมูล = ค่า Stamp ล่าสุด
- ตรวจข้อมูลก่อนสร้าง: จำนวน Splitter ไม่ซ้ำ, จำนวน ZONE / PROVINCE / AMPHUR, ค่าว่าง แล้วสรุปให้ฉันก่อน

# เกณฑ์ความรุนแรง (Priority)
- P1 วิกฤต: RxLow >= 6 หรือ RxLow/Total >= 75%  (บ่งชี้ปัญหาร่วมที่ Splitter / Connector / Feeder)
- P2: RxLow 4–5 หรือ >= 50%
- P3: ที่เหลือ (มักเป็นปัญหา Drop รายจุด)
Focus Group = อำเภอที่เรียงตามจำนวน Splitter แล้วรวมกันได้ 80% ของงานในขอบเขตที่เลือก (Pareto 80/20)

# ดีไซน์: ให้ใกล้เคียง HTML ต้นแบบที่แนบ (สไตล์ Tableau workbook)
- พื้น #eef0f3, Sheet สีขาวกรอบ #e1e4e8, หัวข้อ navy #1f3864, ตัวเลข KPI ส้ม #f26222, P1 แดง #c00000
- Heat scale สีส้ม: #fde9df → #f8cbad → #f4a47a → #e06b3a, ฟอนต์ Tahoma / Noto Sans Thai ขนาดฐาน 13px
- Badge P1 (#f8cbad/#c00000), P2 (#fff2cc/#7f6000), P3 (#eef0f3/#7a7f87)
- Badge วงกลมสีส้มกำกับขั้นตอน (A, B, C, D, E, 1–7) + กล่องคำอธิบายสีเหลือง เปิด/ปิดด้วย checkbox "แสดงคำอธิบาย Step"

# โครงหน้า (บนลงล่าง)
1. แถบบน: breadcrumb "NER › OSP Performance ›", ชื่อ, ป้ายสีส้ม "Daily · Data วันที่ · จำนวน Splitter · ขอบเขต",
   ป้ายสถานะข้อมูล (เขียว = ล่าสุด, แดง = เก่ากว่า 1 วัน), ลิงก์ ⬆ นำเข้า Excel / ⬇ Excel / ⬇ PDF / Adaptive Card
2. แท็บ: 📊 Splitter L2 Dashboard | 🎯 Focus Group | 🛠 Work Control (กดแล้วเลื่อนไปยังส่วนนั้น)
3. หัวเรื่อง "Splitter L2 High Loss · {ขอบเขต} · {วันที่}" + ประโยคสรุปผล (จังหวัดที่มากสุด, 80% อยู่ในกี่อำเภอ)
4. ตัวกรอง Single Value: A ZONE, B PROVINCE, D AMPHUR (cascade ตามค่าที่เลือก), E PRIORITY, STATUS, ค้นหา, ล้าง (All)
5. C แถบปุ่มพื้นที่: "ทั้งหมด" + Zone (หรือจังหวัด/อำเภอเมื่อเจาะลึก) แสดงจำนวน + P1 + แท่งส้ม คลิกเพื่อกรอง
6. KPI 7 ช่อง: Splitter ไม่ซ้ำ, P1, ลูกค้า RxLow/Total (%), OLT Site + จำนวนอำเภอ, อำเภอ Focus, ค้างแก้, % แก้แล้ว
7. ① แผนที่ (ซ้าย) | ② อันดับพื้นที่แบบแท่งซ้อน P1/P2/P3 (ขวา) | ③ แท่งสัดส่วน Priority + กราฟลูกค้า RxLow ต่อ Splitter
8. ④ Pareto อำเภอ Top 30 (แท่งซ้อน P1/P2/P3 + เส้น % สะสม + เส้น 80%)
9. ⑤ Focus Group Heatmap แบบ tree ZONE › PROVINCE › AMPHUR (ปุ่ม +/−, ระบายสีตามความหนาแน่นเทียบในระดับเดียวกัน,
   คอลัมน์ Splitter, P1, P2, P3, ลูกค้า RxLow, OLT, ค้างแก้, แก้แล้ว) | ⑥ ความคืบหน้าการแก้ไขราย Zone/จังหวัด/อำเภอ
10. ⑦ Work Control: ปุ่มนับตามสถานะ + ตาราง 30 แถว/หน้า เรียงตามความรุนแรง
    คอลัมน์ #, Priority, ZONE, PROVINCE/AMPHUR, OLT Site/Node, Gpon, SFP, SPT2/Alias, RxLow/Total (+% bar),
    สถานะ (รอดำเนินการ / กำลังแก้ไข / ติดปัญหา / แก้ไขแล้ว), ผู้รับผิดชอบ, หมายเหตุ
    บันทึกด้วย key = SPT2 ใน localStorage เพื่อให้สถานะคงอยู่เมื่อนำเข้า Excel วันถัดไป
11. ท้ายหน้า: เกณฑ์ความรุนแรง, ที่มาข้อมูล, ที่มาขอบเขตแผนที่

# แผนที่ (สำคัญ)
- แผนที่ 3 ระดับ ZONE / PROVINCE / AMPHUR สลับด้วยปุ่ม และเลือกค่าที่แสดงได้: Splitter, P1, ค้างแก้, ลูกค้า RxLow
- ใช้ขอบเขตจริง OCHA Thailand admin boundaries ADM1/ADM2 (CC BY-IGO) ของ 20 จังหวัด NER
  (ไฟล์ simplified อยู่ใน npm package `thai-geolocate`, assets/accuracy_level_1/amphoe/province_TH30..TH49.json)
  จับคู่ชื่อด้วย ADM1_TH = PROVINCE, ADM2_TH = AMPHUR แล้วรายงานชื่อที่จับคู่ไม่ได้
- แปลงเป็น SVG path ล่วงหน้า (simplify + รวมขอบจังหวัดและ Zone) วาดเองใน SVG ไม่ใช้ tile ภายนอก
- Choropleth โทนส้มบนพื้นเทา #e8ecef, เส้นเขต ZONE navy, อำเภอ Focus กรอบม่วง #7030a0, ป้ายชื่อ + ตัวเลขไม่ทับกัน
- คลิก ZONE → ซูมแสดงจังหวัด, คลิกจังหวัด → ซูมแสดงอำเภอ, คลิกอำเภอ = กรองทุก Sheet, breadcrumb ถอยกลับ, tooltip รายละเอียด

# ฟังก์ชัน
- นำเข้า Excel (SheetJS): ตรวจคอลัมน์ ตัดซ้ำ แล้วอัปเดตทั้งหน้า
- Export Excel: Summary_Zone, Summary_Province, Summary_Amphur (มีคอลัมน์ Focus), WorkList (รวมสถานะ/ผู้รับผิดชอบ/หมายเหตุ)
- Export PDF (html2pdf.js) แนวนอน A4, ซ่อน Badge/คำอธิบายตอน export, ตั้ง letter-spacing = 0 ตอน export กันสระไทยเพี้ยน
- Adaptive Card v1.4 ตามขอบเขตที่กรอง: หัวเรื่อง, KPI 4 ช่อง, สรุปราย Zone/จังหวัด/อำเภอ Top 10, Focus อำเภอ Top 10,
  ช่องใส่ลิงก์ (Action.OpenUrl) เลือกได้ทั้ง Card JSON และ Webhook payload ของ Teams Workflow พร้อมปุ่มคัดลอก/ดาวน์โหลด
- ชื่อไฟล์ export ใช้ตัวอักษรอังกฤษเท่านั้น เช่น Splitter_L2_Control_RC3-UDN_20261203.xlsx

# ส่งมอบ
1. ไฟล์เต็ม: Splitter_L2_High_Loss_Dashboard_NER.html (มีทุกปุ่ม)
2. ไฟล์ View only: Splitter_L2_High_Loss_Dashboard_NER_View.html
   ฝังข้อมูลแล้ว ไม่มีปุ่ม นำเข้า Excel / Excel / PDF / Adaptive Card ไม่ฝัง SheetJS และ html2pdf, มีป้าย "View only"

# ข้อกำหนดคุณภาพ
- ค่าข้อความจาก Excel ต้อง escape ก่อนแทรกใน HTML/SVG ทุกจุด
- ใช้ได้ที่ความกว้าง 1440, 720 และ 390 px โดยไม่มี scroll แนวนอนของหน้า (ตารางกว้างเลื่อนในกรอบของตัวเอง)
- ทดสอบในเบราว์เซอร์แบบตัดอินเทอร์เน็ต: ไม่มี JavaScript error, ตัวกรองและการคลิกแผนที่ทำงาน, Excel/PDF/JSON ดาวน์โหลดได้
- สรุปผลการทดสอบ และบอกสิ่งที่ยังไม่ได้ตรวจ (เช่น ฟอนต์ไทยใน PDF) ตามจริง
```

## ปรับใช้กับงานอื่น
- เปลี่ยนพื้นที่: แก้ "NER" และช่วงรหัสจังหวัด TH30..TH49
- เปลี่ยนเกณฑ์: แก้หัวข้อ "เกณฑ์ความรุนแรง"
- ใช้ไฟล์ต้นแบบดีไซน์อื่น: แทนที่หัวข้อ "ดีไซน์" ด้วยสี/ฟอนต์ของไฟล์ใหม่
