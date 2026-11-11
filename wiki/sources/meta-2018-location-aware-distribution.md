---
type: "source"
company: "Meta"
year: 2018
year_note: "Ngày đăng 2018-07-19 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 64)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.fb.com/2018/07/19/data-infrastructure/location-aware-distribution-configuring-servers-at-scale/"
tags: "Location-Aware Distribution, LAD, Configerator, ZooKeeper, Config distribution, Peer-to-peer, Distribution tree, Thundering herd, Control plane, Data plane, Thrift"
concepts: ["hot-partition-va-thundering-herd", "realtime-va-fan-out"]
fulltext: true
---
# Location-Aware Distribution: Configuring servers at scale (2018)

**[[meta]] · 2018 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2018/07/19/data-infrastructure/location-aware-distribution-configuring-servers-at-scale/)

> Số liệu là "theo Facebook", năm 2018.

## Bối cảnh
- Facebook đẩy hàng nghìn thay đổi config mỗi ngày tới hàng triệu server. Configerator phân phối config qua ZooKeeper: client đặt watch trên znode, znode đổi thì ZooKeeper báo để client tải về.
- Khi fleet lên hàng triệu máy, ZooKeeper thành bottleneck vì ba lý do:
  - Ghi được xử lý tuần tự bởi một thread, xen với đọc. Một lần ghi có thể kích hàng loạt watch và hàng loạt lượt đọc, vài lần ghi như vậy làm nghẽn cả update.
  - Update một znode báo cho mọi client quan tâm cùng lúc, thành thundering herd.
  - File config tới 5 MB; với NIC 10 Gb/s một máy chỉ phục vụ khoảng 2.000 client, update có thể mất hàng chục giây mới tới hết.

## Thay đổi chính
LAD tách data store khỏi phần phân phối, gồm **proxy** trên mỗi máy và **distributor**, nói chuyện qua Thrift:
1. **Proxy** gửi subscribe tới distributor thay cho các ứng dụng trên máy.
2. **Distributor** gắn proxy vào một cây phân phối (peer-to-peer có tổ chức) bằng cách báo cho node cha.
3. **Distributor** poll data store và đẩy metadata update xuống cây; mỗi node cha chuyển cho con.
4. **Proxy** lọc metadata, chỉ xin content mình cần; node cha có sẵn thì gửi ngay, chưa có thì tải từ cha của nó.
- Cây được shard theo thư mục, mỗi shard là một cây riêng, để mỗi proxy không phải nhận toàn bộ metadata.
- Control plane (subscribe, liveness, lệnh dựng cây) tách khỏi data plane (metadata và content giữa các peer).

## Vì sao
- Tách metadata khỏi content và chuyển dữ liệu theo cây nghĩa là không máy nào gần gốc phải gửi cho mọi client, và update chỉ đến proxy cần nó.
- Kết quả: file tối đa từ 5 MB lên 100 MB; mỗi distributor phục vụ khoảng 40.000 subscriber so với khoảng 2.500 của ZooKeeper.
- Cái giá theo bài: hệ P2P khó vận hành và debug vì không rõ node nào nằm trên đường gửi của một request, nên cần tooling, monitoring và failure injection định kỳ.

## Bài học cho SWE
- Khi một store vừa giữ dữ liệu vừa phát tán thay đổi tới rất nhiều client, tách hai việc ra và phát tán theo cây, vì gửi trực tiếp từ store sẽ dồn cả bandwidth lẫn thundering herd vào vài máy.

## Liên quan
- [[hot-partition-va-thundering-herd]] · [[realtime-va-fan-out]]
- [[meta-2010-outage-config-error]] · [[meta-2019-twine]]
