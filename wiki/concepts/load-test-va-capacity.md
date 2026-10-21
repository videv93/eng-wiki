---
type: concept
name: Load test và kiểm chứng capacity
sources: [whatsapp-2014-kien-truc-erlang, hotstar-2018-ec2-spot, hotstar-2019-pubsub-50m-ket-noi, miro-2020-load-test-dang-tin, miro-2020-ha-tang-load-test, tinder-2020-ultimate-load-test, riotgames-2020-load-test-valorant, dream11-2021-scale-in-scale-out, dream11-2021-torque-performance-testing, achievers-2023-load-test-kubernetes-phan-1, achievers-2023-load-test-kubernetes-phan-2, netflix-2013-scryer-predictive-autoscaling, airbnb-2026-replay-database-workload, stackoverflow-2025-site-public-len-cloud, linkedin-2018-dynamometer-hdfs, linkedin-2019-automated-load-testing, linkedin-2021-yarn-10k-nodes, linkedin-2021-capacity-analyzer, optiver-2026-ci-visibility]
---
# Load test và kiểm chứng capacity

## Bài toán
Trước một mốc tải chưa từng gặp (ra mắt game, tính năng mới gửi push toàn quốc, mùa giải, tăng trưởng nhanh), cần biết hệ chịu được bao nhiêu, cái gì gãy trước, và cần bao nhiêu máy. Test từng service riêng không đủ vì một thao tác của user kéo theo chuỗi gọi qua nhiều service và tải dồn vào các service dùng chung ở downstream. Bài toán gồm: tạo đủ tải giống thật (kịch bản, dữ liệu, bộ sinh tải hàng trăm máy), chọn nơi chạy (môi trường thu nhỏ, bản sao production, hay chính production), đặt tiêu chí qua/không qua, và biến kết quả thành cấu hình scale cho ngày thật.

Trang này nói về **tải và capacity**. Gây lỗi có chủ đích (chaos, fault injection, mô phỏng) ở [[kiem-thu-do-tin-cay]]; scale theo lịch và autoscaling ở [[tu-dong-hoa-van-hanh]] và [[chi-phi-ha-tang]]; đỉnh tải do chính hệ thống tạo ra ở [[hot-partition-va-thundering-herd]].

