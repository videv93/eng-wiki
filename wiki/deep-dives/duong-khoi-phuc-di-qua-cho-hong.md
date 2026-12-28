---
type: deep-dive
format: "Bài học xuyên incident + lộ trình đọc"
is_premium: true
written: 2026-12-23
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
concepts: [su-co-va-postmortem, do-tin-cay-va-multi-region, observability-va-monitoring, kiem-thu-do-tin-cay, xu-ly-su-co-va-on-call]
sources: [meta-2021-outage-4-thang-10, slack-2021-su-co-4-1-2021, openai-2024-su-co-12-12, coinbase-2026-postmortem-thang-7, airbnb-2026-monitoring-reliably, gitlab-2020-status-page, gitlab-2019-consul-outage, meta-2015-wedge-fboss-operations, meta-2016-ssh-certificates, meta-2020-zookeeper-twine, meta-2022-belljar, meta-2026-instant-power-loss-storm, github-2026-search-ha-ghes, dropbox-2021-incident-management]
---
# Đường khôi phục đi qua chỗ đang hỏng: monitoring, quyền vào, công cụ deploy và bootstrap (2015–2026)

> **Deep-dive (nội dung trả phí).** Đây là bài tổng hợp của wiki từ mười bốn trang source của Facebook/Meta, GitLab, Slack, OpenAI, GitHub, Airbnb, Coinbase và Dropbox, không phải bản dịch hay tóm tắt một bài nào. Chi tiết lấy từ trang source tương ứng (mỗi trang có link bài gốc). Khung năm đường khôi phục, bảng so sánh, phép tính minh hoạ, checklist và lộ trình đọc là của wiki. Số liệu là theo công ty viết bài, kèm năm.

## Vì sao cần một trang riêng

Phần lớn postmortem trả lời "vì sao nó hỏng". Trang này chỉ hỏi câu thứ hai: **vì sao sửa lâu hơn đáng lẽ**. Trong các nguồn dưới đây, thứ cần để nhìn, vào hay sửa nhiều khi đi qua đúng thành phần đang hỏng. Coinbase nói thẳng: cách sửa đơn giản là deploy lại gateway bản ổn định, nhưng đường tới công cụ deploy đi qua chính gateway đó ([[coinbase-2026-postmortem-thang-7]]).

Trang [[su-co-va-postmortem]] gom incident theo công ty và năm; deep-dive [[loi-nam-im-bi-che]] hỏi vì sao lỗi không lộ sớm; deep-dive [[tai-do-chinh-he-thong-tao-ra]] hỏi tải từ đâu ra. Vài nguồn xuất hiện ở cả hai nơi (OpenAI 2024, GitLab 2019), nhưng ở đây chúng được đọc theo đường khôi phục.

## 1. Khung: năm đường khôi phục

*Khung của wiki; không nguồn nào dùng đủ năm mục này.*

Một incident cần lần lượt năm thứ, và mỗi thứ có dependency riêng:

1. **Thấy**: metric, dashboard, alert.
2. **Báo**: kênh cập nhật cho người dùng và cho nội bộ.
3. **Vào**: network, xác thực, SSH, API quản trị.
4. **Sửa**: công cụ deploy, rollback, đổi config.
5. **Khởi động lại**: thứ tự bootstrap khi nhiều thứ cùng down.

Với mỗi đường, câu hỏi là: **nếu thành phần X hỏng, đường này có còn chạy không?** Sơ đồ kiến trúc thường vẽ request path của sản phẩm, không vẽ năm đường này.

## 2. Năm đường trong các nguồn

