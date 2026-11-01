---
type: "source"
company: "Meta"
year: 2022
year_note: "Ngày đăng 2022-05-04 (trong URL). Lấy cho dòng thời gian của Meta (đợt 61)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.fb.com/2022/05/04/data-infrastructure/delta/"
tags: "Delta, Object storage, Chain replication, Apportioned queries, Bootstrap, Disaster recovery, Control plane, Low-dependency"
concepts: ["failover-va-replica", "do-tin-cay-va-multi-region"]
fulltext: true
---
# Delta: A highly available, strongly consistent storage service using chain replication (2022)

**[[meta]] · 2022 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2022/05/04/data-infrastructure/delta/)

> Nhận định là "theo Meta", năm 2022.

## Bối cảnh
- Meta muốn thu gọn số hệ storage, nhưng các package quan trọng và artifact build/phân phối cần một chỗ riêng nằm ở đáy stack: thứ dùng để **bootstrap** lại phần còn lại của hạ tầng từ vài máy khi có thảm hoạ. Với hệ bootstrap, chỉ thêm độ phức tạp khi nó làm hệ tin cậy hơn; hiệu năng và hiệu suất lưu trữ là thứ yếu.

## Thay đổi chính
- **Delta** là object storage chỉ có put, get, delete, list, ít dependency nhất có thể. Nó không phải storage đa dụng, không phải filesystem, không tối ưu dung lượng hay latency.
- **Chain replication:** mỗi bucket gồm nhiều chain (thường từ bốn server), mỗi chain là một shard logic, server rải qua các failure domain (điện, network). Consistent hash tên object chọn chain. Ghi vào head, chuyền dọc chain, tail trả lời khi mọi host đã ghi bền. Đọc ở tail nên strong consistency.
- **So với quorum:** tốn dung lượng hơn (mỗi host giữ bản đầy đủ) và write latency cao hơn, nhưng chain n node chịu được tới n − 2 node hỏng, head luôn là leader nên không cần leader election; phần đồng thuận chỉ còn là bucket config map chain với host.
- **Phát hiện lỗi:** host cạnh nhau trong chain phát hiện bằng heartbeat hoặc lỗi chuyển tiếp. Cần hai phiếu nghi ngờ mới loại một host, để hai host không loại lẫn nhau. Host quay lại luôn vào cuối chain, nhận ghi ngay nhưng chuyển read lên upstream tới khi sync xong.
- **Cải tiến:**
  - *apportioned queries*: mọi node đọc được, hỏi tail phiên bản đã commit rồi trả bản sạch, nên read throughput tăng theo chiều dài chain;
  - control plane tự sửa chain: giữ phân bố failure domain, ưu tiên trả host cũ về (sync ít hơn), thêm standby khi chain thiếu hơn 50% host;
  - replicate toàn cầu: sync tới vài region, async tới phần còn lại, backfill region bị partition;
  - backup liên tục sang cold storage và khôi phục được.

## Vì sao
- Chain replication đơn giản mà vẫn có fault tolerance và consistency tương đương quorum. Với hệ phải sống sót khi mọi thứ khác hỏng, đơn giản quan trọng hơn hiệu suất.

## Bài học cho SWE
- Hệ ở đáy stack (bootstrap, DR) nên có ít dependency và ít tính năng, chấp nhận tốn tài nguyên.
- Ngưỡng loại node cần ít nhất hai phiếu để tránh hai node "tố" nhau; tự động hoá việc sửa thì đặt ngưỡng nhạy hơn được.

## Liên quan
- [[failover-va-replica]] · [[do-tin-cay-va-multi-region]]
- [[meta-2015-cold-storage]] · [[meta-2022-logdevice-flexible-paxos]]
