---
type: "source"
company: "Zalando"
year: 2026
year_note: "Ngày trên trang: 2026-03-04. Bài nói về Flink 1.20."
stage: "4. Điều chỉnh"
difficulty: "Khó"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://engineering.zalando.com/posts/2026/03/why-we-ditched-flink-table-api-joins-cutting-state.html"
tags: "Flink, Table API, DataStream, RocksDB, Savepoint, State amplification"
concepts: ["stream-processing", "chi-phi-ha-tang"]
fulltext: true
---
# Thay chuỗi join của Flink SQL bằng một operator, state còn một phần tư (Zalando, 2026)

**[[zalando]] · 2026 · 4. Điều chỉnh · Độ khó: Khó** — [bài gốc](https://engineering.zalando.com/posts/2026/03/why-we-ditched-flink-table-api-joins-cutting-state.html)

> Số liệu là theo Zalando, 2026.

## Bối cảnh
Một pipeline ghép bốn luồng theo SKU (giá và tồn kho, điểm sắp xếp, quảng cáo, thông tin sản phẩm) cho trang tìm kiếm của Zalando. Bản đầu viết bằng Table API, chỉ vài dòng SQL.

## Vì sao state phình
Trong Flink 1.20, mỗi phép join là một operator độc lập và giữ bản sao riêng của cả hai phía. Nối chuỗi thì dữ liệu bị nhân lên: join thứ hai không thấy state của join thứ nhất, nên phải lưu lại kết quả ghép; join thứ ba lưu lại lần nữa. Tổng cộng 235–245 GB cho mỗi ứng dụng.

## Hệ quả
1. Mỗi giờ một snapshot, CPU lên 100% trong gần 12 phút.
2. Không còn CPU để xử lý, lag tăng.
3. Ứng dụng khởi động lại và phải nạp state từ S3, có khi trễ hơn SLA 1 giờ.
4. Vừa hồi thì đã tới snapshot tiếp theo.

Scale cũng cần khởi động lại, mất 11–20 phút. Team tránh việc đó bằng cách luôn chạy dư 10–20%.

## Cách sửa
Gộp mọi luồng thành **một** luồng event theo SKU, rồi xử lý bằng một `KeyedProcessFunction` tự viết. Mỗi SKU chỉ có một object trong state. Event tới thì sửa đúng field của nó; event cũ hơn, hoặc không đổi gì, thì bỏ luôn, khỏi ghi. Code còn ngắn hơn bản SQL, vì bản SQL phải thêm nhiều phép xếp hạng để chọn bản ghi mới nhất.

## Kết quả
| | Table API | DataStream |
|---|---|---|
| State | 235 GB | 56 GB |
| Snapshot | 11 phút | 2,5 phút |
| CPU | đỉnh 100% | khoảng 30% |
| Khởi động lại | 12–20 phút | 4–5 phút |

Chi phí AWS chỉ giảm **13%**. Flink managed tính tiền theo CPU và RAM, không theo state; phần tiết kiệm chủ yếu là mức chạy dư không còn cần.

## Cái giá
Team tự quản state và tự lo đúng sai. State không có TTL, vì cần giá trị cuối của mọi SKU. Flink 2.1 đã có operator multi-join cùng ý tưởng, nhưng còn thử nghiệm và AWS chưa hỗ trợ.

## Bài học cho SWE
- Khi nối nhiều join cùng key trong một engine stream thì xem mỗi join giữ gì (vì state có thể bị nhân theo số join, dù SQL trông vô hại).
- Khi tối ưu để giảm tiền thì xem hoá đơn tính theo gì trước (vì giảm 75% state ở đây chỉ bớt 13% chi phí).

## Liên quan
- [[stream-processing]] · [[chi-phi-ha-tang]]
- [[zalando-2026-chuyen-sang-flink]] (team quảng cáo cũng tự viết join) · [[uber-2026-feature-consistency-ml]] (state của stream join phình)