| Đường | Chuyện gì xảy ra | Dependency bị lộ | Nguồn |
|---|---|---|---|
| Thấy | Slack, 2021: dashboard và alerting sập giữa lúc điều tra | dashboard chạy khác VPC với database của nó, nên phụ thuộc AWS Transit Gateway đang quá tải | [[slack-2021-su-co-4-1-2021]] |
| Thấy | Airbnb, 2026: metrics platform dựng trên chính Kubernetes và service mesh mà nó quan sát | circular dependency giữa hệ giám sát và hạ tầng | [[airbnb-2026-monitoring-reliably]] |
| Báo | GitLab, 2020: xử lý và công bố incident trong chính GitLab thì người dùng không xem được cập nhật khi GitLab sập | kênh báo nằm trong hệ đang incident | [[gitlab-2020-status-page]] |
| Vào | Facebook, 2021: mất backbone, DNS rút BGP advertisement, công cụ nội bộ chết theo DNS, out-of-band access cũng hỏng | DNS và network chính | [[meta-2021-outage-4-thang-10]] |
| Vào | OpenAI, 2024: muốn gỡ service gây lỗi phải vào control plane đang quá tải | API server | [[openai-2024-su-co-12-12]] |
| Sửa | Coinbase, 2026: không rollback được theo quy trình thường | network của kỹ sư tới công cụ deploy đi qua Istio ingress gateway vừa hỏng | [[coinbase-2026-postmortem-thang-7]] |
| Khởi động lại | Facebook, 2015: service mà FBOSS cần lúc khởi động phải gọi master node trong region | switch nằm dưới network mà service đó cần; mọi switch cùng down thì deadlock | [[meta-2015-wedge-fboss-operations]] |
| Khởi động lại | GitHub Enterprise Server, trước 2026: replica chờ Elasticsearch khoẻ, Elasticsearch chờ replica quay lại | một cluster trải qua cả primary và replica | [[github-2026-search-ha-ghes]] |

## 3. Đọc từng đường

### 3.1. Thấy: monitoring chết cùng thứ nó quan sát

Slack cho biết họ cố giữ công cụ monitoring độc lập với hạ tầng của mình, nhưng dashboard và database của nó nằm ở hai VPC khác nhau, nên đường giữa chúng đi qua Transit Gateway. Khi mất dashboard, người điều tra vẫn còn console nội bộ, CLI, log, và truy vấn thẳng metric backend. Bản sửa là chạy dashboard cùng VPC với database ([[slack-2021-su-co-4-1-2021]]).

Airbnb tách ba thứ, mỗi thứ một mức ([[airbnb-2026-monitoring-reliably]]):

1. Compute chạy trên cluster Kubernetes riêng, nhưng vẫn do team Cloud vận hành.
2. Network đi qua tầng ingress Envoy riêng, không đi qua service mesh.
3. Một bộ Prometheus ở AZ khác giám sát stack observability, và một dead man's switch qua AWS SNS và CloudWatch page on-call khi tín hiệu "luôn bắn" im lặng.

Điểm đáng chú ý là Airbnb **không** tự vận hành toàn bộ: tự chạy Kubernetes bị loại vì quá nặng cho một team nhỏ.

Phụ thuộc ở đường này cũng làm tự động hoá đi sai. Ở Slack, autoscaler scale xuống vì CPU thấp (thread đang chờ network), trong lúc kỹ sư đang SSH vào instance để điều tra vì thiếu dashboard; nhiều phiên SSH bị cắt ngang khi instance bị thu hồi ([[slack-2021-su-co-4-1-2021]]).

### 3.2. Báo: kênh công bố phải sống khi sản phẩm chết

GitLab từng xử lý incident trong issue của một project công khai. Bài 2020 nêu bốn cái hại, gồm việc dồn thêm tải vào instance đúng lúc khó khăn và không xem được cập nhật khi chính GitLab sập. Thiết kế Status Page: background job biến nội dung issue thành JSON, đẩy lên object storage, frontend là app tĩnh riêng. Họ chỉ hỗ trợ Amazon S3 vì GitLab.com chạy trên Google Cloud ([[gitlab-2020-status-page]]). Người xử lý vẫn viết ở chỗ đang làm việc; chỉ đường **đọc** của người ngoài được tách.

### 3.3. Vào: quyền truy cập khẩn cấp

Facebook 2021 là ca nặng nhất trong bộ nguồn này ([[meta-2021-outage-4-thang-10]]):

1. Một lệnh bảo trì cắt mọi kết nối backbone; tool audit có bug nên không chặn.
2. DNS server tự rút BGP advertisement vì không nói chuyện được với data center, đúng theo thiết kế.
3. Công cụ nội bộ để điều tra hỏng theo DNS; cả đường network chính lẫn out-of-band đều down.
4. Kỹ sư phải tới tận data center, nơi được thiết kế khó vào và khó sửa router.

