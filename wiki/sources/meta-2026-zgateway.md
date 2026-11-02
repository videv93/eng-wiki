---
type: "source"
company: "Meta"
year: 2026
year_note: "Ngày đăng 2026-09-03 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 62)."
stage: "4. Điều chỉnh"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.fb.com/2026/09/03/core-infra/zgateway-proxy-zippydb-meta/"
tags: "ZGateway, ZippyDB, Proxy tier, Connection fan-in, Request batching, Coalescing, Discriminant load shedding, Read-through cache, CDC invalidation, Weighted consistent hashing, Cross-region failover"
concepts: ["batching-va-round-trip", "load-shedding-va-backpressure", "multi-tenancy-va-co-lap-tenant", "hot-partition-va-thundering-herd"]
fulltext: true
---
# ZGateway: Learnings from Putting a Proxy in Front of ZippyDB (2026)

**[[meta]] · 2026 · 4. Điều chỉnh · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2026/09/03/core-infra/zgateway-proxy-zippydb-meta/)

> Lớp đứng trước [[meta-2021-zippydb]]. Số liệu là "theo Meta", năm 2026; phần phép tính fan-in dùng số giả định của bài.

## Bối cảnh
- ZippyDB là key-value store dùng nhiều nhất ở Meta (metadata, counter, config). Client là hơn một triệu host của hàng trăm team, không đổi nhanh được.
- Ở mô hình truy cập trực tiếp, mỗi client nối tới mọi host database nó cần: một client có thể chạm hàng chục nghìn shard trên hàng trăm nghìn host, nên cả hai phía giữ hàng chục nghìn connection TLS, phần lớn rảnh. Số connection vào mỗi database host tăng theo số client. Khi một nhóm client restart hay deploy, cơn bão connection mới đã gây crash do hết file descriptor và OOM; một incident do bug routing làm mọi client mở một connection mỗi shard, fleet rơi vào vòng reboot.
- Theo Meta, truy cập trực tiếp đúng ở giai đoạn đầu; proxy chỉ khả thi khi đã có ServiceRouter, overload protection của Thrift và thin client.

## Thay đổi chính
- **ZGateway:** tier proxy không state theo region, tìm qua ServiceRouter; hai loại chung một pipeline: proxy thuần và read-through cache. Bên trong chạy chính client C++ dày của ZippyDB, mỗi use case một client. Request đi qua: kết thúc TLS, kiểm ACL, admission control theo tenant, tìm shard, cache, batch rồi gửi tới replica. Hơn 1 tỉ op/giây, khoảng 40% traffic ZippyDB (dự kiến hơn 60%), thêm khoảng 6% compute.
- **Fan-in có giới hạn:** client chỉ giữ pool tới gateway trong region; database chỉ thấy connection từ fleet gateway. Fan-in ở database không còn phụ thuộc số client mà chỉ phụ thuộc số region và mật độ shard trên host, thứ Meta tự kiểm soát. Với mô hình balls-into-bins và bộ số tròn giả định của bài (20 region, 500.000 host database, 30.000 host proxy, 1 triệu client), tổng connection giảm khoảng 19 lần; đây là ước tính, không phải số đo.
- **Batching và coalescing giữa các client:** gom request cùng use case và shard thành một RPC, flush theo cửa sổ chờ, kích thước hoặc số request; nhiều người cùng đọc một key thì chỉ đọc một lần, nên hot key không thành cơn dồn vào một replica. Có TTL dọn batch rảnh và cap số batch đang chạy để tránh OOM. Nhờ đó bỏ được các thư viện batching phía client vốn hay gây incident.
- **Discriminant load shedding:** mỗi tenant (theo use case và priority) một bucket, rút round-robin; tenant gây flood chỉ làm đầy bucket của mình. Trong một bài thử quá tải trên 90% CPU với khoảng 1.350 bucket, chỉ 6 bucket bị shed. Phía trước có controller AIMD theo CPU và bộ chặn memory.
- **Cache với invalidation trực tiếp:** fill lock theo key gom thundering herd; CDC stream của write và checkpoint để invalidate hoặc nạp lại trong giới hạn staleness đã cam kết.
- **Cân tải:** host lệch nhau từ khoảng 26 tới 126 core; một balancer ở control plane chỉnh trọng số weighted consistent hashing theo CPU, có giảm chấn, giới hạn và chỉ đổi các host lệch nhất mỗi lượt.
- **Rollout và vượt region:** chuyển traffic sang gateway bằng flag cấu hình theo service và prefix shard (phần trăm, lọc region, kill switch). Global routing, mega-region và ring cho phép tràn sang region lân cận khi tier của một region quá tải. Transaction chuyển từ client dày vào gateway, gộp hai bản cài đặt thành một qua chín phase.

## Vì sao
- Một tier được quản lý chung làm được những việc mà một triệu binary client không làm được: gom việc giữa các client, thấy toàn bộ workload, đổi hành vi trong vài phút. Cái giá là thêm một hop và một tier phải vận hành; theo Meta đáng khi client đông, đa dạng và không thuộc quyền mình.

## Bài học cho SWE
- Khi fan-in tăng theo số client, proxy biến một con số không kiểm soát thành con số mình kiểm soát.
- Load shedding nên theo tenant để chỉ "noisy neighbor" chịu thiệt.
- Policy cố định không hợp cho cả lúc ổn định và lúc biến động; Meta đang làm balancer thích nghi.

## Liên quan
- [[batching-va-round-trip]] · [[load-shedding-va-backpressure]] · [[multi-tenancy-va-co-lap-tenant]] · [[hot-partition-va-thundering-herd]]
- [[meta-2021-zippydb]] · [[meta-2014-mcrouter]] · [[meta-2023-ha-tang-threads]]
