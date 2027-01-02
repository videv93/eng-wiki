---
type: deep-dive
format: "Bài học xuyên incident + lộ trình đọc"
is_premium: true
written: 2026-12-30
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
concepts: [su-co-va-postmortem, load-test-va-capacity, observability-va-monitoring, nen-tang-noi-bo-cho-service, connection-pooling-va-database-proxy]
sources: [openai-2018-kubernetes-2500-node, etcd-2023-debug-db-qua-lon, notion-2021-shard-postgres, render-2024-postgres-query-don-gian, cloudflare-2025-outage-18-11-feature-file, scylladb-2026-bigger-instances-khong-scale, neon-2025-aws-cni-outage, janestreet-2026-network-maintenance-6-bugs, slack-2021-su-co-4-1-2021, inngest-2026-su-co-thang-9, achievers-2023-load-test-kubernetes-phan-2, mercari-2026-cache-ci-image-runner-tam, linkedin-2021-yarn-10k-nodes]
---
# Con số không ai nhìn: khi hệ thống chạm một giới hạn (2018–2026)

> **Deep-dive (nội dung trả phí).** Đây là bài tổng hợp của wiki từ mười ba trang source, không phải bản dịch hay tóm tắt một bài nào. Chi tiết từng trường hợp lấy từ trang source tương ứng (mỗi trang có link bài gốc). Cách phân loại, các bảng, phép tính minh hoạ, checklist và lộ trình đọc là của wiki. Số liệu là theo công ty hoặc tác giả bài, kèm năm. Không phải mọi nguồn đều là incident: có bài hướng dẫn vận hành, bài migration, load test và tối ưu.

## Vì sao cần một trang riêng

Trang [[su-co-va-postmortem]] rút ra một mẫu: incident lớn thường là một thay đổi nhỏ, cộng một bộ khuếch đại, cộng một **giới hạn ẩn**. Trang này chỉ nhìn vế thứ ba. Giới hạn ở đây là một con số mà tới đó hành vi của hệ thống đổi hẳn: quota, hard cap, số connection, số file descriptor, số IP, hay một giá trị mặc định.

Con số đó thường không nằm trên sơ đồ kiến trúc. Nó nằm trong file config, trong default của nền tảng, hoặc trong một dòng code. Neon (2025) hết IP trong subnet khi mới gán khoảng 8.800 trên 12.273 IP cho pod ([[neon-2025-aws-cni-outage]]): dashboard "đã dùng bao nhiêu" chưa chắc nói đúng "còn dùng được bao nhiêu".

## 1. Khung: bốn nơi giới hạn nằm

*Khung của wiki; không nguồn nào chia như vậy.*

| Loại | Ai đặt ra | Vì sao dễ bỏ sót | Ví dụ trong bộ nguồn |
|---|---|---|---|
| **Quota và trần thiết kế của kho dữ liệu** | Người làm ra database | Có ghi trong tài liệu, nhưng còn xa lúc mới dựng | quota etcd; TXID wraparound của Postgres |
| **Default của nền tảng** | OS, cloud, orchestrator, proxy | Không ai trong team chọn nó | open files, ephemeral port, IP của subnet, pod CIDR, `max_client_conn` |
| **Trần trong code của mình** | Chính team | Đặt ra để an toàn, rồi quên rằng nó tồn tại | 200 feature trong proxy của Cloudflare |
| **Trần không ai cố ý đặt** | Hệ quả của thiết kế hoặc một default trong code | Không có chỗ nào ghi nó là "limit" | `INT_MAX` trong IO scheduler; scheduler single-threaded |

## 2. Chạm trần thì chuyện gì xảy ra

Cột đáng đọc nhất là "biểu hiện". Cùng là "hết chỗ" nhưng triệu chứng khác hẳn nhau.

| Giới hạn | Biểu hiện khi chạm | Nguồn |
|---|---|---|
| etcd quota (mặc định 2 GB) | mọi lệnh ghi bị từ chối, bật alarm `NOSPACE` | [[etcd-2023-debug-db-qua-lon]] |
| TXID của Postgres | Postgres ngừng nhận ghi để khỏi ghi đè dữ liệu | [[notion-2021-shard-postgres]] |
| 200 feature cấp phát trước | proxy panic, trả 5xx | [[cloudflare-2025-outage-18-11-feature-file]] |
| File descriptor | process segfault vì một bug glibc trên đường lỗi | [[janestreet-2026-network-maintenance-6-bugs]] |
| Connection của PgBouncer | client xếp hàng rồi bị từ chối, lan sang service không liên quan | [[inngest-2026-su-co-thang-9]] |
| IP trong subnet | pod mới không khởi động được | [[neon-2025-aws-cni-outage]] |
| Port của Cloud NAT (ở máy sinh tải) | load test báo lỗi `OUT_OF_RESOURCES` dù lỗi không ở hệ được test | [[achievers-2023-load-test-kubernetes-phan-2]] |
| `INT_MAX` làm default | không có lỗi nào, chỉ chậm: bandwidth đĩa đứng ở khoảng 8,5 GB/s | [[scylladb-2026-bigger-instances-khong-scale]] |
| Scheduler single-threaded | job chờ hàng giờ dù cluster còn tài nguyên | [[linkedin-2021-yarn-10k-nodes]] |