Theo Facebook, việc hardening chống truy cập trái phép đã làm khôi phục chậm, và họ cho rằng đánh đổi đó đáng: an toàn hằng ngày cao hơn đổi lấy khôi phục chậm hơn ở một sự kiện hiếm.

Năm năm trước đó, Facebook đã viết về một quyết định theo cùng logic: central authentication (LDAP, Kerberos) là single point of failure, kể cả khi chính incident làm nó sập. Vì vậy production chỉ dùng local account và `sshd` tự kiểm certificate do CA nội bộ ký ([[meta-2016-ssh-certificates]]). Cái giá theo bài: `utmp`/`wtmp` mất tác dụng nên phải dựng accounting riêng, và CA trở thành thứ phải giữ rất kỹ. Bài này không nói gì về incident 2021; thiết kế đó bảo vệ **xác thực**, còn năm 2021 mất là **network** tới máy. Đặt hai bài cạnh nhau (nhận định của wiki) cho thấy gỡ một dependency trên đường vào không làm cả đường đó độc lập.

OpenAI bị "lock ngoài" theo kiểu khác: API server quá tải bởi chính service cần gỡ. Họ chạy song song ba hướng (thu nhỏ cluster, chặn network tới API quản trị, tăng tài nguyên API server), và sau incident cam kết làm break-glass vào API server ([[openai-2024-su-co-12-12]]). Ở GitLab 2019, trong lúc chuẩn bị restart đồng loạt, đội phát hiện một server Consul trông như "treo" thực ra do `sshguard` chặn bastion khi quá nhiều người SSH cùng lúc ([[gitlab-2019-consul-outage]]).

### 3.4. Sửa: công cụ deploy

Ở Coinbase, gateway hỏng lúc 12:37 và phục hồi lúc 13:20 (14/7/2026, giờ ET). Rollback thường không dùng được; đường break-glass là gọi tay workflow rollback trong cloud provider bằng quyền đặc quyền cấp just-in-time, chạy được nhưng kiểm tra quyền và thủ tục tốn thêm thời gian. Ba việc khắc phục: chặn trùng tên resource lúc deploy, tăng độ dư giữa công cụ deploy và hạ tầng nó quản lý, và diễn tập định kỳ đường break-glass ([[coinbase-2026-postmortem-thang-7]]).

Công cụ sửa có thể còn đó mà vẫn không hợp hình dạng của bản sửa. Ở GitLab, mọi phương án đều cần restart 255 trong 271 server cùng lúc, còn Chef, `knife ssh` và ansible được thiết kế cho rollout dần. Họ đẩy trước lệnh `at` tới mọi máy và diễn tập ở môi trường disaster recovery ([[gitlab-2019-consul-outage]]).

### 3.5. Khởi động lại: thứ tự mà không ai viết ra

Circular dependency lúc bootstrap khó thấy vì khi hệ đang chạy, mọi thứ đã lên sẵn. Meta mô tả ba công cụ qua ba bài, ở ba thời điểm:

- **Facebook, 2020:** ZooKeeper là metadata store cho chính Twine scheduler, service discovery, config và phân phối package. Khi chuyển nó lên chạy trên Twine, Facebook chỉ làm lối thoát cho **số ít ensemble nền**: điều khiển thẳng agent trên máy khi scheduler chết, config tĩnh đóng gói lúc build, tool recovery dùng IP thô, virtual IP cố định quảng bá qua BGP. Runbook recovery được test trong môi trường gần như không có hạ tầng Facebook cho mọi release candidate ([[meta-2020-zookeeper-twine]]).
- **Meta, 2022 (BellJar):** thay vì hỏi "mất Bar thì Foo ra sao", hỏi "Foo cần tối thiểu gì để lên khoẻ". Môi trường test blackhole mọi interface, service owner mở lại theo allowlist, runbook chạy thành test trong CI/CD. Bài kể các dependency lạ: nâng Python 2 lên 3 làm tool khôi phục phụ thuộc một service ít ai biết; kiểm tra quyền làm tool khẩn cấp phụ thuộc web front end ([[meta-2022-belljar]]).
- **Meta, 2026:** để chịu được mất điện tức thì cả region, test BellJar phát hiện dependency lúc khởi động trước khi lên production, cộng một recovery kit riêng cho control plane Twine khi vẫn lọt vòng lặp. Họ cũng gặp "boomerang": tín hiệu toàn region dùng để tắt service lại tắt luôn control plane, nên cho control plane bỏ qua tín hiệu shutdown liên quan tới điện ([[meta-2026-instant-power-loss-storm]]).

