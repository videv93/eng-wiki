---
type: "source"
company: "Meta"
year: 2024
year_note: "Ngày đăng 2024-08-27 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 67)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2024/08/27/security/privacy-aware-infrastructure-purpose-limitation-meta/"
tags: "Privacy Aware Infrastructure, Policy Zones, Purpose limitation, Information flow control, Data lineage, Data annotation, Policy Zone Manager, HHVM, Presto, Spark"
concepts: ["ma-hoa-dau-cuoi-va-quyen-rieng-tu", "xac-thuc-va-phan-quyen"]
fulltext: true
---
# How Meta enforces purpose limitation via Privacy Aware Infrastructure at scale (2024)

**[[meta]] · 2024 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2024/08/27/security/privacy-aware-infrastructure-purpose-limitation-meta/)

> Số liệu là theo Meta, năm 2024.

## Bối cảnh
- Purpose limitation nghĩa là dữ liệu chỉ được xử lý cho mục đích đã nêu. Cách thường làm là point checking: câu `if` trong code hoặc ACL trên dataset. Cách này phải audit code liên tục, và ACL buộc tách vật lý dữ liệu thành asset riêng cho mỗi mục đích.
- Meta có hàng triệu data asset, và yêu cầu mới thường trải qua hàng chục system. Khi đọc từ source rồi ghi vào sink, point checking phải điều phối việc lan quyền từ source sang sink, nên không scale. Thêm data lineage (static analysis, log, xử lý sau query) giúp tìm quan hệ source–sink, nhưng vẫn phải audit từng asset và chỉ phát hiện sau một khoảng thời gian, không real time.

## Thay đổi chính
Meta chọn mô hình information flow control (IFC) và dựng **Policy Zones**, rồi mở rộng thành Privacy Aware Infrastructure (PAI), tích hợp vào HHVM, Presto, Spark cùng các system khác. Luồng áp một yêu cầu mới:
1. **Requirement owner** tìm asset nguồn từ các entry point (request parameter, database, event log), có ML classifier hỗ trợ, và gắn annotation (ví dụ một label) ở mức table, column, row hoặc thấp hơn.
2. **Policy Zone Manager (PZM)** dùng data lineage để tìm mọi luồng xuống downstream cùng lúc.
3. **Runtime** của system tạo zone quanh request, function (gồm mọi hàm nó gọi) hoặc job SQL, rồi kiểm từng luồng dữ liệu theo flow rule của annotation và báo vi phạm ở logging mode.
4. **Owner** xử lý từng vi phạm: gắn annotation cho sink (luồng hợp lệ), chặn truy cập và thực thi (luồng sai mục đích), hoặc đánh dấu reclassified (dữ liệu không thực sự đi sang sink).
5. **Enforcement mode** bật lên: luồng còn vi phạm bị từ chối, kể cả code mới viết sau đó; verifier của PZM kiểm annotation và cấu hình. System chưa tích hợp vẫn dùng point checking.

## Vì sao
- Kiểm luồng ngay lúc code chạy chặn được luồng sai trước khi xảy ra, thay cho audit thủ công ở điểm truy cập.
- Quyết định ở mức request, function call hay phần tử dữ liệu cho phép tách dữ liệu về mặt logic với compute thấp, nên code dùng chung vẫn dùng lại được mà không phải tách vật lý.
- Một asset có thể chịu nhiều yêu cầu cùng lúc và yêu cầu đổi theo thời gian; IFC kiểm được nhiều yêu cầu trên cùng luồng, còn point checking khó quản luồng downstream.
- Cái giá theo bài: cần đầu tư lớn hơn dự tính. Mất nhiều năm để tích hợp, API annotation ban đầu quá phức tạp, và chi phí kiểm luồng quá cao với system throughput cao cho tới khi đơn giản hoá policy lattice và đưa propagation vào ngôn ngữ (nhanh gấp 10 lần).

## Bài học cho SWE
- Khi kiểm soát quyền phải đi theo dữ liệu qua nhiều system, gắn label vào dữ liệu và kiểm ở runtime thay vì đặt `if` ở từng điểm đọc, vì point check không theo được dữ liệu xuống downstream.
- Khi đưa một cơ chế chặn mới vào system đang chạy, bắt đầu ở logging mode để thấy và sửa vi phạm, rồi mới bật enforcement, vì enforcement từ chối mọi luồng còn vi phạm, kể cả luồng hợp lệ chưa kịp gắn annotation.
- Khi một annotation phải mô tả nhiều yêu cầu, tách annotation dữ liệu khỏi flow rule của từng yêu cầu, vì API nguyên khối gây xung đột khó gỡ khi dữ liệu của nhiều yêu cầu trộn vào nhau.
- Khi nền tảng cần hàng trăm team áp dụng, làm trọn một use case end-to-end trước và xây tooling sớm, vì thiết kế trừu tượng chưa qua use case thật khó áp và annotate tay tốn công dọn sau này.

## Liên quan
- [[ma-hoa-dau-cuoi-va-quyen-rieng-tu]] · [[xac-thuc-va-phan-quyen]]
- [[meta-2021-enforcing-encryption]] · [[meta-2022-tulip]]
