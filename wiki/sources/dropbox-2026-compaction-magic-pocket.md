---
type: "source"
company: "Dropbox"
year: 2026
year_note: "Năm lấy từ danh sách nguồn; thân bài không ghi ngày."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://dropbox.tech/infrastructure/improving-storage-efficiency-in-magic-pocket-our-immutable-blob-store"
tags: "Magic Pocket, Compaction, Fragmentation, Erasure coding, Dynamic programming"
concepts: ["object-storage-va-file-system", "storage-engine", "chi-phi-ha-tang"]
fulltext: true
---
# Ba kiểu compaction sau khi một service lấp volume chưa tới 5% (Dropbox, 2026)

**[[dropbox]] · 2026 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://dropbox.tech/infrastructure/improving-storage-efficiency-in-magic-pocket-our-immutable-blob-store)

> Số liệu là theo Dropbox.

## Bối cảnh
Trong Magic Pocket, blob ghi xong không đổi và volume đóng rồi không mở lại. Mỗi ngày có hàng triệu lệnh xoá, nhưng chỗ trống chỉ lấy lại được bằng compaction: chép phần còn sống sang volume mới rồi bỏ volume cũ. Volume có cỡ cố định, nên volume còn 10% dữ liệu sống tốn chỗ gấp mười.

## Incident
Một service mới tên Live Coder ghi thẳng ra dạng erasure coding, triển khai dần qua các region. Volume nó tạo gần như rỗng, có cái **chưa tới 5%**. Chuyện này không ai thấy suốt nhiều tuần. Dấu hiệu đầu tiên là số byte vật lý trên mỗi byte sống cứ tăng, rồi mất thêm công điều tra mới ra nguyên nhân.

Compaction cũ vẫn chạy mà không đuổi kịp. Nó được thiết kế cho lúc hầu hết volume đã gần đầy.

## Ba kiểu, mỗi kiểu một khoảng
1. **L1** lấy một volume gần đầy rồi nhét thêm phần sống của vài volume khác. Mỗi lượt đọc hàng chục GiB mà trung bình thu về chưa tới một volume.
2. **L2** nhắm volume đầy dưới một nửa. Nó dùng dynamic programming để chọn nhóm vừa khít một volume mới; số volume mỗi lượt có trần và số byte được làm tròn cho nhanh.
3. **L3** nhắm volume gần rỗng nhất. Nó đổ blob còn sống vào chính Live Coder để mã hoá lại liên tục, volume nào cạn thì bỏ ngay.

Sau một tuần, phần chỗ phí ở các cell có L2 thấp hơn 30–50% so với cell chỉ có L1.

## Metadata mới là trần
Với L1 và L2, nhiều blob giữ nguyên volume nên chỉ một phần phải sửa vị trí. Với L3, gần như blob nào cũng cần bản ghi vị trí mới. Vì thế L3 chỉ nhận volume rất thưa, nơi ít blob phải chép.

Ngưỡng chọn volume trước đây chỉnh tay, nay do một vòng điều khiển đổi theo tình trạng của fleet. Cả ba kiểu đều có rate limit và chỉ chạy trong một cell, không qua data center khác.

## Cái giá
Có ba chiến lược phải giữ ranh giới rõ để không giẫm nhau, và L3 tạo thêm tải metadata. Dropbox bổ sung metric về độ đầy của volume và alert khi compaction tụt lại.

## Bài học cho SWE
- Khi một thuật toán dọn dẹp chạy tốt nhiều năm thì theo dõi giả định của nó về phân bố dữ liệu (vì một thay đổi ở write path có thể phá giả định đó mà không lỗi gì).
- Khi tối ưu compaction thì tính cả số lần ghi metadata (vì chỗ trống thu nhanh nhất có thể làm nghẽn hệ khác).

## Liên quan
- [[object-storage-va-file-system]] · [[storage-engine]] · [[chi-phi-ha-tang]]
- [[dropbox-2016-ben-trong-magic-pocket]] (volume và block) · [[linkedin-2019-ambry-compaction]] (compaction của object store khác)