## 4. Ba nhận xét xuyên nguồn

*Nhận định của wiki.*

**4.1. Cơ chế đúng thiết kế vẫn có thể chống lại người khôi phục.** DNS của Facebook rút advertisement là hành vi có chủ đích khi network không khoẻ ([[meta-2021-outage-4-thang-10]]). Autoscaler của Slack scale xuống đúng theo CPU ([[slack-2021-su-co-4-1-2021]]). Tín hiệu shutdown của Meta tắt đúng thứ nó được lệnh tắt ([[meta-2026-instant-power-loss-storm]]). `sshguard` của GitLab chặn đúng một đợt SSH dồn dập ([[gitlab-2019-consul-outage]]). Mỗi cơ chế tự động cần được hỏi: nó làm gì khi chính đội vận hành đang cố sửa?

**4.2. Dependency ẩn thường đi vào qua thứ nhỏ.** Một VPC khác ([[slack-2021-su-co-4-1-2021]]), một library logging làm tool container dừng bằng SIGABRT ([[meta-2022-belljar]]), DNS cho service discovery nối data plane với control plane ([[openai-2024-su-co-12-12]]). Meta cũng ghi nhận cache và fallback che mất RPC, và recovery graph khác với quan hệ runtime thấy qua distributed tracing, nên tracing không thay được test này ([[meta-2022-belljar]]).

**4.3. Cô lập có chọn lọc, không phải toàn bộ.** Airbnb dùng lại compute, chỉ tự giữ network ([[airbnb-2026-monitoring-reliably]]). Facebook chỉ làm lối thoát cho vài ensemble nền, vì giữ cả code tự viết lẫn Twine là giữ hai hệ ([[meta-2020-zookeeper-twine]]). BellJar xuất phát từ việc tự viết lại mọi thứ để cô lập hoàn toàn là phi thực tế ([[meta-2022-belljar]]). Câu hỏi đúng không phải "đã độc lập chưa" mà là "độc lập với **lỗi nào**".

## 5. Phép tính minh hoạ

*Minh hoạ của wiki; các xác suất là giả định, không lấy từ bài nào.*

Giả sử sản phẩm và dashboard mỗi cái down 0,1% thời gian. Nếu hai lỗi độc lập, xác suất cả hai cùng down là 0,1% × 0,1% = 0,0001%: gần như không bao giờ. Nếu dashboard cần một thành phần của sản phẩm, thì khi thành phần đó hỏng, dashboard down với xác suất 100%. Con số uptime của riêng dashboard không đổi, nhưng nó sai đúng vào lúc cần. Vì vậy chỉ số cần hỏi là **xác suất đường khôi phục còn chạy, với điều kiện hệ đã hỏng**, không phải uptime trung bình.

Về ngân sách thời gian: Dropbox đặt mục tiêu nội bộ 99,95% (khoảng 21 phút down mỗi tháng, 2021) và hỏi mỗi team kịch bản nào cần hơn 20 phút để giảm thiểu ([[dropbox-2021-incident-management]]). Đặt cạnh khoảng 50 phút của Coinbase ([[coinbase-2026-postmortem-thang-7]]), một incident như thế tiêu hơn hai tháng ngân sách của một mục tiêu kiểu đó. Hai công ty khác nhau; phép so chỉ để thấy vài phút ma sát ở đường sửa có trọng lượng.

## 6. Checklist cho team của bạn

*Của wiki, rút từ các nguồn trên; thứ tự là thứ tự nên làm.*

