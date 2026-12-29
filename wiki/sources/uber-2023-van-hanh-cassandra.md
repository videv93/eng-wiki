---
type: "source"
company: "Uber"
year: 2023
year_note: "Năm lấy từ danh sách nguồn; thân bài không ghi ngày."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://www.uber.com/us/en/blog/how-uber-optimized-cassandra-operations-at-scale/"
tags: "Cassandra, Node replacement, Hinted handoff, Gossip, Repair"
concepts: ["key-value-store", "tu-dong-hoa-van-hanh"]
fulltext: true
---
# Vận hành hàng chục nghìn node Cassandra: ba lỗi nhỏ chặn cả automation (Uber, 2023)

**[[uber]] · 2023 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://www.uber.com/us/en/blog/how-uber-optimized-cassandra-operations-at-scale/)

> Số liệu là theo Uber, 2023.

## Bối cảnh
Từ 2016 Uber chạy Cassandra như một dịch vụ nội bộ: hàng trăm cluster từ 6 tới 450 node, tổng cộng hàng chục nghìn node, hàng chục triệu query mỗi giây.

Ở cỡ này tỉ lệ thành công 95% là quá thấp. Thay 500 node mỗi ngày thì 25 lần hỏng, tức hai kỹ sư chỉ ngồi gỡ.

## Lỗi 1: thay node bị kẹt
Node giữ *hint*, tức là ghi hộ cho peer đang tắt. Cassandra không xoá hint của peer **đã rời hẳn** cluster. Khi node rời đi, nó còn chuyển đống đó cho node kế tiếp, nên rác tích tới hàng terabyte. Rate limit lúc chuyển lại tỉ lệ nghịch với số node, nên cluster to mất nhiều ngày.

Sửa: xoá hint mồ côi, và nới rate limit khi tồn đọng nhiều.

Vẫn còn ca kẹt, vì control plane không biết decommission đang chạy hay đã lỗi. Uber thêm trạng thái đó vào JMX để control plane hỏi được và xử lý tiếp. Sau đó thay node đạt 99,99%, tự động hoàn toàn.

## Lỗi 2: lightweight transaction lỗi vài tuần một lần
1. Node mới thay node cũ được cấu hình bằng *hostname* của node cũ.
2. Vào cluster xong, Gossip vẫn tiếp tục phân giải tên đó.
3. Tới lúc DNS không còn tên, một exception làm cache của riêng node này lệch với cả cluster, và chỉ restart mới hết.

Cả team từng tin rằng tính năng này vốn không ổn định. Chỉ khi thêm metric đúng chỗ họ mới bắt được exception. Sửa cách xử lý lỗi trong Gossip xong, khoảng 12 tháng không gặp lại.

## Lỗi 3: dữ liệu đã xoá sống lại
Repair chạy không kịp thì replica từng tắt mang dữ liệu cũ về. Uber đưa scheduler của repair **vào trong Cassandra**, coi nó ngang compaction: có bảng lịch sử, tự chọn node, chia nhỏ khoảng token, retry. Thời gian repair p99 giảm từ hàng chục ngày xuống dưới 10 ngày.

## Cái giá
Uber phải giữ bản Cassandra và client đã sửa riêng, dù có đóng góp ngược lại cộng đồng.

## Bài học cho SWE
- Khi control plane điều khiển một database thì bắt database nói rõ trạng thái từng thao tác dài (vì không phân biệt được chậm với hỏng thì chỉ còn cách chờ).
- Khi lỗi lặp lại bị gán cho "tính năng này vốn thế" thì thêm metric rồi alert vào đúng điều kiện lỗi (vì nguyên nhân có thể là một node lệch với phần còn lại).

## Liên quan
- [[key-value-store]] · [[tu-dong-hoa-van-hanh]]
- [[yelp-2020-cassandra-kubernetes-operator]] · [[discord-2023-trillions-messages]]
