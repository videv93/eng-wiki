---
type: "source"
company: "Airbnb"
year: 2018
year_note: "Bài không ghi ngày trong thân bài; năm lấy theo danh sách nguồn."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://medium.com/airbnb-engineering/capturing-data-evolution-in-a-service-oriented-architecture-72f7c643ee6f"
tags: "CDC, SpinalTap, Kafka, Apache Helix, Epoch fencing"
concepts: ["cdc-va-lakehouse", "event-driven-va-message-queue", "cache-va-invalidation"]
fulltext: true
---
# SpinalTap: báo cho mọi service biết dữ liệu vừa đổi, không mất và đúng thứ tự (Airbnb, 2018)

**[[airbnb]] · 2018 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://medium.com/airbnb-engineering/capturing-data-evolution-in-a-service-oriented-architecture-72f7c643ee6f)

> Theo Airbnb.

## Bối cảnh
Một đơn đặt phòng kéo theo nhiều việc ở nhiều service: chặn lịch, tính lại giá, báo cho chủ nhà. Airbnb cần báo thay đổi đi trong dưới một giây, **không mất** cái nào, vì có cả pipeline kiểm toán kế toán dùng nó.

Bốn cách được xét:

| Cách | Vấn đề |
|---|---|
| Hỏi database định kỳ | Đụng vào database đang phục vụ |
| Trigger trong database | Cũng vậy |
| Service ghi xong thì tự phát event | Không giữ được thứ tự commit và ranh giới transaction |
| **Đọc changelog của database** | Được chọn: không đụng request, replay được từ một thời điểm |

## Thay đổi chính
1. **Source** đọc changelog (như binlog của MySQL), đổi thành mutation gồm giá trị trước và sau.
2. **Buffer** trong bộ nhớ giữ mutation, để lúc gửi chậm không chặn việc đọc. Nguồn hay tăng đột ngột thì chia cho nhiều buffer mà vẫn giữ thứ tự.
3. **Destination** ghi vào Kafka và nhớ mutation cuối đã gửi xong.
4. **Pipe** lưu vị trí định kỳ; chết thì chạy lại từ vị trí đó.

Mỗi source có một leader và vài standby, do Apache Helix chia.

## Hai leader cùng lúc
Khi network bị chia cắt, hai node có thể cùng nghĩ mình là leader. Mỗi lần đổi leader, một số **epoch** tăng lên và được gắn vào mọi mutation. Client bỏ qua mutation có epoch nhỏ hơn số lớn nhất đã thấy.

## Kiểm tra khi đang chạy
Không chỉ tin vào thiết kế, họ cho một bộ kiểm chạy liên tục trên production. Nó ghi mutation nhận được ra đĩa, so với từng file binlog gốc. Lệch thì tự đưa source về checkpoint trước, và không đi tiếp cho tới khi sửa xong.

## Cái giá
- Chỉ hứa at-least-once, nên consumer có thể nhận trùng. Thứ tự chỉ giữ trong từng dòng.
- Đọc thẳng thay đổi của bảng thì **lộ schema** cho service khác. Airbnb thêm một thư viện để service chủ đổi mutation thành event của domain rồi mới phát ra Kafka.

## Bài học cho SWE
- Khi service khác cần biết dữ liệu đổi thì phát event của domain, đừng phát dòng của bảng (vì schema lộ ra là coupling).
- Khi một leader cũ còn có thể ghi thì gắn epoch vào từng message (vì bên nhận tự lọc được).

## Liên quan
- [[cdc-va-lakehouse]] · [[event-driven-va-message-queue]] · [[cache-va-invalidation]]
- [[netflix-2019-dblog-cdc]] (DBLog nêu hạn chế của SpinalTap) · [[linkedin-2013-databus]]