1. **Với mỗi thành phần dùng chung lớn** (gateway, DNS, central auth, network nối VPC, orchestrator), viết ra cái gì trong năm đường ở phần 1 đi qua nó ([[coinbase-2026-postmortem-thang-7]], [[slack-2021-su-co-4-1-2021]]).
2. **Đặt dashboard và database của nó cùng một miền lỗi**, và thêm một dead man's switch chạy ngoài hạ tầng đang được giám sát ([[slack-2021-su-co-4-1-2021]], [[airbnb-2026-monitoring-reliably]]).
3. **Đặt status page ngoài nhà cung cấp chính**, nội dung tĩnh ([[gitlab-2020-status-page]]).
4. **Kiểm đường vào khi DNS và central auth đều mất**: có credential và địa chỉ nào dùng được không ([[meta-2016-ssh-certificates]], [[meta-2022-belljar]]).
5. **Diễn tập break-glass**, đo thời gian từ lúc quyết định tới lúc lệnh chạy, gồm cả bước xin quyền ([[coinbase-2026-postmortem-thang-7]]).
6. **Liệt kê tác nhân tự động có thể chen vào** một thao tác khẩn cấp (autoscaler, chặn SSH, failover, config management) và cách tạm dừng chúng ([[slack-2021-su-co-4-1-2021]], [[gitlab-2019-consul-outage]]).
7. **Chạy runbook recovery trong môi trường trống**, không phải chỉ đọc lại nó ([[meta-2020-zookeeper-twine]], [[meta-2022-belljar]]).
8. **Chuẩn bị cách bật lại từ từ.** Facebook lo bật ồ ạt làm hỏng điện và cache, và dùng kinh nghiệm từ storm drill ([[meta-2021-outage-4-thang-10]]).

Cái giá cần tính trước (theo các bài): lối thoát và test recovery của ZooKeeper phải được xây riêng ([[meta-2020-zookeeper-twine]]); BellJar tốn nhiều công để môi trường test hỏng đúng theo cách tệ nhất, cộng tool chung cho tình huống khẩn cấp ([[meta-2022-belljar]]); hardening làm khôi phục chậm hơn, đổi lấy an toàn hằng ngày ([[meta-2021-outage-4-thang-10]]); tự vận hành cả compute lẫn network cho observability bị Airbnb coi là quá nặng nên chỉ giữ network ([[airbnb-2026-monitoring-reliably]]). Các bài không nêu chi phí bằng tiền hay số giờ công của những việc này.

Với team nhỏ (nhận định của wiki): mục 1, 5 và 6 chủ yếu là việc rà soát và diễn tập, không cần dựng hệ mới. Một môi trường kiểu BellJar thì không nên là bước đầu tiên.

## 7. Lộ trình đọc

1. [[coinbase-2026-postmortem-thang-7]]: ca gọn nhất; một thay đổi, một gateway, một công cụ deploy đi qua nó.
2. [[slack-2021-su-co-4-1-2021]]: mất dashboard giữa incident, và tự động hoá làm tệ thêm.
3. [[gitlab-2020-status-page]] → [[airbnb-2026-monitoring-reliably]]: tách đường báo và đường thấy bằng thiết kế.
4. [[meta-2021-outage-4-thang-10]] → [[meta-2016-ssh-certificates]]: đường vào, và đánh đổi giữa bảo mật với tốc độ khôi phục.
5. [[openai-2024-su-co-12-12]] → [[gitlab-2019-consul-outage]]: khi công cụ có sẵn không với tới được hoặc không đúng hình dạng của bản sửa.
6. [[meta-2015-wedge-fboss-operations]] → [[github-2026-search-ha-ghes]]: hai vòng phụ thuộc nhỏ, dễ hình dung.
7. [[meta-2020-zookeeper-twine]] → [[meta-2022-belljar]] → [[meta-2026-instant-power-loss-storm]]: từ lối thoát cho một service tới kiểm recoverability của cả region. Đọc cuối.

## Câu hỏi mở

- Các nguồn gần như không tách thời gian bị mất do đường khôi phục khỏi tổng thời gian incident, nên chưa biết phần này lớn bao nhiêu.
- Facebook 2021 coi đánh đổi bảo mật lấy tốc độ khôi phục là đáng; Coinbase 2026 muốn break-glass nhanh hơn. Hai bài nói về hai hệ và hai mức rủi ro khác nhau; chưa nguồn nào đưa tiêu chí chọn mức ma sát.
- BellJar cho kết quả đúng/sai trên từng service; bài không nêu số dependency vòng tìm được, nên chưa đánh giá được lợi ích so với cái giá.
- Bộ nguồn nghiêng về công ty lớn tự vận hành hạ tầng. Wiki chưa có nguồn trong bộ này kể về đường khôi phục của một team chạy hoàn toàn trên dịch vụ managed.

