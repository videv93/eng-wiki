---
type: "source"
company: "Grab"
year: 2025
year_note: "Ngày đăng 2025-10-06 (trên trang)."
stage: "2. Tăng trưởng"
difficulty: "Dễ"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.grab.com/highly-concurrent-in-memory-counter-in-go-lang"
tags: "Go, sync.Map, Compare-and-swap, Write batching, Benchmark"
concepts: ["counter-va-aggregation-gan-dung", "batching-va-round-trip"]
fulltext: true
---
# Grab đếm trong RAM trước để khỏi đổi database (Grab, 2025)

**[[grab]] · 2025 · 2. Tăng trưởng · Độ khó: Dễ** — [bài gốc](https://engineering.grab.com/highly-concurrent-in-memory-counter-in-go-lang)

> Theo Grab, 2025. Mức nhanh hơn ba lần là benchmark trên một máy Apple M4.

## Bối cảnh
Grab đếm số lần dùng của mỗi chiến dịch marketing để hiện lên dashboard. Mỗi lần dùng là một lệnh ghi, và một đợt traffic lớn làm CPU của database chính lên cao tới mức gọi on-call. Phương án đầu tiên là chuyển sang NoSQL. Nhưng con số này **không cần chính xác tuyệt đối**, nên có cách rẻ hơn.

## Thay đổi chính
Cộng trong RAM của ứng dụng, định kỳ ghi một lần xuống database.

Map của Go không an toàn khi nhiều goroutine cùng ghi. Hai cách bảo vệ:
- **Một mutex cho cả map:** đơn giản, nhưng cập nhật hai chiến dịch khác nhau cũng phải chờ nhau, và lúc ghi xuống database thì mọi lượt cộng đứng lại.
- **`sync.Map`:** thử thay giá trị cũ bằng giá trị mới bằng compare-and-swap, thua thì retry. Lúc ghi xuống, mỗi key được lấy ra và xoá trong một thao tác.

## Vì sao sync.Map hợp ở đây
Nó nhanh khi tập key gần như cố định. Grab có vài nghìn chiến dịch được cập nhật liên tục, nên khoảng 99% lượt đi vào fast path không cần lock. Với 2.000 key, mỗi thao tác mất 53 ns thay vì 159 ns.

## Kết quả
- Lệnh cập nhật giảm từ 140 xuống 45 QPS.
- CPU của database chính từ 35% còn 18%, của replica từ 19% còn 12%.

## Cái giá
- Ứng dụng chết là **mất phần chưa ghi**. Ở production Grab còn ghi thưa hơn, chấp nhận mất nhiều hơn để database nhẹ hơn.
- `sync.Map` cấp phát bộ nhớ ở mỗi thao tác, và sẽ chậm đi nếu key được thêm hoặc xoá thường xuyên.

## Bài học cho SWE
- Khi database quá tải vì ghi thì hỏi con số cần đúng tới đâu trước khi đổi database (vì gộp lệnh ghi rẻ hơn migrate nhiều).
- Khi chọn cấu trúc concurrent thì benchmark với đúng kiểu truy cập của mình (vì `sync.Map` chỉ thắng khi key ổn định).

## Liên quan
- [[counter-va-aggregation-gan-dung]] · [[batching-va-round-trip]]
- [[grab-2026-counter-storage]] (counter chống gian lận, đổi database thật) · [[netflix-2024-distributed-counter]]
