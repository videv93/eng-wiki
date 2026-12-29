---
type: "source"
company: "Uber"
year: 2024
year_note: "Năm theo queue."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://www.uber.com/us/en/blog/upgrading-m3db/"
tags: "M3DB, Time series, Shadow traffic, Quorum, Bootstrap, Upgrade"
concepts: ["time-series-storage", "migration-khong-downtime", "load-test-va-capacity"]
fulltext: true
---
# Nâng cấp M3DB sau ba năm: test kỹ mà vẫn mất dữ liệu (Uber, 2024)

**[[uber]] · 2024 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://www.uber.com/us/en/blog/upgrading-m3db/)

> Theo Uber, 2024.

## Bối cảnh
M3DB giữ metric của mọi service ở Uber và nuôi cảnh báo. Uber chạy bản cũ ba năm vì **không có quy trình kiểm chứng và rollout đáng tin**: khoảng 100 cluster, 5.500 node, một tỉ lượt ghi mỗi giây.

Ghi cần quorum 2/3, nên mỗi cluster chỉ được nâng **một node mỗi lần**.

## Cách kiểm chứng
1. **Offline:** tool benchmark tự viết tạo tải lên cluster 10 node, chạy cả lúc thêm, thay node và lúc đang nâng cấp. Dữ liệu ghi trước được đọc lại sau để kiểm tính đúng.
2. **Shadow:** một phần traffic thật được nhân bản sang cluster phụ, chạy bản cũ vài tuần làm mốc rồi mới nâng.
3. **Production:** rollout từng đợt.

Bản mới giảm khoảng 20% bộ nhớ và 14–27% thời gian bootstrap node.

## Hai lỗi chỉ lộ ở production
- **Latency ghi từ p85 trở lên tăng.** Uber đưa vài node về bản cũ, giữ số còn lại, rồi so CPU profile hai bên. Thủ phạm là một method; bản sửa được gửi lại upstream.
- **Mất dữ liệu.** Client thấy nhiều lần đọc mà chỉ một replica có dữ liệu.

## Vì sao mất dữ liệu
1. Node restart làm mất phần đang nằm trong bộ nhớ và lỡ các lượt ghi lúc nó tắt.
2. Đáng lẽ node lấy lại phần đó từ các replica khác.
3. Cấu hình mặc định ưu tiên commit log, mà Uber không dùng commit log ở production, nên node không lấy từ replica.
4. Nâng lần lượt từng node, hai trong ba replica cùng thiếu một khoảng. Chỉ replica kịp flush xuống đĩa còn đủ.

Cách sửa là cấu hình bỏ hẳn commit log khỏi bước bootstrap.

## Cái giá
Uber phải dựng cả tool benchmark lẫn đường shadow. Bài không nêu tổng thời gian rollout hay lượng dữ liệu đã mất.

## Bài học cho SWE
- Khi nâng cấp từng node một hệ có replica thì kiểm rằng node vừa lên đã lấy đủ dữ liệu trước khi sang node kế (vì quorum chỉ che được một bản thiếu).
- Khi latency tăng sau rollout thì chạy hai phiên bản cạnh nhau trong một cluster và so profile (vì tải giống nhau, khác biệt còn lại là code).
- Khi chạy phần mềm open source thì nâng đều đặn (vì khoảng cách ba năm dồn mọi rủi ro vào một lần).

## Liên quan
- [[time-series-storage]] · [[migration-khong-downtime]] · [[load-test-va-capacity]]
- [[uber-2026-m3db-subcluster]] (cùng hệ, sửa giới hạn một node mỗi lần)