## Liên hệ

- Concept: [[su-co-va-postmortem]] · [[do-tin-cay-va-multi-region]] · [[observability-va-monitoring]] · [[kiem-thu-do-tin-cay]] · [[xu-ly-su-co-va-on-call]]
- Đọc cùng: [[loi-nam-im-bi-che]] · [[tai-do-chinh-he-thong-tao-ra]] · Lộ trình tổng: [[overview]]

## Nguồn và ghi công

Mười bốn nguồn là bài trên blog engineering hoặc trang postmortem của chính các công ty; bài của Dropbox chỉ dùng cho mục tiêu thời gian ở phần 5. Wiki chỉ dẫn lại ý chính bằng lời của mình. Đọc bài gốc để có đầy đủ ngữ cảnh.

| Năm | Công ty | Trang wiki | Bài gốc |
|---|---|---|---|
| 2015 | Facebook | [[meta-2015-wedge-fboss-operations]] | [Open networking advances with Wedge and FBOSS](https://engineering.fb.com/2015/11/19/data-center-engineering/open-networking-advances-with-wedge-and-fboss/) |
| 2016 | Facebook | [[meta-2016-ssh-certificates]] | [Scalable and secure access with SSH](https://engineering.fb.com/2016/09/12/security/scalable-and-secure-access-with-ssh/) |
| 2019 | GitLab | [[gitlab-2019-consul-outage]] | [The Consul outage that never happened](https://about.gitlab.com/blog/the-consul-outage-that-never-happened/) |
| 2020 | Facebook | [[meta-2020-zookeeper-twine]] | [Containerizing ZooKeeper with Twine](https://engineering.fb.com/2020/08/31/developer-tools/zookeeper-twine/) |
| 2020 | GitLab | [[gitlab-2020-status-page]] | [How we built Status Page](https://about.gitlab.com/blog/how-we-built-status-page-mvc/) |
| 2021 | Slack | [[slack-2021-su-co-4-1-2021]] | [Slack's Outage on January 4th 2021](https://slack.engineering/slacks-outage-on-january-4th-2021/) |
| 2021 | Dropbox | [[dropbox-2021-incident-management]] | [Lessons learned in incident management](https://dropbox.tech/infrastructure/lessons-learned-in-incident-management) |
| 2021 | Facebook | [[meta-2021-outage-4-thang-10]] | [More details about the October 4 outage](https://engineering.fb.com/2021/10/05/networking-traffic/outage-details/) |
| 2022 | Meta | [[meta-2022-belljar]] | [BellJar: A new framework for testing system recoverability at scale](https://engineering.fb.com/2022/05/05/developer-tools/belljar/) |
| 2024 | OpenAI | [[openai-2024-su-co-12-12]] | [API, ChatGPT & Sora Facing Issues (incident write-up)](https://status.openai.com/incidents/ctrsv3lwd797/write-up) |
| 2026 | Airbnb | [[airbnb-2026-monitoring-reliably]] | [Monitoring Reliably at Scale](https://airbnb.tech/infrastructure/monitoring-reliably-at-scale/) |
| 2026 | Coinbase | [[coinbase-2026-postmortem-thang-7]] | [A postmortem of our July 14, 2026 incident](https://www.coinbase.com/blog/a-postmortem-of-our-july-14-2026-incident) |
| 2026 | GitHub | [[github-2026-search-ha-ghes]] | [How we rebuilt the search architecture for high availability in GitHub Enterprise Server](https://github.blog/engineering/architecture-optimization/how-we-rebuilt-the-search-architecture-for-high-availability-in-github-enterprise-server/) |
| 2026 | Meta | [[meta-2026-instant-power-loss-storm]] | [Lights Out, Systems On: Validating Instant Power Loss Readiness](https://engineering.fb.com/2026/06/03/data-center-engineering/lights-out-systems-on-validating-instant-power-loss-readiness/) |
