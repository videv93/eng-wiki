---
type: "source"
company: "Yelp"
year: 2016
year_note: "Bài đăng 8/8/2016."
stage: "2. Tăng trưởng"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineeringblog.yelp.com/2016/08/how-we-scaled-our-ad-analytics-with-cassandra.html"
tags: "Cassandra, Partition key, Leveled compaction, Batch write, TTL"
concepts: ["key-value-store", "storage-engine", "mo-hinh-hoa-du-lieu"]
fulltext: true
---
# Đưa số liệu quảng cáo từ MySQL sang Cassandra: năm điều phải học lại (Yelp, 2016)

**[[yelp]] · 2016 · 2. Tăng trưởng · Độ khó: Trung bình** — [bài gốc](https://engineeringblog.yelp.com/2016/08/how-we-scaled-our-ad-analytics-with-cassandra.html)

> Số liệu là theo Yelp, 2016.

## Bối cảnh
Yelp có hơn 100.000 nhà quảng cáo. Mỗi đêm họ tính lượt xem, lượt click và tiền của từng chiến dịch để làm hoá đơn và báo cáo. Bảng này không cần join hay transaction, lại lớn đều, nên họ dời nó khỏi MySQL dùng chung.

## Năm điều học được
1. **Sửa cả query, không chỉ schema.** Code cũ luôn hỏi từng chiến dịch, nên partition key là `campaign_id`. Báo cáo tháng thì gọi hàng nghìn lần như vậy; mỗi lần chậm hơn MySQL một chút là cộng dồn. Với loại đọc đó, partition theo ngày mới đúng. Cassandra hợp với đọc ít partition, và thêm một bảng chép lại là chuyện thường.
2. **Thêm dòng cũng là cập nhật.** Mọi ngày của một chiến dịch nằm trong cùng một partition. Ghi thêm một ngày là sửa partition đó, và compaction mặc định để nó nằm rải khắp đĩa. Đổi sang leveled compaction thì đọc nhanh hẳn, đổi lại tốn I/O lúc ghi.
3. **Lượng ghi tăng mạnh.** Một dòng chuẩn hoá thành hàng chục dòng ở nhiều bảng. ORM họ chọn chỉ ghi từng dòng và chờ; thử với một bảng thì ổn, nhiều bảng thì job đêm quá giờ.
4. **Batch giúp được ở đây.** Batch của Cassandra vốn để bảo đảm nguyên tử, không phải để nhanh. Nhưng khi ORM ghi tuần tự, gộp dòng giảm số round trip gần mười lần và cắt nửa thời gian job.
5. **TTL khó đổi.** Họ đặt TTL một năm, rồi yêu cầu thành hai năm. TTL gắn vào từng giá trị, nên phải backfill lại từ đầu.

## Cái giá
Yelp nhận ra giới hạn của ORM quá muộn để bỏ, nên batch là cách chữa tạm; ghi bất đồng bộ qua driver mới là cách họ khuyên. Bài không nêu số node hay latency.

## Bài học cho SWE
- Khi chuyển sang kho chia theo partition key thì liệt kê cả query gộp, không chỉ query lẻ (vì vòng lặp nghìn lần đọc lẻ che mất nhu cầu thật).
- Khi dữ liệu dùng để tính tiền thì xoá bằng job riêng thay vì TTL (vì đổi thời hạn không phải ghi lại toàn bộ).

## Liên quan
- [[key-value-store]] · [[storage-engine]] · [[mo-hinh-hoa-du-lieu]]
- [[walmart-2017-scale-cassandra]] · [[discord-2017-billions-messages]]