## Diễn tiến theo thời gian
- **2011→2014 · WhatsApp (qua HighScalability):** tải tổng hợp gần như vô dụng ở quy mô hàng triệu kết nối mỗi máy (không tái tạo được hành vi theo nước, thiết bị, sự kiện); thay bằng rẽ traffic production sang hệ riêng và dồn DNS để một máy nhận gấp đôi, gấp ba tải. [[whatsapp-2014-kien-truc-erlang]]
- **2013 · Netflix (Scryer):** capacity dự đoán thay cho chỉ phản ứng: traffic streaming có chu kỳ ngày/tuần rõ và instance khởi động mất 10–45 phút, nên đặt lịch scale theo dự đoán, giữ autoscale phản ứng cho đột biến. Theo Netflix: hiệu năng, availability tốt hơn và giảm chi phí EC2. [[netflix-2013-scryer-predictive-autoscaling]]
- **2013→2019 · LinkedIn:** load test hằng ngày bằng traffic thật: offline bucket Stickyrouting ở các DC khác để dồn traffic vào DC cần đo. Làm tay mất 2–3 giờ/ngày → tự động ba giai đoạn (75%, 90%, rồi tiến trong cửa sổ watermark), query metric dày hơn để bù trễ pipeline, có pause/terminate. [[linkedin-2019-automated-load-testing]]
- **2015→2018 · LinkedIn (Dynamometer):** sau sự cố 3/2015 (thêm 500 máy, NameNode chậm hai bậc vì một hồi quy upstream), dựng cụm HDFS giả lập bằng dưới 5% phần cứng: NameNode thật nạp FsImage production, DataNode giả chỉ có metadata block, phát lại audit log (chia theo IP nguồn để giữ thứ tự); dùng trước mỗi lần nâng cấp, xác nhận non-fair lock. [[linkedin-2018-dynamometer-hdfs]]
- **2018 · Hotstar:** load test cỡ IPL dùng hơn 500 máy CPU lớn chạy 4 giờ; máy sinh tải không giữ trạng thái nên chạy Spot, tiết kiệm 75–80%. [[hotstar-2018-ec2-spot]]
- **2019 · Hotstar:** chọn broker pub/sub cho 50 triệu kết nối bằng tiêu chí đặt trước (đủ kết nối, latency trung bình dưới 1 giây và không tăng dần, số tin nhận đủ), tìm trần một node rồi mới lên cụm; load test lộ ra trần của chính load balancer (ELB rớt kết nối từ khoảng 500.000, phải pre-warm). [[hotstar-2019-pubsub-50m-ket-noi]]
- **2019 · Tinder:** Swipe Night (6/10/2019) mở cho cả nước cùng lúc, kèm push toàn quốc; autoscaler phản ứng không kịp đỉnh nhọn. Mục tiêu 3 lần traffic thường: môi trường 1/30 production tắt autoscaler Dynamo để lộ điểm yếu, test từng service rồi test riêng downstream dùng chung; đường dữ liệu mới thử bằng traffic production có kill switch, tăng 1% → 100%; diễn tập cuối bằng push thật trong 5 phút lộ ra autoscaler Dynamo mất 10 phút để phản ứng. [[tinder-2020-ultimate-load-test]]
- **2019→2020 · Miro:** ở mốc 12.000 user đồng thời, đúng lúc bản load test đầu chạy thì production sập hai giờ; chuyển sang hạ tầng load test thường trực. Một test lớn trên bản sao mạnh hơn production, kịch bản dựng từ metric production (phân bố board, tỉ lệ sửa/xem, số lần gọi DB theo model), dữ liệu tạo qua API như user thật; bộ sinh tải nhúng chính client thật vào JMeter (730 luồng mỗi máy, 69 máy Spot cho 50.000 user). Từ test lớn sinh ra test DB bằng `pgreplay` và test thoái hoá cho mỗi release. [[miro-2020-load-test-dang-tin]]
- **2019→2021 · LinkedIn (YARN):** DynoYARN chạy cụm YARN giả trong YARN (1.200 node giả trên 8 máy) phát lại audit log nhân 1,5–2 lần: p95 chờ dưới 10 phút giữ được tới khoảng 11.000 node, từ đó tính ra còn bao lâu trước khi phải chia cụm (Robin). [[linkedin-2021-yarn-10k-nodes]]
- **2020 · Miro:** khoảng 100 máy sinh tải và 150 máy service mỗi lần; dùng cùng Terraform/Ansible và autoscale như production, nên test cho biết capacity cần ở mức user chưa từng gặp; monitoring của test là monitoring của production, nên test kiểm luôn observability. [[miro-2020-ha-tang-load-test]]
- **2020 · Riot Games:** VALORANT cần 2 triệu người đồng thời mỗi shard khi mới thử với khoảng 100. Harness Go giả lập người chơi (vòng polling nền + scenario + pool theo tốc độ đăng nhập), game server giả hơn 500 trận mỗi core; bắt đầu 1.000 người, sửa hết rồi gấp đôi; lần 2 triệu đầu tiên đạt khi còn chưa tới hai tuần trước ra mắt. Load test đòi hỏi chia dữ liệu theo service rồi 64 bảng theo hash người chơi, chia việc nền thành 256 phần trong Redis. [[riotgames-2020-load-test-valorant]]
- **2020→2021 · Dream11:** IPL 2020 hơn 5,5 triệu user đồng thời. Torque gom test tải thành code (Gatling), chạy qua Jenkins, tự dựng máy sinh tải và chia dữ liệu duy nhất cho từng generator (khoá Redis, S3, Lambda/Spark); hơn 50 service quan trọng benchmark ở 5 lần tải thường. Game day theo mức concurrency dự báo cho ra các "bậc" scale đã kiểm chứng. [[dream11-2021-torque-performance-testing]] [[dream11-2021-scale-in-scale-out]]
- **2021 · LinkedIn (Capacity Analyzer):** traffic tăng đột biến làm load test trượt; công cụ chấm mức hồi quy từng service theo Site QPS và call graph, tỉ lệ qua load test lên trên 95%, sự cố do thiếu capacity giảm 73%. [[linkedin-2021-capacity-analyzer]]
- **2023 · Achievers:** framework k6 trên cụm Kubernetes riêng nằm ngoài mạng ứng dụng; ngưỡng qua/không qua suy ra từ SLO (SLO 99% thì lỗi trong test không quá 1%). Nút thắt tìm được: gRPC không cân tải theo request, Cloud NAT của chính bộ sinh tải, lock trong connector DB dùng chung, Redis OOM, dải IP pod giới hạn số node. Throughput gấp 4, đủ để một region gánh failover. [[achievers-2023-load-test-kubernetes-phan-1]] [[achievers-2023-load-test-kubernetes-phan-2]]
- **2025 · Stack Overflow:** lần đầu load test site public trước khi lên cloud, vì app giả định phản hồi dưới 30 ms; môi trường giống production dựng bằng Terraform, mỗi vòng sửa chỗ chậm mà data center che đi, tới khi request/giây vượt xa mức ở data center. [[stackoverflow-2025-site-public-len-cloud]]
- **2026 · Airbnb:** load test DB bằng **replay traffic production đã capture** ở 2× hay theo QPS mục tiêu thay cho sysbench; worker hàng nghìn instance cùng một giờ xuất phát cho mỗi batch để giữ độ đồng thời gốc. Một cụm lớn khi tăng 80% traffic ghi thì commit latency từ khoảng 6 lên 34 ms. Có công cụ tự phục vụ, dùng cả để tìm cụm dư. [[airbnb-2026-replay-database-workload]]
- **2026 · Optiver:** runner CI gắn phần cứng (FPGA, bare metal) không thể thêm nhanh; lập kế hoạch capacity bằng dữ liệu queue time (p90), utilisation theo lớp phần cứng và mẫu tải trong ngày (đỉnh giờ trưa, đêm là job theo lịch). [[optiver-2026-ci-visibility]]

