---
type: concept
name: Deploy và release an toàn
sources: [twitter-2013-tweets-per-second, grab-2016-rails-sang-go, discord-2020-go-sang-rust, github-2021-cai-thien-deploy, discord-2026-voice-outage, gocardless-2015-postgres-migration-khong-downtime, uber-2016-bai-hoc-2000-ky-su, airbnb-2020-test-pipeline-soa, monzo-2022-argo-rollouts, cloudflare-2025-outage-dashboard-api, gitlab-2019-hanh-trinh-cicd-kubernetes, mozilla-2019-su-co-add-ons-chung-chi, canva-2024-su-co-api-gateway, eleme-2020-giao-dich-phan-3, vitess-2022-cut-over-online-ddl, warpstream-2025-chiu-su-co-region, mozilla-2022-firefox-outage, neon-2025-aws-cni-outage, coinbase-2026-postmortem-thang-7, neon-2026-cai-thien-do-tin-cay, gocardless-2020-postgres-migration-rails, railway-2026-su-co-cache-du-lieu-user, triggerdev-2026-su-co-vercel-env, monzo-2022-deploy-100-lan-ngay, dream11-2022-oneclick-blue-green, gojek-2020-nang-cap-kubernetes-gke, uber-2025-arm-multi-architecture, redpanda-2026-stretch-cluster, amazon-2014-apollo-deployment, achievers-2022-observability-phan-2, anthropic-2025-postmortem-ba-su-co, gitlab-2019-elasticsearch-phan-2, tinder-2019-elasticsearch-plugins-phan-1, riotgames-2021-runeterra-cicd]
---
# Deploy và release an toàn

## Bài toán
Phần lớn sự cố bắt đầu bằng một thay đổi: code mới, cấu hình mới, hạ tầng mới. Khi hệ thống và tổ chức lớn lên, câu hỏi là làm sao **đưa thay đổi lên production thường xuyên mà vẫn giới hạn được thiệt hại** khi có lỗi.

