---
type: concept
name: Kiểm thử độ tin cậy (chaos, fault injection, mô phỏng tất định)
sources: [netflix-2011-bai-hoc-aws-outage, netflix-2013-active-active-multi-region, whatsapp-2014-kien-truc-erlang, dream11-2021-scale-in-scale-out, doordash-2022-fault-injection, openai-2024-su-co-12-12, tigerbeetle-2026-protocol-aware-dst, appian-2019-jepsen-chaos-testing-phan-1, appian-2019-jepsen-chaos-testing-phan-2, stripe-2026-test-microservice-bang-spark-phan-1, stripe-2026-test-microservice-bang-spark-phan-2, riotgames-2019-fault-injection-testing, capitalone-2020-chaos-engineering-enterprise, goldmansachs-2022-chaos-testing-aws, cockroach-2025-stress-test-resilience, miro-2023-contract-testing-tu-openapi]
---
# Kiểm thử độ tin cậy (chaos, fault injection, mô phỏng tất định)

## Bài toán
Lỗi trong hệ phân tán là chắc chắn (máy chết, zone mất, dependency chậm, cấu hình sai), nhưng phần lớn lỗi nằm ở những tổ hợp hiếm mà test chức năng không chạm tới. Bài toán là **chủ động gây lỗi** để biết hệ thống phản ứng thế nào trước khi lỗi thật xảy ra: ở production (chaos), ở môi trường dev/CI (fault injection có hệ thống), hay trong một simulator chạy code thật (mô phỏng tất định), và kiểm cả bất biến nhìn từ client lẫn bên trong từng node.

Trang này nói về cách kiểm chứng độ bền. Kiến trúc nhiều vùng ở [[do-tin-cay-va-multi-region]]; cơ chế failover trong một cụm ở [[failover-va-replica]]; kiểm chứng capacity bằng tải (không gây lỗi) ở [[load-test-va-capacity]].