## Các lựa chọn và đánh đổi
| Lựa chọn | Được | Mất | Nguồn |
|---|---|---|---|
| Môi trường thu nhỏ (1/30) | Rẻ; tắt autoscaler để lộ điểm yếu | Không thấy lỗi tỉ lệ theo quy mô; phải suy ra cho production | [[tinder-2020-ultimate-load-test]] |
| Bản sao lớn hơn production | Thấy trần thật của mọi khối cùng lúc; phủ tương tác không lường trước | Đắt nhất | [[miro-2020-load-test-dang-tin]] |
| Traffic production (rẽ nhánh, dồn tải, fire-and-forget) | Tải và hành vi thật | Phải chặn tác dụng phụ; cần kill switch và tăng theo bậc | [[whatsapp-2014-kien-truc-erlang]], [[tinder-2020-ultimate-load-test]] |
| Client thật trong bộ sinh tải | Giống thật, ít phải viết lại | Nặng: bộ sinh tải thành nút thắt | [[miro-2020-load-test-dang-tin]] |
| Client giả lập chỉ ở ranh giới cần kiểm | Một máy giả lập 10.000 người; phần đắt (render, gameplay) thay bằng bản giả | Phải tự giữ cho giống client thật (polling nền) | [[riotgames-2020-load-test-valorant]] |
| Test như code, chạy qua CI/Jenkins | Ai cũng chạy được; tái dùng cho nhiều mô hình tải | Phải đầu tư điều phối (dữ liệu, máy) | [[dream11-2021-torque-performance-testing]], [[achievers-2023-load-test-kubernetes-phan-1]] |
| Diễn tập bằng sự kiện thật (push toàn quốc) | Kiểm đỉnh nhọn và tốc độ autoscaler | Rủi ro cho user thật; cần người trực | [[tinder-2020-ultimate-load-test]] |

