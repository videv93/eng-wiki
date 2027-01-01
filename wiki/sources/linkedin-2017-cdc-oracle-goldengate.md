---
type: "source"
company: "LinkedIn"
year: 2017
year_note: "Ngày 22/11/2017 ghi trên trang."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://www.linkedin.com/blog/engineering/data-management/incremental-data-capture-for-oracle-databases-at-linkedin-then-"
tags: "CDC, Oracle, GoldenGate, Kafka, Brooklin"
concepts: ["cdc-va-lakehouse", "pipeline-du-lieu-va-analytics"]
fulltext: true
---
# Lấy thay đổi khỏi Oracle: từ SQL theo giờ sửa sang đọc redo log (LinkedIn, 2017)

**[[linkedin]] · 2017 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://www.linkedin.com/blog/engineering/data-management/incremental-data-capture-for-oracle-databases-at-linkedin-then-)

> Theo LinkedIn, 2017.

## Bối cảnh
Hơn bảy năm, LinkedIn đưa thay đổi từ Oracle sang HDFS bằng SQL chạy theo lịch. Mỗi bảng có cột ghi giờ sửa; job lấy các dòng sửa trong một khoảng, chồng lên khoảng trước 10 phút để khỏi sót.

Cách này có hai chỗ yếu:

- **Trễ.** Lượt cuối phải chờ qua nửa đêm mới đủ dữ liệu của ngày, và lượt đó hay làm lỡ SLA.
- **Single point of failure.** Query nặng nên phải chạy trên site dự phòng thay vì production. Chỉ có một site như vậy; nó hỏng thì cả pipeline dừng.

## Thay đổi chính
Bản mới đọc **redo log** thay vì query bảng:

1. **GoldenGate Extract** đọc redo log trên database nguồn, ghi ra trail file.
2. **Pump** chuyển trail file sang máy đích, để network chậm không kéo chậm Extract.
3. **Big Data adapter** đọc trail file và đẩy vào Kafka. Bảng nhiều thay đổi thì chia song song theo hash của key.
4. **Brooklin** và các consumer khác đọc từ Kafka.

Hai phần tự viết đi kèm: một bộ kiểm liên tục so dữ liệu giữa các data center, và một framework đưa thay đổi schema sang Kafka gần như cùng lúc với lần release Oracle.

## Vì sao
Đọc log nhẹ hơn query nhiều, nên chạy được ngay trên database production đang phục vụ. Production có ở nhiều data center, nên pipeline cũng chạy được ở nhiều nơi. Bỏ được site dự phòng khỏi đường đi là hết chỗ hỏng chung.

## Cái giá
GoldenGate và adapter là phần mềm Oracle có bản quyền. SQL thì dễ bỏ cột nhạy cảm và rẻ: theo LinkedIn, nơi chỉ có vài GB thay đổi mỗi ngày và không gấp thì bản cũ vẫn hợp. Lúc viết, bản mới chỉ chạy cho các database quan trọng.

## Bài học cho SWE
- Khi job lấy dữ liệu quá nặng để chạy trên production thì xét đọc log (vì đọc log nhẹ, nên chạy được ở mọi nơi có database).
- Khi dữ liệu mỗi ngày còn nhỏ và không cần gấp thì giữ cách query theo giờ sửa (vì nó đơn giản và rẻ).

## Liên quan
- [[cdc-va-lakehouse]] · [[pipeline-du-lieu-va-analytics]]
- [[linkedin-2013-databus]] · [[linkedin-2019-brooklin]] (nơi nhận dữ liệu này)
