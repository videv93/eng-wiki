---
type: "source"
company: "Meta"
year: 2020
year_note: "Ngày đăng 2020-08-31 (trong URL); bài đi kèm talk Systems @Scale 2020. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 65)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2020/08/31/developer-tools/zookeeper-twine/"
tags: "ZooKeeper, Twine, Container orchestration, Twine shared pool, Task control, Quorum, Reconfiguration, Server ID, Circular dependency, Disaster recovery, cgroup2, kswapd, Page reclaim, Tail latency"
concepts: ["nen-tang-noi-bo-cho-service", "failover-va-replica", "do-tin-cay-va-multi-region", "consensus-va-consistency"]
fulltext: true
---
# Containerizing ZooKeeper with Twine: Powering container orchestration from within (2020)

**[[meta]] · 2020 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2020/08/31/developer-tools/zookeeper-twine/)

> Số liệu là "theo Facebook", năm 2020. Bài kể việc chuyển 100% ZooKeeper ensemble sang chạy trên Twine, kể cả các ensemble mà Twine phụ thuộc.

## Bối cảnh
- ZooKeeper ở Facebook có hàng trăm ensemble, mỗi ensemble thường năm participant; mất dữ liệu chỉ khi ba participant hỏng cùng lúc. Nó là metadata store low-dependency cho chính hạ tầng nền: Twine scheduler, service discovery, Configerator (config), fbpkg (phân phối package).
- Để tránh circular dependency, ZooKeeper được vận hành ngoài hạ tầng chung, nên team tự viết lại mọi thứ: deploy không qua Conveyor nên thiếu health check và revert, tự rải participant qua failure domain mà vẫn hay dồn vào một data center, config không qua Configerator nên thiếu canary, tự lo kernel upgrade, access control, restart. Twine cải tiến liên tục mà ZooKeeper không hưởng.

## Thay đổi chính
Facebook quyết định chạy ZooKeeper trên Twine shared pool (TSP), mức khắt khe nhất: cgroup giới hạn RAM và CPU, scheduler có thể evict container bất cứ lúc nào và xoá dữ liệu trên máy cũ.
1. **Task controller** của ZooKeeper được Twine hỏi trước mỗi thao tác (dời host, start/stop, đổi kích thước job) và trả ACK hoặc NACK. Nó NACK mọi thao tác làm nguy hại quorum, ép làm từng thao tác một và chờ replication xong giữa hai lần; nó ghi trạng thái vào chính ensemble nên biết khi ensemble không với tới được.
2. **Reconfiguration** đổi participant bằng atomic swap thay vì bỏ rồi thêm, để một lần đổi dở dang không làm ensemble gặp nguy và retry tự sửa cấu hình sai.
3. **Server ID** (SID, chỉ 8 bit thấp phải duy nhất) không lấy thẳng task ID của Twine nữa: XOR danh sách SID hiện tại rồi áp bitmask để ra giá trị 0–255 lâu chưa dùng nhất, cấp cho participant kế tiếp.
4. **Lối thoát cho disaster recovery**, chỉ cho số ít ensemble nền: điều khiển trực tiếp agent trên máy bằng task spec JSON khi scheduler chết; config tĩnh đóng gói lúc build, config động ghi vào chính ensemble; tool recovery dùng IP thô và các ensemble này có virtual IP cố định quảng bá qua BGP; fbpkg có recovery mode lấy package thẳng từ storage gốc không cần ZooKeeper.
5. **Test framework** chạy runbook recovery trong môi trường gần như không có hạ tầng Facebook nào, cho mọi release candidate của ZooKeeper trước khi lên production.

## Vì sao
- Twine thay host hỏng trong chưa tới 90 giây, so với khoảng 12 giờ khi on-call làm tay. Nhưng Twine coi container là hộp đen, không copy dữ liệu và cho xoá ngay dữ liệu cũ, nên nếu không có task controller thì scheduler có thể lần lượt xoá dữ liệu quý nhất của hạ tầng. Thứ tự ưu tiên được ghi thành code: giữ dữ liệu, kể cả phải hy sinh availability.
- Task ID không đủ: khi network partition tách một participant khỏi scheduler, Twine tạo task trùng ID trên máy khác; sau khi partition lành, hai participant bỏ phiếu thay nhau, vi phạm điều kiện consensus. Cách XOR dùng chính membership hiện tại làm lịch sử ID đã cấp, và ensemble không bao giờ gần 256 participant.
- Chạy nửa trên Twine, nửa lõi trên bare metal sẽ phải giữ cả code tự viết lẫn Twine. Lối thoát chỉ cần cho vài ensemble nền: khôi phục xong fbpkg thì các lần sau không cần lối thoát fbpkg.
- Incident trên Twine: workload nặng nhất (đỉnh hơn 100 triệu read và 500.000 write mỗi phút) thỉnh thoảng vượt SLO latency một giây. Tắt memory controller của cgroup v2 thì hết; bpftrace chỉ ra container bị memory pressure trong khi cả host thì không, nên kswapd không chạy và ứng dụng phải tự reclaim page cache ngay trên request path, có lúc stall vài giây. Facebook sửa bằng kernel patch cho kswapd chạy khi container bị pressure, thay vì nới kích thước container.
- Kết quả: ensemble mới chỉ cần năm container thay năm máy, vòng đời ensemble tự động hoàn toàn. Cái giá theo bài: phải xây task controller, lối thoát DR, test framework riêng, và mất nhiều tuần điều tra latency.

## Bài học cho SWE
- Khi đưa service stateful lên orchestrator coi container là hộp đen, cho service quyền NACK từng thao tác của scheduler theo sức khoẻ quorum, vì scheduler không biết điều kiện durability và sẽ xoá dữ liệu cũ ngay sau khi dời container.
- Khi service nền chạy trên chính hạ tầng nó cấp nguồn, liệt kê từng vòng phụ thuộc, làm lối thoát cho đúng số ít ensemble cần, và test recovery trong môi trường trống trên mỗi release, vì runbook không chạy thường xuyên sẽ cũ đi.
- Khi tail latency chỉ xấu đi sau khi container hoá, so từng khác biệt môi trường (kernel, sysctl, cgroup) với bản cũ, vì giới hạn memory theo container có thể đổi hành vi reclaim của kernel.

## Liên quan
- [[consensus-va-consistency]]
- [[nen-tang-noi-bo-cho-service]] · [[failover-va-replica]] · [[do-tin-cay-va-multi-region]]
- [[meta-2019-twine]] · [[meta-2020-twine-shared-infrastructure]] · [[meta-2018-oomd]]
