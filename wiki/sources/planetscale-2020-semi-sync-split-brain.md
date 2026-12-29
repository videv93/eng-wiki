---
type: "source"
company: "PlanetScale"
year: 2020
year_note: "Bài gốc 2020; bản đọc được cập nhật tháng 9/2026 cho MySQL 8.0 và 8.4."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://planetscale.com/blog/mysql-semi-sync-replication-durability-consistency-and-split-brains"
tags: "Semi-sync, MySQL, Split-brain, Durability, Quorum"
concepts: ["failover-va-replica", "consensus-va-consistency"]
fulltext: true
---
# Semi-sync giữ được dữ liệu, nhưng không ngăn được split-brain (PlanetScale, 2020)

**[[planetscale]] · 2020 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://planetscale.com/blog/mysql-semi-sync-replication-durability-consistency-and-split-brains)

> Theo PlanetScale, nhà cung cấp database. Bài phân tích từng kịch bản, không kể một incident cụ thể.

## Bối cảnh
Với async replication, primary báo thành công rồi chết thì commit cuối có thể không có ở đâu khác. Semi-sync thêm một điều kiện: chỉ báo thành công khi changelog đã nằm trên đĩa của **ít nhất N replica**.

Replica mới chỉ lưu, chưa chắc đã áp vào bảng. Vì vậy đọc từ nó vẫn có thể thấy dữ liệu cũ.

## Hai cấu hình quyết định có mất dữ liệu không
- **Timeout.** Quá hạn (mặc định 10 giây) thì primary **lặng lẽ** quay về async. Ứng dụng không thấy gì, nhưng bảo đảm đã mất. Phải alert trên biến trạng thái, hoặc đặt timeout rất lớn.
- **Điểm chờ.** `AFTER_SYNC` chờ ack rồi mới commit vào storage engine. `AFTER_COMMIT` commit trước rồi mới chờ, nên session khác có thể đọc dữ liệu mà không replica nào có.

## Kịch bản split-brain
Giả sử N = 1, có bốn replica, R1 nằm cùng data center với primary.
1. Data center mất network với bên ngoài.
2. R1 vẫn ack, nên primary tiếp tục nhận ghi từ ứng dụng ở trong.
3. Bên ngoài không thấy primary nên promote R2.
4. Giờ có hai primary, và R2 thiếu những lệnh ghi đã được báo thành công.

Gốc của vấn đề là chỉ cần **hai máy** để commit. R2, R3, R4 là đa số mà không ai hỏi ý kiến.

## Chọn số lượng và vị trí
- N bằng số máy mất cùng lúc mà bạn muốn chắc chắn sống sót. Mất từ N replica có semi-sync trở lên thì không biết được replica còn lại có đủ dữ liệu không.
- Replica cùng data center ack nhanh, nhưng dễ chết cùng primary.
- Chỉ đặt semi-sync ở data center khác thì mỗi commit trả thêm một vòng đi về. Bù lại, primary bị cô lập sẽ không commit được, nên tránh được split-brain nếu với tới mọi replica semi-sync.

## Cái giá
Mỗi lệnh ghi chờ replica nhanh nhất, và thiếu replica thì ngừng nhận ghi. Muốn chặn hẳn split-brain thì cần consensus theo đa số hoặc fencing ở layer trên MySQL.

## Bài học cho SWE
- Khi dựa vào semi-sync để không mất dữ liệu thì alert lúc nó tắt (vì MySQL tự bỏ bảo đảm này mà không báo lỗi).
- Khi đặt replica ack thì hỏi lỗi nào làm chết cả nó lẫn primary (vì ack từ máy bên cạnh không giúp gì khi mất cả data center).

## Liên quan
- [[failover-va-replica]]
- [[consensus-va-consistency]]
- [[meta-2023-mysql-raft]] (thay semi-sync bằng consensus theo đa số)