## 3. Đọc từng loại

### 3.1. Trần của kho dữ liệu: báo trước rất lâu, nếu có người đo

OpenAI (2018) chạm quota 2 GB của etcd khi lên 2.500 node ([[openai-2018-kubernetes-2500-node]]):

1. etcd ngừng nhận ghi.
2. Mọi node fail health check.
3. Autoscaler quyết định xoá toàn bộ worker.

Họ tăng giới hạn kích thước. Bài hướng dẫn của maintainer etcd năm 2023 cho thấy tăng quota không miễn phí: boltDB map cả file DB vào bộ nhớ, khuyến nghị tối đa 8 GB. Compaction cũng không trả lại chỗ trống, phải defrag, và defrag online của các bản 3.5.0–3.5.5 có lỗi có thể làm mất nhất quán dữ liệu nếu crash giữa chừng ([[etcd-2023-debug-db-qua-lon]]). Nói cách khác, đường lui khỏi trần cũng cần được chuẩn bị trước.

Với Postgres, trần là transaction ID. Notion thấy `VACUUM` liên tục bị kẹt và coi nguy cơ TXID wraparound là mối đe doạ sống còn; đây là một trong các lý do họ shard ở application layer ([[notion-2021-shard-postgres]]). Ở Render, một query chạy tay từ `psql` bị bỏ quên hơn 4 giờ đã chặn các bước migration trên staging. Bài nêu cùng rủi ro đó ở tầm xa: transaction mở lâu cản autovacuum, và chặn đủ lâu thì có thể tới wraparound ([[render-2024-postgres-query-don-gian]]). Render chưa chạm trần này; cái họ gặp là deploy bị tắc.

### 3.2. Default của nền tảng: quyết định không ai đưa ra

Jane Street (2026) chuyển job runner sang systemd user service. Override giới hạn file descriptor lặng lẽ biến mất: từ 262.144 xuống 32.768, rải dần từ cuối tháng 3 ([[janestreet-2026-network-maintenance-6-bugs]]). Không có dòng config nào bị sửa thành giá trị xấu; một giá trị tốt chỉ không đi theo. Ephemeral port (28.232 cổng) trong cùng bài lại là tài nguyên chung của cả host, trong khi file descriptor tính theo process.

Neon (2025) cho thấy default có thể ăn dần một giới hạn khác ([[neon-2025-aws-cni-outage]]):

1. Region us-east-1 chỉ có khoảng 12.000 IP, vì load test cho thấy cluster chỉ cần tới 10.000 compute.
2. Với `WARM_ENI_TARGET=1` mặc định của AWS VPC CNI, mỗi node giữ dư cả một ENI, và chỉ trả IP khi cả ENI trống.
3. Pod được gán ngẫu nhiên nên ENI gần như không bao giờ trống; node cũ ôm khoảng 3.400 IP không dùng được.
4. Khi compute tăng lên khoảng 8.100, subnet hết IP.

Achievers gặp một biến thể: dải IP của pod chia theo `max_pods_per_node` chặn số node (ví dụ dải `/21`, mỗi node `/24` thì tối đa 8 node), nên cluster có thể không scale được dù còn quota ([[achievers-2023-load-test-kubernetes-phan-2]]).

### 3.3. Trần trong code: hàng rào trở thành điểm sập

Proxy của Cloudflare cấp phát trước bộ nhớ cho tối đa 200 feature; bình thường dùng khoảng 60. Ngày 18/11/2025, một thay đổi quyền trên ClickHouse làm query sinh file trả cột trùng, file to gấp đôi và vượt trần, code Rust gọi `unwrap()` trên lỗi rồi panic. File được sinh lại mỗi năm phút và đẩy tới mọi server ([[cloudflare-2025-outage-18-11-feature-file]]).

Trần này tồn tại có lý do. Cái thiếu là câu trả lời cho "vượt trần thì làm gì". Sau incident, Cloudflare nêu việc kiểm file config do chính mình sinh ra như kiểm input của người dùng ([[cloudflare-2025-outage-18-11-feature-file]]).