## Quy tắc rút ra
1. **Đặt tiêu chí qua/không qua trước khi chạy, tốt nhất suy ra từ SLO;** "qua" nghĩa là mọi metric trong ngưỡng suốt thời gian test, kể cả latency không tăng dần. [[achievers-2023-load-test-kubernetes-phan-1]] [[riotgames-2020-load-test-valorant]] [[hotstar-2019-pubsub-50m-ket-noi]]
2. **Hiệu chỉnh kịch bản theo tải lên server, không theo analytics sử dụng;** phần lớn user bình thường, vài user "phá hoại" như account lớn thật. Dữ liệu test là một phần của kịch bản. [[miro-2020-load-test-dang-tin]]
3. **Test từng service rồi test theo tổng tải ở downstream dùng chung,** vì test riêng chỉ đẩy một phần tải vào chúng. [[tinder-2020-ultimate-load-test]]
4. **Tăng theo bậc (gấp đôi), sửa hết ở mỗi bậc rồi mới lên.** [[riotgames-2020-load-test-valorant]] [[tinder-2020-ultimate-load-test]]
5. **Kiểm bộ sinh tải trước khi kết luận về hệ thống:** NAT, số luồng mỗi máy, code tuỳ biến trong công cụ đều có thể là nút thắt. [[achievers-2023-load-test-kubernetes-phan-2]] [[miro-2020-load-test-dang-tin]]
6. **Nút thắt thường nằm ở mặc định của nền tảng** (cân tải theo kết nối, dải IP, ELB chưa pre-warm, autoscaler 10 phút), không ở code nghiệp vụ. [[achievers-2023-load-test-kubernetes-phan-2]] [[hotstar-2019-pubsub-50m-ket-noi]] [[tinder-2020-ultimate-load-test]]
7. **Đỉnh tải theo sự kiện thì scale trước theo cấu hình đã đạt trong test,** không trông vào autoscaler. [[riotgames-2020-load-test-valorant]] [[dream11-2021-scale-in-scale-out]] [[tinder-2020-ultimate-load-test]]
8. **Dùng chung công cụ hạ tầng và monitoring với production:** test kiểm luôn capacity của autoscale và độ đủ của observability. [[miro-2020-ha-tang-load-test]]
9. **Máy sinh tải không giữ trạng thái: chạy Spot, dựng và huỷ theo lần chạy.** [[hotstar-2018-ec2-spot]] [[miro-2020-load-test-dang-tin]] [[dream11-2021-torque-performance-testing]]

## Câu hỏi mở
- Chưa có nguồn so sánh độ chính xác của các cách (thu nhỏ rồi suy ra, bản sao lớn hơn, traffic thật) trên cùng một hệ; Tinder và Miro chọn ngược nhau mà không đối chiếu.
- Chi phí load test so với chi phí hạ tầng production: chỉ có Miro (khoảng 3.000 USD/tháng cho 50.000 user, 2020) và Hotstar (Spot rẻ hơn 75–80%).
- Load test liên tục trong CI (Achievers, Dream11, Miro test thoái hoá) có bắt được hồi quy hiệu năng thật không: chưa nguồn nào nêu số.
- Liên hệ: [[kiem-thu-do-tin-cay]], [[tu-dong-hoa-van-hanh]], [[chi-phi-ha-tang]], [[hot-partition-va-thundering-herd]], [[sharding-va-tach-database]] (VALORANT), [[observability-va-monitoring]].