## Diễn tiến theo thời gian
- **2011 · Netflix:** sự cố AWS US-East là bài kiểm tra lớn đầu tiên; Chaos Monkey (giết instance ngẫu nhiên) đã có nhưng không mô phỏng mất cả một AZ, nên Chaos Gorilla ra đời. Diễn tập chỉ chứng minh được thứ nó mô phỏng. [[netflix-2011-bai-hoc-aws-outage]]
- **2011→2014 · WhatsApp (qua HighScalability):** tải tổng hợp không mô phỏng được thế giới thật ở quy mô hàng triệu kết nối mỗi máy, nên kiểm bằng traffic production: rẽ nhánh traffic sang hệ riêng, đưa một máy vào DNS vài lần để nhận gấp đôi, gấp ba tải. [[whatsapp-2014-kien-truc-erlang]]
- **2013 · Netflix:** diễn tập Split-brain (cắt mạng giữa region) và Chaos Kong (dồn phần lớn traffic sang một region hơn 24 giờ) trước khi tin active-active; Latency Monkey tiêm latency và lỗi theo phân phối cho trường hợp dependency hỏng một phần thời gian. [[netflix-2013-active-active-multi-region]]
- **2018→2019 · Riot Games:** chuyển Redis của rate limiter vào cloud container nội bộ bằng sidecar; test tay ổn nhưng bật thật thì mọi cụm sập. Fault injection tự động (Mundo Make Fail) tìm ra: container mới nhận lại IP cũ với UUID mới làm driver ghi node `:0`, một secondary hỏng nằm im tới khi được promote; bầu leader trên service discovery nhất quán cuối cùng nên treo. Tiêu chí: xoá và dựng lại cụm qua 100 lần liên tiếp, rồi chạy ở production (khoảng 100 test/ngày); test không tự phán kết quả mà để monitoring phán, và nhờ vậy lộ ra không thấy được cụm suy giảm. [[riotgames-2019-fault-injection-testing]]
- **2019 · Appian:** data store cam kết linearizability; HA (leader ghi, replica đọc và tự đuổi theo) cần kiểm failover và read-your-own-writes dưới lỗi. Jepsen chạy trong Docker (5 node, Kafka/Zookeeper đứng ngoài tầm nemesis), Knossos kiểm lịch sử thao tác; đưa vào Jenkins trên mỗi thay đổi vào `master`. Kết quả chia ba: vi phạm (UNSTABLE), đúng, và test hỏng (FAILURE, ví dụ nemesis crash, vì khi đó "xanh" chỉ do hệ không bị gây lỗi). [[appian-2019-jepsen-chaos-testing-phan-1]] [[appian-2019-jepsen-chaos-testing-phan-2]]
- **2020 · CapitalOne (bài quan điểm):** theo một enterprise architect, chaos phải dựa trên failure mode analysis và phủ cả môi trường (cạn IP, automation tự chữa), bảo mật (đổi chuỗi chứng chỉ), con người (kiến thức trong đầu), quy trình (thủ tục khôi phục ít dùng); kiểm nhiều lỗi cùng lúc; cần baseline observability theo từng phiên bản trước khi đọc kết quả; đầu tư cân với SLO, không nhắm 100%. [[capitalone-2020-chaos-engineering-enterprise]]
- **2021 · Dream11:** game day hiệu năng (Torque) theo mức dự báo trước sự kiện lớn: tìm năng lực từng service, điểm bão hoà, hiệu ứng dây chuyền, kể cả giới hạn của cloud provider. [[dream11-2021-scale-in-scale-out]]
- **2021→2022 · DoorDash:** chaos ở production không hợp (khách mất đơn đồ ăn); thử Filibuster: phân tích tĩnh tìm lỗi có thể ở từng chỗ gọi RPC, tiêm có hệ thống (đơn lẻ rồi tổ hợp) khi chạy test chức năng, buộc developer viết assertion cho hành vi khi dependency lỗi; prototype trên hai service. [[doordash-2022-fault-injection]]
- **2022 · Goldman Sachs:** chaos trong pipeline GitLab (ChaosToolkit) cho 7 microservice trên 5 tài khoản AWS (SLO 99,99%, p95 50 ms): sandbox dựng bằng IaC, token gây lỗi ngắn hạn, test fail thì pipeline fail, kết quả lưu làm audit trail; ba nhóm lỗi (hạ tầng, mạng, hình dạng traffic bằng k6) và game day không báo trước. Tìm ra health check 30 giây làm lỗi 0,14% (rút ngắn còn 0,07%), đường cho traffic độc hại lọt vào khi dependency ngoài hỏng, runbook thiếu đường leo thang. [[goldmansachs-2022-chaos-testing-aws]]
- **2023 · Miro:** API công khai chuyển nguồn sự thật từ OpenAPI sinh từ code sang file OpenAPI viết tay (design-first), mất bảo đảm "endpoint được mô tả là có thật"; dựng lại bằng test sinh từ chính đặc tả: đồ thị phụ thuộc giữa endpoint (tạo trước, xoá vào cleanup queue), BFS, plugin cho phần phải map tay; chạy theo lịch và gắn với xuất bản tài liệu. [[miro-2023-contract-testing-tu-openapi]]
- **2024 · OpenAI:** sau sự cố control plane Kubernetes, cam kết test data plane sống không có control plane lâu hơn, và **cố ý rollout thay đổi xấu** để kiểm việc phát hiện và rollback; diễn tập thay nguyên một cụm. [[openai-2024-su-co-12-12]]
- **2025→2026 · TigerBeetle:** qua Jepsen (kiểm từ ngoài vào), rồi kiểm từ trong ra bằng mô phỏng tất định có hiểu giao thức: chạy code đồng thuận và storage thật trong simulator, kiểm checksum từng request đã commit, cấu trúc LSM và dữ liệu giống nhau từng byte giữa replica, liveness theo từng replica (tự khôi phục mà không cần cụm, chỉ lấy block thiếu). Assertion bật ở production hạ vi phạm an toàn thành mất khả dụng. [[tigerbeetle-2026-protocol-aware-dst]]
- **2025 · Cockroach Labs (nhà cung cấp):** benchmark "Performance under Adversity": một test liên tục lồng bảy giai đoạn lỗi (bảo trì nội bộ như backup, CDC, đổi schema, rolling upgrade; disk stall; phân vùng mạng; restart node; mất zone; mất region) vào tải TPC-C, đo throughput và latency qua từng giai đoạn. Theo họ, chính việc khôi phục (snapshot, rebalance, kết nối lại dồn dập) là tải lớn, được giữ bằng admission control ưu tiên traffic client. [[cockroach-2025-stress-test-resilience]]
- **2026 · Stripe:** kiểm hồi quy bằng **replay traffic lịch sử**: tách lõi quyết định (ước tính phí mạng thẻ) thành thư viện thuần, Spark dựng lại đầu vào và trạng thái phụ thuộc từ snapshot (luật theo phiên bản, cấu hình theo ngày hiệu lực, response đã log), chạy bản cũ và bản ứng viên, ra bảng diff giải thích được. Dùng cho refactor, migration, code do AI hỗ trợ, và what-if cho luật sắp có hiệu lực; bản nhỏ là golden dataset chạy trên mỗi PR. [[stripe-2026-test-microservice-bang-spark-phan-1]] [[stripe-2026-test-microservice-bang-spark-phan-2]]