### 3.4. Trần không ai cố ý đặt: không có lỗi để bắt

ScyllaDB (2026) thấy instance AWS i7i lớn không cho bandwidth cao hơn. Nguyên nhân cuối cùng: hai biến nội bộ mặc định `std::numeric_limits<int>::max()` để nghĩa là "không giới hạn". Khi không có file cấu hình, nhánh tính lại chúng không chạy, và `INT_MAX` đi vào công thức fair queue thành một trần khoảng 8,x GB/s. Sửa một dòng sau nhiều tuần điều tra ([[scylladb-2026-bigger-instances-khong-scale]]).

LinkedIn gặp trần của một thiết kế: ResourceManager của YARN có scheduler single-threaded. Sau khi gộp cluster năm 2019, có lúc tốc độ cấp container rơi từ khoảng 600 xuống 50/giây trong nhiều giờ. Họ sửa được root cause và bỏ lock thừa, nhưng tối ưu chỉ đẩy trần lên ít so với tốc độ cluster tăng gấp đôi mỗi năm, nên cuối cùng chia thành sub-cluster ([[linkedin-2021-yarn-10k-nodes]]).

## 4. Ba nhận xét xuyên nguồn

*Nhận định của wiki.*

**4.1. Tự động hoá không biết là đã chạm trần.** Autoscaler của OpenAI đọc "node không khoẻ" và xoá node, trong khi node không phải thứ hỏng ([[openai-2018-kubernetes-2500-node]]). Ở Slack (4/1/2021), network suy giảm làm autoscaler cố thêm 1.200 server trong 14 phút; service cấp phát chạm giới hạn open files của Linux và một quota AWS, instance tạo ra không phục vụ được mà vẫn chiếm chỗ tới giới hạn kích thước ASG ([[slack-2021-su-co-4-1-2021]]). Một trần kéo theo trần kế tiếp. Ở Mercari, hook của ARC đặt `spec.nodeName` nên pod bỏ qua scheduler và bị kubelet từ chối vì `OutOfPods` ([[mercari-2026-cache-ci-image-runner-tam]]).

**4.2. Trần hay được chạm trên đường hiếm chạy.** Lúc network của Jane Street có lại, các lần kết nối đã bị "bỏ" nhưng vẫn xếp hàng cùng xả ra ([[janestreet-2026-network-maintenance-6-bugs]]). Đường gỡ cài đặt của Inngest hard delete với `ON DELETE CASCADE`, giữ lock lan phần lớn schema; retry xếp sau lock, query chờ giữ connection, và pool dùng chung đầy ([[inngest-2026-su-co-thang-9]]). Nhánh "không có file cấu hình" của ScyllaDB cũng là đường ít chạy ([[scylladb-2026-bigger-instances-khong-scale]]).

**4.3. Nâng trần chưa phải là xong.** Inngest restart PgBouncer thì pool đầy lại ngay vì transaction chặn vẫn chạy; sau khi Postgres bình thường, PgBouncer còn bão hoà thêm khoảng 10 phút ([[inngest-2026-su-co-thang-9]]). Neon đổi `WARM_IP_TARGET` để lấy lại IP, rồi đụng IP cooldown 30 giây làm tốc độ khởi động pod tụt mạnh ([[neon-2025-aws-cni-outage]]). Đổi một giới hạn giữa incident là một thay đổi mới, cần kiểm như mọi thay đổi.

## 5. Ba cách nhìn thấy trước

### Đo khoảng cách tới trần, bằng đơn vị thời gian

*Phép tính minh hoạ của wiki; số là giả định.* Một kho có quota 8 GB, đang dùng 5 GB, tăng 50 MB mỗi ngày thì còn khoảng 60 ngày. Nếu một bug làm tốc độ tăng gấp 10, còn khoảng 6 ngày. Alert theo "đã dùng 80%" kêu ở cùng một mức 6,4 GB trong cả hai trường hợp, dù lúc đó một bên còn khoảng 32 ngày, bên kia chỉ còn khoảng 3 ngày; alert theo "còn bao nhiêu ngày" phân biệt được hai trường hợp.

LinkedIn làm việc này bằng mô phỏng: DynoYARN giả lập cluster cỡ tuỳ ý và replay audit log production. Mục tiêu p95 chờ dưới 10 phút giữ được tới khoảng 11.000 node, còn 12.000 node thì gần 20 phút; từ tốc độ tăng gấp đôi họ suy ra còn bao lâu ([[linkedin-2021-yarn-10k-nodes]]).

### Thử ở đúng kích thước

