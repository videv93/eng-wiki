---
type: "source"
company: "Coinbase"
year: 2026
year_note: "Bài đăng 2026-06-01; incident ngày 2026-05-07."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki   # sheet "Roadmap đọc" không có stage/difficulty
roadmap: "3. Vận hành & độ tin cậy"
url: "https://www.coinbase.com/blog/a-postmortem-of-our-may-7-2026-outage"
tags: "Postmortem, AZ outage, Raft, Kafka, Placement group"
concepts: ["su-co-va-postmortem", "do-tin-cay-va-multi-region", "event-driven-va-message-queue"]
fulltext: false
read_via: browser   # crawler bị chặn; đọc qua trình duyệt ngày 2026-10-17
---
# A postmortem of our May 7, 2026 outage

**[[coinbase]] · 2026 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://www.coinbase.com/blog/a-postmortem-of-our-may-7-2026-outage)

## Bối cảnh
- **Tối 7/5/2026 (19:20 ET):** nhiều máy làm lạnh hỏng cùng lúc trong một data hall của AWS us-east-1 (AZ `use1-az4`). Rack tự tắt vì nhiệt, kéo theo EC2 và EBS trong toà nhà đó. Nhiều công ty khác cũng bị ảnh hưởng.
- Theo Coinbase, đây đúng là loại lỗi mà nguyên tắc "mất trọn một AZ vẫn phải chạy" sinh ra để chịu.
- **Hậu quả:** giao dịch, nạp, rút gián đoạn **khoảng 8 giờ**, mất thêm **khoảng 12 giờ** mới hồi phục hoàn toàn.
  - 19:48 gần như toàn bộ giao dịch dừng;
  - matching engine mở lại ở chế độ chỉ-huỷ-lệnh lúc 2:25, giao dịch đầy đủ lúc 3:49 ngày 8/5;
  - app và web hồi phục hoàn toàn 9:53; backlog event stream hết lúc 14:00.

## Vì sao khôi phục lâu (theo Coinbase)
Hai kiểu lỗi, mỗi cái đều tự khôi phục được, nhưng **cộng dồn** thì kéo dài.
1. **Matching engine dồn vào một toà nhà.** Cluster Raft 5 node chạy trong một **Cluster Placement Group**, chọn có chủ đích: theo Coinbase, latency và throughput của một sàn khớp lệnh không chịu được việc các node bỏ phiếu phải nói chuyện xuyên AZ. Nhưng họ **không có failover tự động sang AZ khác**.
   - 21:29 AWS tắt EC2 trong placement group: 3/5 node chết, **mất quorum**.
   - Khôi phục cần **sửa code khẩn trong incident** (bỏ giả định lúc khởi động rằng cả 5 node đều phân giải được), dựng node group mới ngoài placement group, ghép lại quorum 3/5. Có quorum lúc 0:06; mở chợ theo thứ tự: chỉ-huỷ → đấu giá → giao dịch đầy đủ.
2. **Kafka managed (MSK) hỏng âm thầm.** Lẽ ra mất một AZ chỉ là giảm năng lực, nhưng **lỗi ở control plane của MSK** làm không bầu lại leader partition được. Hai cluster kẹt ở trạng thái "healing", producer không ghi được.
   - Dây chuyền: fee service tắc → báo giá tắc. Khách thấy "giao dịch và báo giá hỏng" chứ không thấy "Kafka hỏng". Ledger, thanh toán, data pipeline cũng dính.
   - Một cluster chỉ cấu hình 2 AZ làm tăng phạm vi ảnh hưởng, dù lỗi MSK tác động như nhau lên cluster 2 và 3 AZ.
   - Cùng kỹ sư AWS, họ **dời partition bằng tay** lúc 3:00; topic ưu tiên 0 và 1 hồi phục lúc 9:30.

## Cam kết sau incident
- Matching engine có **warm standby xuyên AZ**; **diễn tập failover trên production** định kỳ (sàn lớn nhất trong cửa sổ bảo trì, còn lại trên sandbox).
- Kafka: tìm gốc lỗi cùng AWS; tool, runbook, test cho các kiểu lỗi đã gặp và cho những điều khiển Kafka mà MSK không cho; chuyển cluster 2 AZ sang 3 AZ.
- Theo Coinbase: "tiêu chuẩn của chúng tôi không phụ thuộc AWS có incident hay không".

## Bài học cho SWE
- **Tối ưu latency bằng co-location** (placement group, một toà nhà) là đánh đổi trực tiếp với khả năng chịu mất AZ. Đã chọn vậy thì phải có failover sang chỗ khác đã được diễn tập ([[do-tin-cay-va-multi-region]]).
- **Giả định lúc khởi động** ("mọi node đều tồn tại") là kiểu giới hạn ẩn chỉ lộ khi khôi phục.
- **Dịch vụ managed cũng có control plane hỏng được:** "managed" không có nghĩa là tự chữa lành. Cần runbook cho cả lỗi của nhà cung cấp.
- Thêm một ví dụ cho mẫu "nhiều lỗi nhỏ, mỗi cái tự khôi phục được, nhưng cộng dồn thành incident dài" ([[su-co-va-postmortem]]).

## Liên quan
- [[su-co-va-postmortem]]
- [[do-tin-cay-va-multi-region]]
- [[event-driven-va-message-queue]]
- Cùng công ty: [[coinbase-2026-postmortem-thang-7]]
