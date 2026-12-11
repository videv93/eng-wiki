---
type: "source"
company: "Meta"
year: 2024
year_note: "Ngày đăng 2024-11-12 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 79, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "5. Bảo mật & quyền riêng tư"
url: "https://engineering.fb.com/2024/11/12/security/how-meta-built-large-scale-cryptographic-monitoring/"
tags: "FBCrypto, Cryptographic monitoring, Scribe, Scuba, Hive, Buffered logger, Key rotation, Post-quantum, Aggregation"
concepts: ["bao-mat-ha-tang-va-secret", "observability-va-monitoring"]
fulltext: true
---
# Cryptographic monitoring quy mô lớn trong FBCrypto (2024)

**[[meta]] · 2024 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2024/11/12/security/how-meta-built-large-scale-cryptographic-monitoring/)

> Theo Meta, 2024. Bài không nêu số sự kiện mỗi giây hay mức tiết kiệm cụ thể, chỉ nói "phần lớn volume" và "negligible impact".

## Bối cảnh
FBCrypto là thư viện mật mã có quản lý của Meta, dùng bởi đa số service hạ tầng lõi. Nhìn được client dùng nó thế nào giúp phát hiện và revert bug trước khi tới service production, biết thành phần nào nằm trên hot path hoặc kém ổn định, phát hiện key bị dùng quá mức để rotate sớm (một symmetric key chỉ bảo vệ được lượng dữ liệu có hạn), lập inventory call site dùng thuật toán yếu cần migrate, và ưu tiên use case dễ bị tấn công trong thế giới post-quantum. FBCrypto nằm trên nhiều code path lưu lượng cao nên log kiểu thông thường dễ làm quá tải logging infrastructure hoặc làm performance tụt (2024).

## Thay đổi chính
Thay vì gọi Scribe cho từng thao tác (tốn write throughput và storage) và cũng không sampling, FBCrypto dùng "buffering and flushing" ngay trên client host:
1. Mỗi thao tác (`encrypt()`...) chạy bình thường rồi ghi vào buffered logger dùng chung của mọi thread, giữ một count cho từng event duy nhất (tên key, method, thuật toán...). Giao diện FBCrypto không đổi nên client không biết.
2. Buffer dùng `folly::ConcurrentHashMap`, tốt cho nhiều thread ghi.
3. Một background thread định kỳ gọi Scribe để export log kèm count rồi xoá map; dữ liệu đi tiếp vào Scuba (ngắn hạn) và Hive (dài hạn).

Hai tối ưu thêm:
- **Randomized flush:** job restart hàng loạt máy cùng lúc làm log flush cùng lúc, tạo write spike; mỗi host chờ một delay ngẫu nhiên trước lần flush đầu để trải đều.
- **Derived crypto:** keyset con sinh từ keyset cha bằng KDF; thay vì một dòng cho mỗi keyset con, log gộp dưới tên key cha, trong trường hợp xấu nhất là bộ đếm bi quan cho key con nên vẫn phát hiện được overuse, và cắt phần lớn volume.

## Vì sao
Aggregation chuyển chi phí từ "mỗi thao tác một log" sang "mỗi event duy nhất mỗi chu kỳ một log", nên không cần sampling mà vẫn có số cuộc gọi chính xác. Scribe và FBCrypto dùng rộng khắp nên triển khai một lần cho cả công ty và không phải bắt client chuyển API.

## Tác dụng
Dữ liệu dùng để cảnh báo sớm các cách dùng mật mã rủi ro, giám sát migration (success rate hoặc call volume tụt bất thường báo hiệu bug ở code path mới, nhiều detector xây trên dataset này), và xem phiên bản thư viện đang chạy trên fleet để theo dõi rollout.

## Cái giá
Thỉnh thoảng tải Scribe tăng ngoài dự kiến (đã từng đánh giá thấp lượng dùng mật mã) và tải Scuba tăng vì nó tối ưu cho dữ liệu real-time; dữ liệu dài hạn nằm ở Hive. Flush khi shutdown gặp nhiều tình huống rắc rối do `folly::Singleton` và truy cập Scribe lúc đang tắt.

## Bài học cho SWE
- Khi thư viện ở hot path cần telemetry không sampling thì aggregate bằng counter trong process rồi flush định kỳ (vì volume log theo số event duy nhất, không theo số lời gọi).
- Khi hàng loạt host khởi động cùng lúc thì thêm delay ngẫu nhiên cho lần flush đầu (vì tránh write spike lên logging platform).

## Liên quan
- [[bao-mat-ha-tang-va-secret]] · [[observability-va-monitoring]]
- [[meta-2024-post-quantum-readiness-tls-pqr-meta]] · [[meta-2019-scribe]]
