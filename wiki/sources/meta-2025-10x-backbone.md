---
type: "source"
company: "Meta"
year: 2025
year_note: "Ngày đăng 2025-10-16 (trong URL); bài kể EBB từ khoảng 2015. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 67)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2025/10/16/data-center-engineering/10x-backbone-how-meta-is-scaling-backbone-connectivity-for-ai/"
tags: "Backbone, WAN, Express Backbone, Classic Backbone, DC metro, Scale up, Scale out, Backbone plane, ZR, IP/optical integration, DWDM, AI Backbone"
concepts: ["do-tin-cay-va-multi-region", "chi-phi-ha-tang"]
fulltext: true
---
# 10X Backbone: How Meta Is Scaling Backbone Connectivity for AI (2025)

**[[meta]] · 2025 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2025/10/16/data-center-engineering/10x-backbone-how-meta-is-scaling-backbone-connectivity-for-ai/)

> Số liệu là theo Meta, năm 2025. EBB bắt đầu chạy khoảng 2015, thời Facebook.

## Bối cảnh
- Backbone có hai network: Classic Backbone (CBB, IP/MPLS-TE, nối data center tới POP gặp nhà mạng) và Express Backbone (EBB, chỉ nối data center với nhau, chạy Open/R và traffic engineering tự viết với agent trên thiết bị và controller tập trung). Trước 2015, CBB gánh cả hai loại traffic.
- EBB là phần khó scale: data center mới mọc nhanh, vị trí chọn theo nhiều yếu tố ngoài chuyện dễ kết nối, và kéo fiber long-haul hàng trăm dặm tới từng site rất chậm. Kế hoạch scale phải kéo từ 2028 về 2024.

## Thay đổi chính
- **DC metro dựng sẵn**: hai vòng fiber trong metro nối với fiber long-haul, hai POP ra hướng xa, rồi data center chỉ cần nối vào vòng. Metro và long-haul thành hai network tách nhau.
- **Scale up**: chassis 12 slot (thêm 50% capacity so với 8 slot) và interface 800G thay 400G (gấp đôi). Cái giá: thiết kế nhiệt khó hơn, power density mỗi rack cao hơn, NOS phức tạp hơn, ASIC mới thì khó đưa vào hơn.
- **Scale out**: tăng từ bốn lên tám plane (gấp đôi capacity toàn cầu, nhưng phải restripe fiber ở nhiều nơi cùng lúc và routing khó khi các plane lệch capacity), hoặc nhiều thiết bị trong một plane ở một site (chỉ tăng chỗ cần, nhưng thêm failure mode: một thiết bị hỏng chỉ làm mất một phần plane).
- **IP/optical integration bằng ZR**: chức năng transponder chuyển vào module cắm trên router. Trước đó mỗi transponder tốn tới 2 kW cho 4,8–6,4 Tb; mỗi module ZR chỉ thêm 10–15 W. Tổng điện giảm 80–90%; tỉ lệ rack optical/IP từ 90/10 thành 60/40; mỗi rack nhận 4 cặp fiber thay vì 1.
- **AI Backbone** cho GPU cluster vượt một campus: chọn site trong bán kính giới hạn vì latency giữa endpoint ảnh hưởng hiệu năng cluster. Theo khoảng cách: module FR cho khoảng 3 km, LR cho 10 km, ZR cộng DWDM xa hơn (multiplex giảm 64 lần số fiber). Mỗi cặp fiber mang 64 × 800G (51,2T); một cặp site AI Backbone đã gấp đôi cả backbone toàn cầu xây trong 10 năm.

## Vì sao
- Dựng sẵn metro tách việc kéo fiber dài khỏi việc nối từng data center, nên site mới có kết nối nhanh hơn.
- Scale up phụ thuộc vendor, scale out nằm trong tay Meta; hai cách không loại trừ nhau và Meta dùng cả hai.
- ZR bỏ transponder rời nên lấy lại nhiều điện và chỗ, ít thiết bị active hơn, dễ đổi vendor hơn.
- Cái giá theo bài: với ZR, ranh giới IP và optical không còn rõ, telemetry kênh optical chạy trên thiết bị IP và tốn CPU; protection switching quang tiết kiệm port IP nhưng cần tooling ngoài để biết mạch đang được bảo vệ hay không.

## Bài học cho SWE
- Khi số site mới tăng nhanh hơn tốc độ kéo kết nối dài, dựng sẵn phần dùng chung (vòng metro, POP) rồi gắn site vào, vì phần chậm nhất không còn nằm trên critical path của từng site.
- Khi chọn giữa scale up và scale out, liệt kê failure mode và độ phụ thuộc vendor của từng cách, vì scale out thêm failure mode mới còn scale up chờ vendor.

## Liên quan
- [[do-tin-cay-va-multi-region]] · [[chi-phi-ha-tang]]
- [[meta-2016-open-r]] · [[meta-2018-backbone-zero-touch-provisioning]] · [[meta-2024-roce-ai-training]]
