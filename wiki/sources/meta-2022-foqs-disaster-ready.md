---
type: "source"
company: "Meta"
year: 2022
year_note: "Ngày đăng 2022-01-18 (trong URL); bão Florence cuối 2018, migration xong giữa 2021. Lấy cho dòng thời gian của Meta (đợt 61)."
stage: "4. Điều chỉnh"
difficulty: "Khó"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2022/01/18/production-engineering/foqs-disaster-ready/"
tags: "FOQS, Disaster recovery, Global installation, Routing service, Shard Manager, MySQL failover, Thundering herd, Zero downtime migration"
concepts: ["do-tin-cay-va-multi-region", "migration-khong-downtime", "hot-partition-va-thundering-herd"]
fulltext: true
---
# FOQS: Making a distributed priority queue disaster-ready (2022)

**[[meta]] · 2022 · 4. Điều chỉnh · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2022/01/18/production-engineering/foqs-disaster-ready/)

> Số liệu và nhận định là "theo Meta", năm 2022 (sự kiện 2018–2021 xảy ra khi công ty còn tên Facebook).

## Bối cảnh
- FOQS ra đời năm 2018 cho nền tảng Async, dạng **regional installation**: ba region MySQL replicate semi-sync, queue node mỗi region tách biệt, client tự chọn region.
- Cách này đơn giản nhưng đẩy hết DR và load balancing sang client. Khi primary failover sang region khác, query đi xa thêm hàng trăm ms; mất hẳn network một region thì item trên các shard ở đó bị "kẹt".
- Bão Florence cuối 2018 kéo dài nhiều ngày: team phải tự tay rebalance traffic, thêm capacity và phối hợp với từng client.

## Thay đổi chính
- **Global installation, "đi theo primary":** dùng primitive toàn cầu của Shard Manager để khi shard MySQL failover sang region Y thì một queue node ở Y nhận quản lý shard đó, thường trong vài giây. Client chỉ thấy một service ID toàn cầu.
- **Routing service làm proxy:** client chỉ nêu region logic mong muốn. Enqueue distributor map region logic sang shard gần nhất, kể cả shard đã failover. Dequeue distributor giữ cache dạng heap các queue node có item sẵn sàng theo topic.
- **Incident khi chuyển Async:** cache của dequeue distributor cũ đi, gây queue delay và vi phạm SLO. Sửa bằng cách nạp cache song song (latency nạp giảm gần một nửa). Sau đó lộ ra thundering herd ở các node đầu cache và starvation ở cuối, nặng nhất khi route khác region. Sửa bằng chọn ngẫu nhiên trong nhóm node đã ưu tiên.
- **Migration không downtime** (xong giữa 2021): môi trường shadow để load test, rollout bằng config có thể tiến/lùi nhanh, retrospective cho mỗi vấn đề, dashboard trạng thái chung.

## Vì sao
- Làm tay như mùa bão 2018 không theo kịp quy mô. Sau migration, theo Meta, mất một region được phục hồi trong vài giây, tự động, client không biết, và gần như không cần người can thiệp.

## Bài học cho SWE
- Đừng đẩy DR sang client: để tầng service đi theo dữ liệu khi failover.
- Routing top-k theo ưu tiên dễ dồn tải; thêm ngẫu nhiên trong nhóm tốt nhất.

## Liên quan
- [[do-tin-cay-va-multi-region]] · [[migration-khong-downtime]] · [[hot-partition-va-thundering-herd]]
- [[meta-2021-foqs]] · [[meta-2020-shard-manager]]