## Diễn tiến theo thời gian
- **2013 · Twitter:** sau khi tách service, không thể dựa vào deploy để phối hợp ra mắt tính năng nữa. **Decider** bật/tắt tính năng đồng loạt trên nhiều service, theo % traffic hoặc %; code deploy ở trạng thái "off" rồi tăng dần. Hơn 50 lượt deploy mỗi tuần. [[twitter-2013-tweets-per-second]]
- **2014 · Amazon:** sau khi chuyển sang SOA với team nhỏ tự chủ, deploy thành nút cổ chai; **Apollo** là dịch vụ deploy chung: developer mô tả cách cài lên một máy, Apollo điều phối cả fleet bằng **rolling update**, chia đều theo data center, **tự dừng khi số máy lỗi vượt ngưỡng**, rollback thì cập nhật máy lỗi trước. Theo Vogels, 50 triệu lần deploy trong 12 tháng (hơn một lần mỗi giây). [[amazon-2014-apollo-deployment]]
- **2015 · GoCardless:** một schema migration "vô hại" (thêm foreign key tới một bảng nóng) xếp hàng chờ khoá `AccessExclusive` và chặn mọi query, gây ~15 giây downtime. Khuyến nghị: `lock_timeout` trong migration, chia nhỏ DDL, loại bỏ transaction dài. [[gocardless-2015-postgres-migration-khong-downtime]]
- **2015→2016 · Ele.me:** release message broadcast lúc 8 giờ tối gặp lỗi HAProxy, phải bật/tắt công tắc và tăng dần 5% → 10% → 30%. Sau đó dựng team test, test tích hợp tự động hằng sáng và performance test riêng; độ phủ unit test 80–90%. [[eleme-2020-giao-dich-phan-2]] [[eleme-2020-giao-dich-phan-3]]
- **2016 · Grab:** chuyển từng endpoint Rails sang Go: unit test → load test bằng log thật → QA staging → shadow trên production → rollout theo **RPS**, rollback được ngay. Bài học: 1% traffic của một endpoint lớn có thể hơn toàn bộ endpoint khác. [[grab-2016-rails-sang-go]]
- **2016 · Uber (qua HighScalability):** theo Matt Ranney, Uber ổn định nhất vào cuối tuần khi ít ai thay đổi gì; load test trên production phải đánh dấu traffic test xuyên suốt hệ thống. [[uber-2016-bai-hoc-2000-ky-su]]
- **2018→2019 · GitLab:** release tháng với feature freeze (ngày 7 → 22) gây "panic merge"; team Delivery dành 60% thời gian trông deploy. Họ làm CD trên **hạ tầng cũ trước** (tự động 90% release, rollout nhóm nhỏ user, dừng khi lỗi nặng), rồi mới lên Kubernetes. Số deploy từ khoảng 7 (5/2019) lên 35 (8/2019). [[gitlab-2019-hanh-trinh-cicd-kubernetes]]
- **2019 · Discord:** service Read States viết lại bằng Rust: load test, rồi **một canary node**, sửa edge case, rồi rollout cả fleet. [[discord-2020-go-sang-rust]]
- **2019 · Mozilla:** không có kênh vá khẩn cấp riêng nên bản sửa chứng chỉ phải đi qua hệ thống thí nghiệm (gắn Telemetry). Vá vội thiếu QA nên phải ra 8 bản add-on và 6 dot release. Hành động sau đó: kênh cập nhật nhanh không gắn Telemetry, và có QA trong đội xử lý sự cố. [[mozilla-2019-su-co-add-ons-chung-chi]]
- **2019 · GitLab:** bật Elasticsearch trên GitLab.com bằng **index chọn lọc**, bắt đầu với group nội bộ `gitlab-org` (2,2 triệu document) sau một production readiness review; staging cũ hơn một năm và nhỏ hơn nhiều nên vài bug scale chỉ lộ trên production. [[gitlab-2019-elasticsearch-phan-2]]
- **2019 · Tinder:** logic xếp hạng chạy **bên trong** cụm Elasticsearch được phát hành như code: staging → cụm canary chép dữ liệu production (bắt trường ngày lệch kiểu) → **dark run** fire-and-forget trên production vài ngày (bắt rò bộ nhớ) → tăng dần traffic; nạp jar lúc chạy nên không restart cụm. [[tinder-2019-elasticsearch-plugins-phan-1]]
- **2020 · GitHub:** số developer gấp đôi làm deploy bằng chatops trong một kênh Slack quá tải. Họ chuyển sang deploy dạng máy trạng thái: **canary 2% → canary 20% → 100%**, các gate hẹn giờ 5 phút, một lệnh khởi động, UI tổng hợp, rollback nhanh. [[github-2021-cai-thien-deploy]]
- **2020 · Airbnb:** deep integration test cho mọi service trước merge không scale. Chuyển sang tháp test: CI chỉ test một service với mock; CD (Spinnaker) chạy deep test trên staging + automatic canary analysis. [[airbnb-2020-test-pipeline-soa]]
- **2020 · GoCardless:** migration schema đi qua một compiler (Nandi) từ chối thao tác khoá nguy hiểm trước khi chạy, thay cho việc dựa vào trí nhớ của reviewer. [[gocardless-2020-postgres-migration-rails]]
- **2020 · Gojek:** nâng Kubernetes mỗi quý: master trước, node pool từng zone bằng **surge upgrade**, tắt autoscaling trong lúc nâng, thử đúng bộ phiên bản trên staging; release channel stable và maintenance window. **PodDisruptionBudget** đặt `minAvailable` bằng số pod đang chạy sẽ chặn luôn việc nâng cấp. [[gojek-2020-nang-cap-kubernetes-gke]]
- **2021 · Riot Games:** pipeline của Legends of Runeterra (khoảng 100 lượt/ngày, 60 phút mỗi lượt): nhánh phân cấp feature → team → main vì rẽ thẳng từ main làm vỡ main quá thường; môi trường test riêng cho từng nhánh, tự xoá khi đóng ticket; build *Iteration* nhanh nhưng commit status vẫn báo thất bại, *Merge Readiness* đầy đủ bắt buộc trước merge. Pipeline phụ thuộc khoảng 50 dịch vụ: 0,99^50 ≈ 60%. [[riotgames-2021-runeterra-cicd]]
- **2022 · Monzo:** hơn 2.100 service, hơn 100 deploy/ngày. **Rollback tự động** bằng Argo Rollouts dựa trên ngưỡng alert chung (lỗi RPC trên 20%, panic, lỗi DB); migration và tích hợp công cụ chiếm hơn 90% công sức. [[monzo-2022-argo-rollouts]]
- **2022 · Vitess:** schema change trên MySQL qua bảng bóng; cut-over giới hạn thời gian chờ (đệm 10 giây, hết hạn thì query lỗi chứ không treo vô hạn) và tự quay lui khi lỗi. [[vitess-2022-cut-over-online-ddl]]
- **2022 · Mozilla:** thay đổi gây sự cố không phải của Mozilla: GCP đổi mặc định HTTP/3 của load balancer mà không báo. Bài học: chọn cấu hình tường minh thay vì "default", và đưa tổ hợp phiên bản giao thức vào system test. [[mozilla-2022-firefox-outage]]
- **2022 · Monzo:** ngân hàng mà quy trình thay đổi chỉ cần một review; engineer tăng 148 → 232 mà số deploy mỗi người tăng, sự cố giảm. Theo Monzo, mọi ma sát đều đẩy người ta gom thay đổi thành bản lớn; kiểm soát rủi ro nằm ở guardrail tự động và rollback tự động theo metric (đang làm), không ở người phê duyệt. [[monzo-2022-deploy-100-lan-ngay]]
- **2022 · Dream11:** blue-green chuyển dần ở tầng DNS (Route53 weighted; mỗi service đã shard qua nhiều load balancer vì quota 1.000 EC2/LB). Làm ấm LB, green không nhỏ hơn blue, chuyển từng phần theo metric, dừng khi bất thường; **rollback muộn** bằng metadata lưu S3 để dựng lại blue. [[dream11-2022-oneclick-blue-green]]
- **2022 · Achievers:** canary với Argo Rollouts truy vấn New Relic để phân tích lỗi và tự rollback; developer chọn từ thư viện template phân tích dựng sẵn. SLO và error budget đặt cùng product owner, người cam kết dừng làm tính năng khi không đạt. [[achievers-2022-observability-phan-2]]
- **2023→2025 · Uber:** chuyển hơn 2.800 service Go sang máy Arm theo ba trục giới hạn bán kính hỏng: **theo tier** (có production readiness review sau mỗi đợt), **non-prod trước prod**, **từng zone**; test chạy mỗi lần deploy, **tự revert** khi có alert hay SLA xấu đi. Nền tảng tự quay về x86 nếu service lỡ deploy ảnh chỉ một kiến trúc. [[uber-2025-arm-multi-architecture]]
- **2024 · Canva:** canary chỉ đo tỷ lệ lỗi JS nên **mù với request treo**. Sau sự cố họ thêm sự kiện "tải trang xong" làm chỉ số canary, thêm một bậc rollout và timeout khi tải asset. [[canva-2024-su-co-api-gateway]]
- **2025 · Cloudflare:** bản vá Tenant Service trong lúc sự cố làm sập API lần hai; theo Cloudflare, nếu service này đã dùng Argo Rollouts thì đợt sập đó đã tự rollback. [[cloudflare-2025-outage-dashboard-api]]
- **2025 · WarpStream:** deploy tuần tự **từng AZ rồi từng region**, nên bản hỏng bị phát hiện trước khi lan; cụm đa region chỉ có một region được deploy tại một thời điểm. [[warpstream-2025-chiu-su-co-region]]
- **2025 · Neon:** thay đổi cấu hình AWS CNI giữa sự cố dựa trên đọc tài liệu vội, rồi revert như một việc dọn dẹp mà không kiểm chứng, gây sự cố thứ hai; trả lời cuối cùng nằm trong mã nguồn của plugin chứ không phải tài liệu. [[neon-2025-aws-cni-outage]]
- **2025 · Anthropic:** canary và benchmark trước deploy không bắt được lỗi làm giảm chất lượng đầu ra; khắc phục bằng test phát hiện ký tự bất thường trong quy trình deploy và **eval chất lượng chạy liên tục trên production**. Bài học phụ: gỡ một workaround vì tin đã sửa gốc làm lộ lỗi mà workaround đang che. [[anthropic-2025-postmortem-ba-su-co]]
- **2026 · Discord:** một thay đổi cấu hình thường lệ (scale dọc pod, giảm số pod) trong lúc migrate sang Kubernetes làm 17% session dừng đột ngột vì grace period hết trước khi bàn giao xong, kéo theo sự cố voice hơn 3 giờ. Sửa: **admission webhook** từ chối scale-down khi pod chưa bàn giao xong. [[discord-2026-voice-outage]]
- **2026 · Coinbase:** thay đổi cấu hình qua pipeline chuẩn, đã review, nhưng trùng tên resource nên sửa nhầm ingress gateway; khắc phục bằng guardrail chặn trùng tên lúc deploy và tách công cụ deploy khỏi hạ tầng nó quản lý. [[coinbase-2026-postmortem-thang-7]]
- **2026 · Neon:** mỗi thay đổi có điểm **risk = xác suất × tác động**; điểm càng cao càng qua nhiều kiểm tra ở design (premortem), build (load/failure test, kiểm rollback), release (ramp theo bậc, chủ tính năng theo dõi SLO, readiness review), operate (bàn giao, diễn tập on-call). [[neon-2026-cai-thien-do-tin-cay]]
- **2026 · Railway:** thay đổi cấu hình CDN lên toàn cầu trong vài phút gây rò dữ liệu giữa user; sau đó **rollout CDN chia shard trong nhiều giờ** và thêm test hành vi cache trước production. [[railway-2026-su-co-cache-du-lieu-user]]
- **2026 · Trigger.dev:** feature flag thử trên một tổ chức test (không có biến Sensitive) rồi bật toàn cục; tính năng mới **gỡ một hành vi đang vô tình che bug** ở một đường sync khác. Sau đó: test theo toàn bộ đường đi với dữ liệu biên, gộp quy tắc của các đường code trùng chức năng, bảo vệ phía nhận. [[triggerdev-2026-su-co-vercel-env]]
- **2026 · Redpanda:** rolling restart cụm có trạng thái: health check toàn cụm không đủ (broker có thể giữ replica in-sync duy nhất; pod Ready trước khi bắt kịp replica). **Pre-restart probe** hỏi chính broker có an toàn không, **post-restart probe** chờ lấy lại đủ replica mới sang pod sau; probe lỗi thì hoãn (fail closed). [[redpanda-2026-stretch-cluster]]

