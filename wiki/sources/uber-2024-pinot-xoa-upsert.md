---
type: "source"
company: "Uber"
year: 2024
year_note: "Năm theo queue; bản Wayback sớm nhất 2024-11-05."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "4. Dữ liệu & ML"
url: "https://www.uber.com/us/en/blog/enabling-infinite-retention-for-upsert-tables/"
tags: "Apache Pinot, Upsert, Tombstone, Compaction, OOM, OLAP"
concepts: ["data-retention-va-xoa-du-lieu", "chi-phi-ha-tang", "olap-va-query-engine"]
fulltext: true
---
# Xoá thật trong bảng upsert của Pinot để giữ dữ liệu vô hạn (Uber, 2024)

**[[uber]] · 2024 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://www.uber.com/us/en/blog/enabling-infinite-retention-for-upsert-tables/)

> Theo Uber, 2024.

## Bối cảnh
Bảng upsert của Apache Pinot giữ trong RAM một map từ mọi primary key tới vị trí bản ghi mới nhất. Vì vậy RAM đầy trước đĩa: khoảng 80% RAM so với 10% đĩa trên host chuẩn của Uber.

Tính năng xoá ban đầu chỉ là soft delete: query bỏ qua bản ghi, còn key vẫn nằm trong map. Một ca dùng xoá 600 triệu key mỗi ngày, tức phải thêm **bốn host mỗi ngày** chỉ để nhớ những thứ đã xoá.

## Thay đổi chính
Một key bị xoá đi qua ba chặng:
1. Pinot ghi trong bitmap rằng key đã bị xoá; query không thấy nữa.
2. Hết một khoảng TTL, Pinot bỏ key khỏi map trong RAM và đánh dấu dòng là không hợp lệ.
3. Task compaction chọn segment có nhiều dòng không hợp lệ nhất và ghi lại, bỏ hẳn các dòng đó khỏi đĩa.

Compaction đưa một bảng từ khoảng 8 TiB xuống 850 GiB. Hơn 20 bảng giờ giữ dữ liệu vô hạn, tổng khoảng 6 tỉ key.

## Vì sao
- **Không bỏ key ngay** vì event đến trễ có thể làm bản ghi sống lại; TTL là khoảng chờ các event đó.
- **Phải dọn cả đĩa** vì khi restart, server nạp mọi key trên đĩa vào RAM trước khi lọc, gây OOM.

## Chỗ dễ sai
Compaction có thể xoá dòng "đã xoá" ở segment mới trong khi bản ghi cũ còn ở segment khác. Restart xong, bản cũ thành bản hợp lệ và **dữ liệu đã xoá hiện lại**. Uber đếm số segment còn chứa mỗi key, và chỉ bỏ tombstone khi không còn bản nào khác.

## Cái giá
Compaction để lại nhiều segment nhỏ, làm restart và query chậm hơn; việc gộp chúng còn nằm trong kế hoạch. Event trễ hơn TTL vẫn có thể đảo ngược lần xoá.

## Bài học cho SWE
- Khi hệ dùng tombstone thì chỉ bỏ tombstone sau khi mọi bản cũ đã mất (vì thứ tự ngược lại làm dữ liệu sống lại).
- Khi thêm tính năng xoá thì đếm chi phí nhớ những thứ đã xoá (vì soft delete không giải phóng gì).

## Liên quan
- [[olap-va-query-engine]]
- [[data-retention-va-xoa-du-lieu]] · [[chi-phi-ha-tang]]
- [[discord-2017-billions-messages]] (tombstone sống bao lâu)