Con số rút ra từ một lần thử chỉ đúng khi hành vi lúc chạy thật giống lúc thử. Neon chọn cỡ subnet vì load test cho thấy cluster chỉ cần tới 10.000 compute, nhưng trong incident subnet hết IP khi mới khoảng 8.100 ([[neon-2025-aws-cni-outage]]). Load test của Achievers tìm ra trần ở cả chỗ không ai nghĩ tới, gồm NAT của chính bộ sinh tải ([[achievers-2023-load-test-kubernetes-phan-2]]). Jane Street tái hiện đường lỗi bằng `setrlimit` và shim `LD_PRELOAD`, không cần dựng lại cả network incident ([[janestreet-2026-network-maintenance-6-bugs]]).

### Làm cho trần hiện ra với bộ máy phải tôn trọng nó

Mercari có một ràng buộc mà scheduler và autoscaler không cùng nhìn thấy: mỗi runner sẽ sinh thêm một workflow pod trên cùng node. Scheduler tự viết giữ được chỗ nhưng autoscaler không biết nên không scale. Họ quảng bá ràng buộc thành extended resource `mercari.com/runner-quota` qua device plugin, để cả hai cùng đếm. Cái giá theo bài: vài node chạy nhẹ và mật độ pod thấp hơn ([[mercari-2026-cache-ci-image-runner-tam]]).

## 6. Checklist cho team của bạn

*Của wiki, rút từ các nguồn trên; thứ tự là thứ tự nên làm.*

1. **Liệt kê trần của từng thành phần dùng chung**: quota kho dữ liệu, connection pool, file descriptor, port, IP, quota cloud, kích thước tối đa của autoscaling group. Ghi giá trị **đang chạy thật**, không phải giá trị trong tài liệu ([[janestreet-2026-network-maintenance-6-bugs]], [[slack-2021-su-co-4-1-2021]]).
2. **Alert theo phần còn dùng được và thời gian còn lại**, gồm cả tuổi của transaction mở lâu nhất với Postgres ([[neon-2025-aws-cni-outage]], [[render-2024-postgres-query-don-gian]]).
3. **Với mỗi trần trong code, viết test cho trường hợp vượt**: từ chối input và giữ bản tốt gần nhất, hay crash? ([[cloudflare-2025-outage-18-11-feature-file]]).
4. **Kiểm nhánh "không cấu hình"** và mọi giá trị mặc định mang nghĩa "không giới hạn" ([[scylladb-2026-bigger-instances-khong-scale]]).
5. **Chia pool để một workload không ăn hết của workload khác** ([[inngest-2026-su-co-thang-9]]).
6. **Hỏi tự động hoá làm gì khi một trần bị chạm**, nhất là thao tác xoá và scale ([[openai-2018-kubernetes-2500-node]], [[slack-2021-su-co-4-1-2021]]).
7. **Khi chuyển nền tảng, so trần cũ với trần mới** trước khi rollout hết ([[janestreet-2026-network-maintenance-6-bugs]]).
8. **Viết sẵn cách nâng từng trần** và cái giá của nó, gồm cả bước cần làm sau khi nâng như gỡ alarm bằng tay ([[etcd-2023-debug-db-qua-lon]]).

Với team nhỏ (nhận định của wiki): làm mục 1, 2 và 3 trước, vì chủ yếu là việc rà soát. Một công cụ mô phỏng kiểu DynoYARN chỉ đáng khi đã biết trần nào sẽ tới và chi phí đoán sai là lớn.

## 7. Lộ trình đọc

1. [[cloudflare-2025-outage-18-11-feature-file]]: ca gọn nhất; một con số 200 và một file to gấp đôi.
2. [[openai-2018-kubernetes-2500-node]] → [[etcd-2023-debug-db-qua-lon]]: cùng một quota, một lần nhìn từ incident, một lần từ góc vận hành.
3. [[render-2024-postgres-query-don-gian]] → [[notion-2021-shard-postgres]]: trần còn xa, và lúc nó thành lý do đổi kiến trúc.
4. [[neon-2025-aws-cni-outage]] → [[achievers-2023-load-test-kubernetes-phan-2]]: trần của nền tảng Kubernetes.
5. [[inngest-2026-su-co-thang-9]] → [[slack-2021-su-co-4-1-2021]]: trần này kéo theo trần khác.
6. [[scylladb-2026-bigger-instances-khong-scale]] → [[janestreet-2026-network-maintenance-6-bugs]]: điều tra khi không có chỗ nào ghi "limit". Đọc cuối.
7. [[mercari-2026-cache-ci-image-runner-tam]] → [[linkedin-2021-yarn-10k-nodes]]: làm cho trần hiện ra và đoán trước lúc tới.