## Các lựa chọn và đánh đổi
| Lựa chọn | Được | Mất | Nguồn |
|---|---|---|---|
| Chaos ở production | Kiểm đúng môi trường thật, cả phản ứng của tổ chức | Khách có thể chịu lỗi; không hợp mọi sản phẩm | [[netflix-2013-active-active-multi-region]], [[doordash-2022-fault-injection]] |
| Fault injection có hệ thống lúc dev/CI | Phủ mọi lỗi ở từng chỗ gọi; rẻ, sớm | Cần instrumentation; chỉ kiểm được thứ test chức năng chạm tới | [[doordash-2022-fault-injection]] |
| Traffic production rẽ nhánh / dồn tải | Tải thật, hành vi thật | Phải chặn tác dụng phụ; khó kiểm soát | [[whatsapp-2014-kien-truc-erlang]] |
| Jepsen (từ ngoài vào) | Kiểm bất biến client thấy | Không thấy bất biến bên trong | [[tigerbeetle-2026-protocol-aware-dst]] |
| Mô phỏng tất định chạy code thật | Thời gian tăng tốc, tái hiện y hệt, kiểm bất biến nội bộ | Phải thiết kế tất định từ đầu | [[tigerbeetle-2026-protocol-aware-dst]] |
| Jepsen trong CI trên mỗi thay đổi | Bắt hồi quy nhất quán sớm, chạy giống nhau ở local và CI | Cụm container nhỏ; phải tự kiểm rằng nemesis thật sự chạy | [[appian-2019-jepsen-chaos-testing-phan-2]] |
| Replay traffic lịch sử (bản cũ vs bản mới) | Phủ phân phối đầu vào thật, diff định lượng | Phải dựng lại trạng thái phụ thuộc; không mô phỏng được tác dụng phụ và hành vi bên ngoài | [[stripe-2026-test-microservice-bang-spark-phan-2]] |

