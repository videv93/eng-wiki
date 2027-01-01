---
type: "source"
company: "Grab"
year: 2019
year_note: "Ngày 2/1/2019 ghi trên trang."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.grab.com/big-data-real-time-presto-talariadb"
tags: "Presto, Badger, LSM tree, ORC, S3, Gossip"
concepts: ["olap-va-query-engine", "time-series-storage"]
fulltext: true
---
# TalariaDB: giữ riêng một giờ gần nhất cho Presto (Grab, 2019)

**[[grab]] · 2019 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.grab.com/big-data-real-time-presto-talariadb)

> Số liệu là theo Grab, 2019; hệ mới chạy production vài tháng.

## Bối cảnh
Grab dùng Presto query dữ liệu trên S3. Dữ liệu ở đó được một job Spark gom mỗi giờ, nên một thử nghiệm làm khách chờ lâu hơn có thể rất muộn mới lộ ra.

Họ cần query 2–3 TB mỗi giờ của đúng giờ vừa qua, trong vài giây, bằng SQL thường.

## Đường đi của một event
1. Gateway nhận event từ app hoặc backend, gắn ID, ghi vào Kafka.
2. Consumer gom event thành file ORC dạng cột, **mỗi tên event một file**, ghi lên S3 mỗi 30 giây.
3. TalariaDB nghe thông báo có file mới, tải về, cất vào Badger trên SSD, và cho hết hạn sau một giờ.
4. Song song, job Spark mỗi giờ gom file lớn cho dữ liệu cũ.
5. Presto thấy cả hai phần như các bảng, ghép được bằng một câu SQL.

## Vì sao nhanh
- TalariaDB lưu **cả lô đã chia sẵn**, không lưu từng event. Đây là cách để đạt mục tiêu một triệu event mỗi giây trên một cluster.
- Key là tên event cộng thời gian, xếp theo thứ tự. Query nhảy tới key đầu tiên rồi đọc tới hết khoảng thời gian.
- Badger tách key khỏi value: key nằm trong RAM, value đọc thẳng từ file và gửi cho Presto mà không chép lại.

Presto hỏi một node để lấy danh sách máy, rồi đọc mọi node song song. Node tìm nhau bằng Gossip.

## Kết quả
Từ lúc app gửi tới lúc query được là dưới một phút. Query một metric thường mất vài giây dù trả về vài triệu dòng.

## Cái giá
Dữ liệu **không có bản sao**. Một node chết thì phần của nó biến mất, query trả kết quả thiếu. Grab chấp nhận vì theo họ thiếu một phần vẫn hơn không có gì. Cách bớt node họ tính tới là ngừng nhận file mới rồi đợi dữ liệu trên đó hết hạn.

## Bài học cho SWE
- Khi chỉ phần mới nhất cần nhanh thì dựng kho riêng cho nó và ghép với lake ở query engine (vì người dùng vẫn chỉ thấy SQL).
- Khi dữ liệu sống rất ngắn thì cân nhắc bỏ replication (vì mất một node chỉ ảnh hưởng tới khi dữ liệu hết hạn).

## Liên quan
- [[olap-va-query-engine]]
- [[time-series-storage]]
- [[netflix-2014-presto-tren-aws]] · [[grab-2024-hudi-near-real-time]]