## Các lựa chọn và đánh đổi
| Kỹ thuật | Ví dụ | Giới hạn thiệt hại bằng cách | Cái giá |
|---|---|---|---|
| Feature flag runtime | Twitter Decider, Slack "light mode" ([[slack-2018-workspace-preferences-eav]]) | Tách deploy khỏi release; tắt ngay khi lỗi | Thêm trạng thái; flag cập nhật lệch giờ giữa các service ([[grab-2024-migrate-streaming]]) |
| Canary nhiều tầng | GitHub 2%/20%, Discord một node | Lỗi chỉ chạm một phần nhỏ trước | Lỗi cần nhiều traffic mới lộ thì vẫn lọt tầng nhỏ |
| Tăng dần theo tải tuyệt đối | Grab RPS | Không vượt sức chứa downstream | Phải biết tải của từng phần |
| Shadow traffic | Grab, Figma, Shopify | Kiểm chứng trên production mà user không thấy | Lệnh ghi cần cơ chế riêng |
| Rollout theo tenant/pod | Shopify từng pod ([[shopify-2026-redis-sang-mysql]]) | Khách nhỏ chịu rủi ro trước, khách lớn sau | Phải có kiến trúc cô lập tenant |
| Guard rail tự động trong nền tảng | Discord admission webhook | Chặn thay đổi nguy hiểm trước khi chạy | Phải biết trước bất biến nào cần giữ |

