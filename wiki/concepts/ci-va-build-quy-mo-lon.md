---
type: concept
name: CI và build ở quy mô lớn
sources: [airbnb-2020-test-pipeline-soa, hotstar-2020-gocd-tren-kubernetes, riotgames-2021-runeterra-cicd, uber-2022-giam-nua-ci-go-monorepo, mercari-2026-cache-ci-image-runner-tam, stripe-2026-selective-test-execution]
---
# CI và build ở quy mô lớn

## Bài toán
Lúc nhỏ, CI là "mỗi commit chạy hết build và test". Khi codebase và số commit tăng, chạy hết trở thành bất khả (Stripe 2026: chạy tuần tự mất bốn tháng), và thời gian chờ của một thay đổi không còn chỉ là thời gian build của nó: còn là thời gian dựng môi trường (checkout repo lớn, kéo image), thời gian chờ sau những thay đổi xung đột phía trước trong hàng đợi merge, và độ tin cậy của chính hệ CI (phụ thuộc hàng chục dịch vụ). Bài toán ở đây là **chỉ làm phần việc mà thay đổi thật sự ảnh hưởng, và làm phần đó ở chỗ đã có sẵn trạng thái**: biết cái gì bị ảnh hưởng, chia việc cho nhiều máy mà không lặp, và dùng lại kết quả giữa các máy, các lần chạy, giữa lúc review và lúc merge.

Trang này nói về kiểm chứng thay đổi trước khi merge (build, test, hàng đợi merge, hạ tầng runner). Đưa thay đổi lên production (canary, rollout, rollback) nằm ở [[deploy-va-release-an-toan]]; thay đổi hàng loạt trên nhiều repo nằm ở [[quan-ly-fleet-va-migrate-code]].

## Diễn tiến theo thời gian
- **2020 · Airbnb:** khi chuyển sang SOA, project "deep integration test" chạy mọi test của mọi service trước khi merge thì chậm và flaky dần theo số service. Tách: CI chỉ chạy unit test và shallow integration test của **một service** (phụ thuộc mock bằng fixture), test sâu chuyển sang bước CD trên staging + canary analysis. Theo Airbnb: đẩy test xuống tầng thấp nhất có thể. [[airbnb-2020-test-pipeline-soa]]
- **2020 · Hotstar:** agent CI cũ phần lớn thời gian ngồi không; chuyển sang **elastic agent là pod Kubernetes**, bật khi có job, init-container lấy credential từ Vault theo profile; pipeline là YAML trong git, kiểm bằng API preflight vì một cấu hình sai chặn mọi thay đổi sau. [[hotstar-2020-gocd-tren-kubernetes]]
- **2021 · Riot Games:** monorepo 100 GB, khoảng 100 lượt pipeline đầy đủ mỗi ngày, mỗi lượt 60 phút. **Build plan bằng hash** để chỉ build artifact đổi; hai loại build (thử nhanh trên một nền tảng nhưng commit status vẫn báo thất bại, và build đầy đủ bắt buộc trước merge); đồng bộ workspace qua patcher của game (10–15 giây thay vì 1–2 phút). Pipeline phụ thuộc khoảng 50 dịch vụ, nên chỉ tin cậy khoảng 60% nếu mỗi dịch vụ 99%. [[riotgames-2021-runeterra-cicd]]
- **2021→2022 · Uber:** monorepo Go hơn 10 triệu target, khoảng 50 thay đổi/giờ; thay đổi ảnh hưởng hơn 10.000 target chặn cả SubmitQueue hàng giờ. Đi từ chặn big change giờ cao điểm (vá tạm) → 50 shard tĩnh trên Jenkins → **shard theo root target** (bỏ được lệnh chặn) → Buildkite động (trung vị tệ đi vì mỗi shard checkout lại repo, chữa bằng snapshot Git, container sống lâu, cache trên host) → **remote cache** artifact và kết quả test trên Buildfarm (build giảm khoảng một nửa). Thay đổi ảnh hưởng toàn repo land dưới 15 phút. [[uber-2022-giam-nua-ci-go-monorepo]]
- **2026 · Mercari:** runner GitHub Actions tạm trên GKE kéo image 2,4 GiB mỗi job (2–3 phút trên 6–7 phút). Đo ra tải chỉ chiếm 20%, còn lại là giải nén, nên đổi hướng từ "kéo nhanh hơn" sang "giữ layer lại trên node": job chạy thành pod riêng để dùng cache image của node; quota giả qua device plugin để scheduler và autoscaler cùng hiểu ràng buộc "cùng node". Kéo image còn khoảng 12 giây, pipeline nhanh hơn 30–40%. [[mercari-2026-cache-ci-image-runner-tam]]
- **2026 · Stripe:** monorepo Ruby 50 triệu dòng, khoảng 50.000 build/tuần. Phân tích tĩnh không đúng với Ruby, nên **ghi lại file mà mỗi test đã mở** (thư viện `LD_PRELOAD` chặn `open`), đảo thành index file → test (roaring bitmap), so hash file với build nền để chọn test. Trung bình chạy khoảng 5% bộ test (trung vị 0,5%), dưới 10% compute; luôn chạy test duyệt thư mục và test đang hỏng; build nền tìm bằng một query theo ID tăng dần theo tổ tiên commit. [[stripe-2026-selective-test-execution]]