## Câu hỏi mở

- Bài của etcd nêu cả tăng quota, tách event và dọn dữ liệu; OpenAI 2018 vừa tách event ra cluster riêng vừa tăng quota. Chưa nguồn nào đưa tiêu chí định lượng cho lúc nào nâng trần, lúc nào chia.
- Trần cứng làm hệ thống lỗi rõ ràng, trần mềm làm nó chậm dần. Các nguồn không so hai kiểu này.
- Không nguồn nào trong bộ mô tả một danh mục giới hạn được duy trì liên tục cho toàn hệ thống, nên chưa biết checklist mục 1 tốn bao nhiêu công để giữ đúng.

## Liên hệ

- Concept: [[su-co-va-postmortem]] · [[load-test-va-capacity]] · [[observability-va-monitoring]] · [[nen-tang-noi-bo-cho-service]] · [[connection-pooling-va-database-proxy]]
- Đọc cùng: [[loi-nam-im-bi-che]] · [[duong-khoi-phuc-di-qua-cho-hong]] · Lộ trình tổng: [[overview]]

## Nguồn và ghi công

Mười ba nguồn là bài trên blog engineering, trang status hoặc blog dự án của chính các tổ chức viết bài. Wiki chỉ dẫn lại ý chính bằng lời của mình. Đọc bài gốc để có đầy đủ ngữ cảnh.

| Năm | Công ty | Trang wiki | Bài gốc |
|---|---|---|---|
| 2018 | OpenAI | [[openai-2018-kubernetes-2500-node]] | [Scaling Kubernetes to 2,500 nodes](https://openai.com/research/scaling-kubernetes-to-2500-nodes) |
| 2021 | Notion | [[notion-2021-shard-postgres]] | [Herding elephants: Lessons learned from sharding Postgres at Notion](https://www.notion.com/blog/sharding-postgres-at-notion) |
| 2021 | Slack | [[slack-2021-su-co-4-1-2021]] | [Slack's Outage on January 4th 2021](https://slack.engineering/slacks-outage-on-january-4th-2021/) |
| 2021 | LinkedIn | [[linkedin-2021-yarn-10k-nodes]] | [Scaling LinkedIn's Hadoop YARN cluster beyond 10,000 nodes](https://engineering.linkedin.com/blog/2021/scaling-linkedin-s-hadoop-yarn-cluster-beyond-10-000-nodes) |
| 2023 | etcd (CNCF) | [[etcd-2023-debug-db-qua-lon]] | [How to debug large db size issue?](https://etcd.io/blog/2023/how_to_debug_large_db_size_issue/) |
| 2023 | Achievers | [[achievers-2023-load-test-kubernetes-phan-2]] | [Load Testing Kubernetes: Resolving bottlenecks and improving performance (Part 2)](https://achievers.engineering/load-testing-kubernetes-resolving-bottlenecks-and-improving-performance-part-2-c4f08102f105) |
| 2024 | Render | [[render-2024-postgres-query-don-gian]] | [PostgreSQL Stories: A simple query with a big problem](https://render.com/blog/postgresql-simple-query-big-problem) |
| 2025 | Cloudflare | [[cloudflare-2025-outage-18-11-feature-file]] | [Cloudflare outage on November 18, 2025](https://blog.cloudflare.com/18-november-2025-outage/) |
| 2025 | Neon | [[neon-2025-aws-cni-outage]] | [AWS CNI lessons from a Production Outage](https://neon.com/blog/aws-cni-lessons-from-a-production-outage) |
| 2026 | ScyllaDB | [[scylladb-2026-bigger-instances-khong-scale]] | [When Bigger Instances Don't Scale](https://www.scylladb.com/2026/02/10/when-bigger-instances-dont-scale/) |
| 2026 | Jane Street | [[janestreet-2026-network-maintenance-6-bugs]] | [How recurring network maintenance exposed 6 bugs](https://blog.janestreet.com/how-recurring-network-maintenance-exposed-6-bugs/) |
| 2026 | Inngest | [[inngest-2026-su-co-thang-9]] | [Incident report for September 18, 2026: When Deletion Cascades Exhausted Our Database Connections](https://www.inngest.com/blog/2026-09-18-incident-report-for-september-18-2026) |
| 2026 | Mercari | [[mercari-2026-cache-ci-image-runner-tam]] | [A Kubernetes Resource That Doesn't Exist: Caching CI Images on Ephemeral Runners](https://engineering.mercari.com/en/blog/entry/20260927-a-kubernetes-resource-that-doesnt-exist-caching-ci-images-on-ephemeral-runners/) |
