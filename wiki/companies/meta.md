---
type: "company"
name: "Meta"
years: "2013–2026"
sources: 13
---
# Meta

## Mạch tiến hoá
Facebook khởi đầu trên LAMP với mỗi trường đại học một DB; mở rộng bằng Memcache, rồi TAO, rồi data center riêng, edge cạnh ISP và region nhiều toà nhà. Giai đoạn 2010–2020 là các ca góc của hệ phân tán: bất nhất cache giữa region, quản lý fleet hàng triệu máy, che lỗi phần cứng [[meta-2025-tien-hoa-ha-tang]]. Ở tầng MySQL, họ bật GTID cho mọi server năm 2014 và phải sửa MySQL để nâng cấp không downtime [[meta-2014-mysql-gtid]]. Năm 2026, hệ ingestion vài PB/ngày từ MySQL vào warehouse được chuyển từ pipeline do từng team sở hữu sang một dịch vụ do nền tảng quản lý, qua shadow và reverse shadow [[meta-2026-migrate-data-ingestion]]. Từ 2020, AI thay đổi mọi giả định về hạ tầng (cluster GPU sync thay vì phần cứng rẻ cộng phần mềm che lỗi) [[meta-2025-tien-hoa-ha-tang]]. Ở phía vận hành, năm 2025 Meta mô tả DrP, nền tảng biến playbook điều tra incident thành code chạy tự động khi alert bắn [[meta-2025-drp-root-cause]]. Ở tầng phần cứng, năm 2021 Meta mô tả cách tự phát hiện và khắc phục lỗi PCIe trên hàng triệu linh kiện, với rate limit để automation không rút máy hàng loạt [[meta-2021-pcie-faults]]. Một mốc sớm hơn: năm 2011–2013 Facebook gom các backend search riêng về Unicorn, một inverted index trên đồ thị xã hội, làm nền cho Graph Search [[meta-2013-graph-search]]. Ở tầng công cụ, Facebook năm 2018 chọn test theo xác suất học từ lịch sử thay vì theo phụ thuộc build [[meta-2018-predictive-test-selection]]; năm 2022 Meta kể cách đo và truy vết độ nhất quán của TAO, đưa nó từ 6 lên 10 số 9 [[meta-2022-cache-made-consistent]]. Ở frontend, năm 2020 facebook.com được viết lại từ PHP render ở server thành app phía client với ngân sách tài nguyên theo team [[meta-2020-facebook-com-tech-stack]]. Cũng năm 2026, agent được đưa vào hiệu năng hạ tầng: tạo PR sửa tiến cho hồi quy mà FBDetect bắt được và hiện thực cơ hội tối ưu [[meta-2026-agent-capacity-efficiency]], và tìm kernel tối ưu cho fleet phần cứng không đồng nhất [[meta-2026-kernelevolve]]. Ở tầng quyền riêng tư, năm 2022 Meta biến xác thực ẩn danh thành dịch vụ multi-tenant (ACS), với bài học về chi phí tăng theo traffic và đỉnh nhân tạo từ client gửi theo lịch [[meta-2022-anonymous-credential-service]]. World Cup 2026 là bài load testing lớn nhất: đệm capacity cấp trước, giảm cấp theo quốc gia, và lần đầu không đóng băng deploy trong sự kiện [[meta-2026-world-cup-ky-luc-traffic]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2004 | 1. Khởi đầu | LAMP; mỗi trường đại học một DB; social graph liên trường; Memcache rồi TAO. | [[meta-2025-tien-hoa-ha-tang]] |
| 2010 | 3. Quy mô lớn | Nhiều DC, edge, region: cache invalidation giữa region, Twine/Shard Manager, Kraken/Taiji/Maelstrom. | [[meta-2025-tien-hoa-ha-tang]] |
| 2011–2013 | 3. Quy mô lớn | Unicorn mở rộng thành search engine (2011), mọi backend search cũ chuyển sang trước khi ra Graph Search (bài 3/2013); cạnh đồ thị làm từ khoá, static rank. | [[meta-2013-graph-search]] |
| 2014 | 3. Quy mô lớn | GTID trên mọi MySQL (fb-mysql), báo 12 bug lên upstream; failover trong 30 giây không mất dữ liệu. | [[meta-2014-mysql-gtid]] |
| 2018 | 3. Quy mô lớn | Predictive test selection: bắt hơn 99,9% hồi quy với khoảng 1/3 số test phụ thuộc bắc cầu; hiệu suất hạ tầng test gấp đôi. | [[meta-2018-predictive-test-selection]] |
| 2020 | 4. Điều chỉnh | Viết lại facebook.com thành app React: atomic CSS (−80%), JS ba tầng, ngân sách JS, Relay preload, @stream/@defer. | [[meta-2020-facebook-com-tech-stack]] |
| 2021 | 3. Quy mô lớn | Phát hiện và khắc phục tự động lỗi PCIe trên hàng triệu linh kiện: ngưỡng theo nền tảng, khắc phục theo bậc, rate limit. | [[meta-2021-pcie-faults]] |
| 2022 | 4. Điều chỉnh | LLM: job training 128 → 4k GPU; cluster 24k H100 (2023), 129k H100 bằng cách dọn 5 DC. | [[meta-2025-tien-hoa-ha-tang]] |
| 2022 | 3. Quy mô lớn | Cache made consistent: Polaris đo bất biến từ phía client, consistency tracing; TAO từ 6 lên 10 số 9 nhất quán ở thang 5 phút. | [[meta-2022-cache-made-consistent]] |
| 2022 | 3. Quy mô lớn | ACS: dịch vụ xác thực ẩn danh multi-tenant (Twine, Thrift, ZippyDB); khoá riêng mỗi use case, giới hạn dùng lại credential, dithering + rate limiter toàn cục, cổng tự phục vụ và SDK. | [[meta-2022-anonymous-credential-service]] |
| 2025 | 3. Quy mô lớn | DrP: playbook điều tra thành code, tự chạy khi alert bắn; 300+ team, 50.000 phân tích/ngày, MTTR giảm 20–80% (theo Meta). | [[meta-2025-drp-root-cause]] |
| 2026 | 4. Điều chỉnh | Chuyển hệ ingestion MySQL → warehouse (CDC) sang dịch vụ tự quản: shadow → reverse shadow → dọn dẹp. | [[meta-2026-migrate-data-ingestion]] |
| 2026 | 3. Quy mô lớn | KernelEvolve: agent tìm kernel tối ưu cho GPU và MTIA bằng tree search + harness đánh giá; inference model quảng cáo tăng hơn 60% (bài 4/2026). | [[meta-2026-kernelevolve]] |
| 2026 | 3. Quy mô lớn | Capacity Efficiency: một nền tảng MCP tools + skills cho cả tìm cơ hội tối ưu lẫn sửa tiến hồi quy hiệu năng (FBDetect); hàng trăm MW thu hồi (bài 4/2026). | [[meta-2026-agent-capacity-efficiency]] |
| 2026 | 3. Quy mô lớn | World Cup 2026: đỉnh theo giờ nghỉ của trận; đệm capacity cấp trước, giảm cấp theo quốc gia, chặn lan xuống hệ dữ liệu; WhatsApp không dời tải liên vùng, không đóng băng deploy. | [[meta-2026-world-cup-ky-luc-traffic]] |

## Concept liên quan
- [[batching-va-round-trip]]
- [[cache-va-invalidation]]
- [[chi-phi-ha-tang]]
- [[ci-va-build-quy-mo-lon]]
- [[coding-agent-trong-engineering]]
- [[deploy-va-release-an-toan]]
- [[do-tin-cay-va-multi-region]]
- [[failover-va-replica]]
- [[ha-tang-tim-kiem]]
- [[hot-partition-va-thundering-herd]]
- [[kien-truc-frontend]]
- [[load-shedding-va-backpressure]]
- [[load-test-va-capacity]]
- [[ma-hoa-dau-cuoi-va-quyen-rieng-tu]]
- [[migration-khong-downtime]]
- [[multi-tenancy-va-co-lap-tenant]]
- [[nen-tang-noi-bo-cho-service]]
- [[observability-va-monitoring]]
- [[pipeline-du-lieu-va-analytics]]
- [[scale-doc-truoc]]
- [[sharding-va-tach-database]]
- [[tu-dong-hoa-van-hanh]]
- [[xac-thuc-va-phan-quyen]]
- [[xu-ly-su-co-va-on-call]]