## Quy tắc rút ra
1. **Tách deploy (đưa code lên) khỏi release (bật cho user).** Twitter làm việc này từ 2013.
2. **Tăng dần và có cổng kiểm tra giữa các bước**, mỗi bước rollback được (GitHub, Grab).
3. **Thay đổi cấu hình và hạ tầng cũng là deploy**, cũng cần canary và guard rail. Sự cố Discord 2026 bắt đầu từ một PR đổi số pod.
4. **Quy trình phụ thuộc con người không scale theo số người** (GitHub: gấp đôi developer thì chatops vỡ).
5. Các tham số an toàn (rate limit, grace period) phải được xem lại khi topology đổi (Discord: VM → Kubernetes).
6. **Rollback tự động dựa trên metric** là tầng tiếp theo sau canary (Monzo 2022). Cloudflare 2025 nói rằng thiếu nó thì đợt sập thứ hai đã xảy ra.
7. **Schema migration là deploy**: đặt `lock_timeout` để thà huỷ deploy còn hơn làm sập app (GoCardless).
8. **Vá trong lúc sự cố có thể làm tệ hơn; revert thường an toàn hơn** (Cloudflare 2025).
9. Kiểm chứng nặng nên đặt ở CD (staging + canary analysis), không chặn hết ở trước merge (Airbnb ~2020).
10. **Cấu hình edge/CDN có bán kính toàn cầu**: rollout theo shard trong nhiều giờ chứ không vài phút (Railway 2026).
11. **Thử trên tổ chức test chỉ có giá trị khi dữ liệu test phủ các trường hợp biên của dữ liệu thật** (Trigger.dev 2026: không có biến Sensitive thì test vẫn qua).
12. **Nâng cấp managed tự động là một deploy mình không kiểm soát**: cần cảnh báo trên chỉ số nội tại của dịch vụ đó để thấy sớm (Trigger.dev 2026, ClickHouse).
13. **Ma sát trong quy trình đẩy engineer gom thay đổi thành bản lớn**; chuyển kiểm soát từ người phê duyệt sang guardrail tự động trong pipeline và công cụ (Monzo 2022: một review, hơn 100 deploy/ngày). Không đặt mục tiêu cho số deploy hay số rollback.
14. **Blue-green cần chuẩn bị cả phía hạ tầng**: làm ấm load balancer, green không nhỏ hơn blue, lưu metadata để rollback muộn khi stack cũ đã bị hạ về 0 (Dream11 2022).
15. **Rolling restart hệ có trạng thái phải hỏi trạng thái replica thật của từng node**, chờ bắt kịp rồi mới sang node sau, không chắc thì dừng (Redpanda 2026); Ready của Kubernetes không biết điều đó.
16. **Rollout thay đổi nền tảng theo ba trục**: độ quan trọng (tier), môi trường (non-prod trước), vị trí (từng zone), kèm tự revert theo tín hiệu (Uber 2025); PDB đặt sai có thể chặn mọi bảo trì (Gojek 2020).
17. **Các thành phần cơ bản của deploy an toàn trên fleet đã có từ trước 2014:** rolling theo phần, chia đều theo data center, ngưỡng tự dừng theo số máy lỗi, rollback thì sửa máy lỗi trước, lịch sử phiên bản theo từng máy (Amazon Apollo). [[amazon-2014-apollo-deployment]]
18. **Canary và benchmark chỉ bắt được lỗi mà chúng đo:** lỗi làm giảm chất lượng đầu ra cần kiểm tra chất lượng chạy liên tục trên production, không chỉ trước deploy (Anthropic 2025); canary dùng cùng nguồn metric với giám sát hằng ngày để tự rollback (Achievers 2022). [[anthropic-2025-postmortem-ba-su-co]] [[achievers-2022-observability-phan-2]]
19. Logic chạy bên trong hệ dữ liệu (script, plugin của cụm search) cũng cần canary trên bản sao dữ liệu thật và dark run trước khi nhận traffic. [[tinder-2019-elasticsearch-plugins-phan-1]]
20. Để hệ thống chặn merge khi chưa có build đầy đủ (commit status), thay vì dựa vào kỷ luật; tách build nhanh để lặp khỏi build đủ để merge. [[riotgames-2021-runeterra-cicd]]

## Câu hỏi mở
- Chưa có nguồn về deploy cho mobile/client, nơi không rollback được.
- Chưa có số liệu so sánh tỷ lệ sự cố trước và sau khi áp dụng canary nhiều tầng (GitHub không nêu).
- Liên hệ: [[migration-khong-downtime]], [[nen-tang-noi-bo-cho-service]], [[do-tin-cay-va-multi-region]].
- Liên hệ: [[su-co-va-postmortem]] (giải phẫu các sự cố lớn và bẫy khi khôi phục).