## Quy tắc rút ra
1. **Diễn tập chỉ chứng minh được thứ nó mô phỏng:** mất máy, mất zone, mất region, cắt mạng, dependency chậm một phần là các bài kiểm tra khác nhau. [[netflix-2011-bai-hoc-aws-outage]] [[netflix-2013-active-active-multi-region]]
2. **Staging nhỏ không bắt được lỗi tỉ lệ theo quy mô;** cần rollout theo pha có theo dõi cả hạ tầng nền, hoặc tải thật. [[openai-2024-su-co-12-12]] [[whatsapp-2014-kien-truc-erlang]]
3. **Kiểm cả đường phát hiện và rollback,** không chỉ đường chạy đúng: cố ý đẩy thay đổi xấu. [[openai-2024-su-co-12-12]]
4. **Tiêm lỗi có hệ thống thay vì ngẫu nhiên** để không bỏ sót đúng tổ hợp gây sự cố. [[doordash-2022-fault-injection]]
5. **Tính tất định là điều kiện thiết kế,** không thêm được sau, nếu muốn mô phỏng chạy code thật. [[tigerbeetle-2026-protocol-aware-dst]] Replay của Stripe cần điều kiện tương tự ở mức service: lõi quyết định thuần, nhận đầu vào đầy đủ. [[stripe-2026-test-microservice-bang-spark-phan-2]]
6. **Test gây lỗi phải tự chứng minh lỗi đã xảy ra:** nemesis chết giữa chừng thì "xanh" là dương tính giả; tách kết quả thành vi phạm / đúng / test hỏng. [[appian-2019-jepsen-chaos-testing-phan-2]]
7. **Với hệ đã chạy lâu, đầu vào lịch sử là bộ test tốt hơn ca viết tay;** review bằng diff "đổi ở đâu, bao nhiêu" thay vì "test có qua không". [[stripe-2026-test-microservice-bang-spark-phan-1]]
8. **Tự động hoá việc gây lỗi và lặp lại đủ nhiều lần:** lỗi ở secondary chỉ lộ khi đi qua đường promote; người làm tay thì "lỗi biến mất khi thêm log". Ngưỡng của Riot: qua 100 lần liên tiếp rồi mới lên production. [[riotgames-2019-fault-injection-testing]]
9. **Để monitoring sẵn có phán kết quả, không để test tự kiểm:** tiêm lỗi mà không có alert nghĩa là hệ rất tốt hoặc monitoring có lỗ. [[riotgames-2019-fault-injection-testing]] [[capitalone-2020-chaos-engineering-enterprise]]
10. **Chaos trong pipeline cần quyền gây lỗi ngắn hạn và audit trail;** game day không báo trước kiểm thêm con người và runbook. [[goldmansachs-2022-chaos-testing-aws]]
11. **Thao tác bảo trì thường ngày (backup, đổi schema, nâng cấp) và chính việc khôi phục là tải phải đưa vào kịch bản.** [[cockroach-2025-stress-test-resilience]]
12. **Đổi nguồn sự thật (code → đặc tả) thì phải dựng lại cơ chế kiểm mà nguồn cũ cho miễn phí;** test sinh từ đặc tả phủ mọi endpoint theo định nghĩa, phần khó là thứ tự và dữ liệu (đồ thị phụ thuộc). [[miro-2023-contract-testing-tu-openapi]]

## Câu hỏi mở
- Mức đầu tư hợp lý cho diễn tập theo quy mô công ty: chưa có nguồn nêu ngưỡng (xem câu hỏi tương tự ở [[su-co-va-postmortem]]).
- Chưa có nguồn đo số lỗi tìm được bởi chaos so với fault injection hay mô phỏng trên cùng hệ.
- Appian hẹn phần 3 (lỗi Jepsen tìm được và cách sửa) nhưng không tìm thấy; chưa có nguồn kể Jepsen tìm ra lỗi gì ở một hệ nội bộ.
- Stripe không nêu số hồi quy replay bắt được hay chi phí chạy Spark.
- Benchmark "dưới nghịch cảnh" của Cockroach Labs (2025) chỉ có kết quả do nhà cung cấp tự công bố; chưa có nguồn độc lập chạy cùng kịch bản.
- Goldman Sachs 2022 và Riot 2019 đều đưa chaos vào lịch tự động nhưng không nêu MTTD/MTTR trước-sau ở production.
- Liên hệ: [[load-test-va-capacity]], [[do-tin-cay-va-multi-region]], [[failover-va-replica]], [[deploy-va-release-an-toan]], [[su-co-va-postmortem]], [[ci-va-build-quy-mo-lon]] (chạy test trước merge), [[migration-khong-downtime]] (so bản cũ và mới).