## Các lựa chọn và đánh đổi
| Lựa chọn | Được | Mất | Nguồn |
|---|---|---|---|
| Chạy mọi test trước merge | Đơn giản, không bỏ sót | Không scale theo số service/target; flaky tăng | [[airbnb-2020-test-pipeline-soa]] |
| Chọn việc theo đồ thị phụ thuộc tĩnh (hash cây target) | Chính xác khi build tất định, khai báo rõ | Cần build system kiểu Bazel; tính đồ thị cũng tốn (CTC khoảng 5 phút) | [[uber-2022-giam-nua-ci-go-monorepo]], [[riotgames-2021-runeterra-cicd]] |
| Chọn test theo phụ thuộc đo lúc chạy (file đã mở) | Đúng với ngôn ngữ động và phụ thuộc không phải code | Bỏ sót test không mở file (glob), phải liệt kê ngoại lệ; cần build nền gần đây | [[stripe-2026-selective-test-execution]] |
| Chặn thay đổi lớn theo giờ | Làm trong vài ngày, hiệu quả ngay | Người phải chờ hoặc dậy sớm; thay đổi rủi ro land lúc ít người trực | [[uber-2022-giam-nua-ci-go-monorepo]] |
| Môi trường sạch mỗi shard/job | Không nhiễm chéo | Chi phí dựng môi trường lấn át thay đổi nhỏ (trung vị tệ đi) | [[uber-2022-giam-nua-ci-go-monorepo]], [[mercari-2026-cache-ci-image-runner-tam]] |
| Trạng thái sống lâu (container, cache host, layer trên node) | Nhanh cho trường hợp phổ biến | Phải định danh đúng khi nào làm mới; node ấm tốn tiền | [[uber-2022-giam-nua-ci-go-monorepo]], [[mercari-2026-cache-ci-image-runner-tam]] |
| Remote cache artifact + kết quả test | Không build/test lại giữa máy, giữa review và land | Đòi build tất định; thêm một dịch vụ phải vận hành | [[uber-2022-giam-nua-ci-go-monorepo]] |
| Agent co giãn theo job | Không trả tiền agent ngồi không | Cần cấp credential và cấu hình lúc khởi động; cold start | [[hotstar-2020-gocd-tren-kubernetes]] |
| Đẩy test sâu sang CD (staging, canary) | Merge nhanh, CI ổn định hơn | Lỗi tích hợp lộ ra muộn hơn | [[airbnb-2020-test-pipeline-soa]] |

## Quy tắc rút ra
1. **Thời gian của một thay đổi = dựng môi trường + build/test + chờ trong hàng đợi merge.** Đo cả ba trước khi tối ưu cái nào; ở Uber và Mercari phần dựng môi trường chiếm phần lớn với thay đổi nhỏ. [[uber-2022-giam-nua-ci-go-monorepo]] [[mercari-2026-cache-ci-image-runner-tam]]
2. **Tối ưu cho trung vị chứ không chỉ cho đuôi:** hầu hết thay đổi là nhỏ, nên chi phí cố định mỗi lần chạy quyết định trải nghiệm. [[uber-2022-giam-nua-ci-go-monorepo]]
3. **Chọn tín hiệu phụ thuộc hợp với ngôn ngữ:** đồ thị build tường minh khi build tất định (Bazel), đo lúc chạy khi ngôn ngữ động (Ruby). Tín hiệu nào cũng có chỗ mù; liệt kê chỗ mù và luôn chạy phần đó. [[stripe-2026-selective-test-execution]] [[riotgames-2021-runeterra-cicd]]
4. **Chia việc theo cấu trúc phụ thuộc** (root target) để một cây phụ thuộc nằm trên một máy; chia đều theo số lượng làm build lặp. [[uber-2022-giam-nua-ci-go-monorepo]]
5. **Kết quả test là artifact cache được** nếu khoá là hash của mọi đầu vào; dùng lại giữa lúc review và lúc merge. [[uber-2022-giam-nua-ci-go-monorepo]]
6. **Dữ liệu dùng cho lựa chọn phải tìm được bằng một thao tác và tái lập được** (cùng build nền → cùng tập test), để gỡ lỗi khi chọn sai. [[stripe-2026-selective-test-execution]]
7. **Hệ CI là một dịch vụ có SLO:** nó phụ thuộc nhiều dịch vụ khác, cấu hình sai chặn mọi người, nên cần kiểm cấu hình trước, metric riêng và đường rollback. [[riotgames-2021-runeterra-cicd]] [[hotstar-2020-gocd-tren-kubernetes]] [[mercari-2026-cache-ci-image-runner-tam]]
8. **Vá tạm bằng chính sách (chặn theo giờ) được, nhưng ghi rõ cái giá** để nó không thành vĩnh viễn. [[uber-2022-giam-nua-ci-go-monorepo]]

## Câu hỏi mở
- Chọn test theo phụ thuộc bỏ sót bao nhiêu lỗi trên thực tế? Stripe nói "không giảm an toàn" nhưng không nêu tỉ lệ lỗi lọt qua; Uber dựa vào giả định build tất định.
- Monorepo và polyrepo: các nguồn ở đây đều là monorepo; chưa có nguồn so sánh chi phí CI giữa hai cách tổ chức (xem câu hỏi tương tự ở [[quan-ly-fleet-va-migrate-code]]).
- Tốc độ commit tăng nhờ AI (Stripe 2026 nhắc tới) sẽ đẩy hàng đợi merge kiểu SubmitQueue tới đâu; chưa có số liệu.
- Liên hệ: [[deploy-va-release-an-toan]] (sau merge), [[cache-va-invalidation]] (remote cache, khoá theo nội dung), [[nen-tang-noi-bo-cho-service]] (CI là nền tảng nội bộ), [[quan-ly-fleet-va-migrate-code]] (thay đổi do máy tạo cũng phải qua CI), [[batching-va-round-trip]] (chi phí cố định mỗi lần chạy).
