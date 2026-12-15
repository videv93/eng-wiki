---
type: "source"
company: "Meta"
year: 2025
year_note: "Ngày đăng 2025-10-23 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 81, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "5. Bảo mật & quyền riêng tư"
url: "https://engineering.fb.com/2025/10/23/security/scaling-privacy-infrastructure-for-genai-product-innovation/"
tags: "Privacy Aware Infrastructure, Data lineage, Policy Zones, PrivacyLib, GenAI, Purpose limitation, AI glasses"
concepts: ["ma-hoa-dau-cuoi-va-quyen-rieng-tu", "xac-thuc-va-phan-quyen"]
fulltext: true
---
# Scaling Privacy Infrastructure for GenAI Product Innovation (Meta, 2025)

**[[meta]] · 2025 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2025/10/23/security/scaling-privacy-infrastructure-for-genai-product-innovation/)

> Theo Meta, 2025. Bài lấy AI glasses làm ví dụ; không có số đo hiệu năng.

## Bối cảnh
GenAI đưa vào dữ liệu kiểu mới với khối lượng lớn, yêu cầu privacy đổi theo công nghệ và chu kỳ phát triển feature ngắn lại (2025). AI glasses là ví dụ của bài: cảm biến chạy liên tục, xử lý real-time vừa trên device vừa trên cloud, rồi phản hồi về user. Bài nêu ba thách thức: dữ liệu tăng nhanh và khó quan sát, yêu cầu đổi liên tục, infrastructure phải enforce privacy tự động ở tốc độ phát triển mới.

## Thay đổi chính
Meta mở rộng Privacy Aware Infrastructure (PAI) cho GenAI, vẫn theo vòng Understand → Discover → Enforce → Demonstrate. Bài đào vào bước Discover, tức data lineage xuyên stack cho dữ liệu tương tác của glasses:
1. Web: privacy probes bắt luồng dữ liệu từ lúc vào web server và giữa các component.
2. Web → logger → warehouse: lineage đi theo logger ghi vào table; batch downstream thì parse logger config, SQL query và processing log.
3. Web ↔ inference: lấy tín hiệu ở ranh giới service/RPC (checkpoint nào được gọi, input, response trả về app).
4. Warehouse → training: nối table với training job và checkpoint sinh ra; đây là chỗ enforce và chứng minh purpose được phép.

Để lineage phủ đủ, Meta ghi mọi read cùng correlation key với write tương ứng (cả SQL lẫn non-SQL, kể cả I/O phân tán), và dùng PrivacyLib, một library chung khởi tạo và truyền privacy policy, trừu tượng hoá read, write, remote call. Library được tích hợp vào mọi data system liên quan, bằng nhiều ngôn ngữ.

## Vì sao
Lineage cho biết hệ thống nào đụng tới dữ liệu và hệ thống nào không, nên enforce được tại ranh giới và chứng minh được việc tuân thủ. Từ lineage, Meta đặt Policy Zones quanh dữ liệu tương tác; training job chỉ khởi động khi mọi asset huấn luyện được phép dùng cho purpose đó, không thì remediate; verifier theo dõi các cạnh để job mới hoặc job đổi bị bắt sớm trong lúc phát triển feature. Lineage phải chạy trên hàng triệu asset dữ liệu và code, hàng trăm platform (2025).

## Cái giá
Bài không nêu latency hay chi phí của probes và logging, tỉ lệ coverage của lineage, hay failure mode khi lineage thiếu một cạnh.

## Bài học cho SWE
- Khi dữ liệu đi qua nhiều stack (web, logger, warehouse, inference, training) thì dựng lineage ở mỗi ranh giới giữa các stack (vì chỉ khi biết hệ nào chạm vào dữ liệu mới đặt được zone và chặn được ở boundary).
- Khi sản phẩm đổi nhanh thì gắn kiểm tra vào lúc phát triển feature, không đợi audit thủ công (vì audit lệch pha khi hệ thống đổi).

## Liên quan
- [[ma-hoa-dau-cuoi-va-quyen-rieng-tu]] · [[xac-thuc-va-phan-quyen]]
- [[meta-2024-privacy-aware-infrastructure]] · [[meta-2026-privacylib]]
