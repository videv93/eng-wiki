---
type: "source"
company: "Meta"
year: 2020
year_note: "Ngày đăng 2020-12-10 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 77, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2020/12/10/developer-tools/probabilistic-flakiness/"
tags: "Probabilistic flakiness score, PFS, Flaky test, Bayesian inference, Stan, Regression test, Continuous integration, Test reliability, Retry, End-to-end test"
concepts: ["kiem-thu-do-tin-cay", "ci-va-build-quy-mo-lon"]
fulltext: true
---
# How do you test your tests? (Probabilistic flakiness score) (2020)

**[[meta]] · 2020 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2020/12/10/developer-tools/probabilistic-flakiness/)

> Theo Facebook, 2020. Số liệu là theo bài; PFS chạy production từ giữa 2018.

## Bối cảnh
- Facebook giữ một bộ regression test rất lớn, chạy ở mọi giai đoạn phát triển. Theo bài, trước đó họ chưa có cách tự động biết chính test có đang xấu đi không.
- Test flaky (khi pass khi fail mà product không đổi) làm engineer mất tin, học cách bỏ qua rồi xoá test, tăng nguy cơ regression lọt qua.
- Test nhỏ, nhắm cụ thể thì flaky chấp nhận được vì retry hoặc sửa dễ. End-to-end test thì retry nhiều lần tốn thời gian và sửa phức tạp, nên cần tín hiệu rất đáng tin.
- Bài nêu quan sát: không có end-to-end test nào hoàn toàn không flaky, và test tin cậy hôm qua có thể flaky hôm nay.

## Thay đổi chính
Thay vì hỏi test có flaky không, Facebook đo mức độ flaky bằng probabilistic flakiness score (PFS), chạy từ giữa 2018:
1. Mô hình thống kê coi kết quả test phụ thuộc ba yếu tố: version code (code đang test và code của test), state of the world (service production, config, feature gate), và phần còn lại gồm race condition, ngẫu nhiên, lỗi network thoảng qua; phần còn lại chính là flakiness cần đo.
2. Kết quả test bất đối xứng: pass nghĩa là không có regression, còn fail chỉ gợi ý chạy lại. PFS là xác suất test fail, với điều kiện nó có thể pass trên cùng version code và state of the world nếu retry đủ nhiều lần.
3. Mỗi test có hai tham số: xác suất ở trạng thái xấu (do code hoặc môi trường) và xác suất fail ở trạng thái tốt, tức PFS. Infra cố ý ghim mọi lần retry vào cùng config và external service, nên coi state of the world không đổi giữa các lần thử.
4. Mô hình viết bằng Stan; Bayesian inference đảo mô hình từ chuỗi kết quả gần đây ra phân phối posterior của hai tham số. Phân phối hẹp thì tin ước lượng; rộng hoặc nhiều đỉnh thì cần thêm kết quả.
5. PFS dùng lại kết quả CI có sẵn nên không cần chạy thêm test; mỗi lần fit mất một phần giây, đủ để tính cho hàng triệu test theo thời gian thực.

Dùng thực tế: dashboard từng test; khi PFS xấu đi thì tạo ticket cho owner; test xấu đi nhiều hoặc không sửa kịp bị đánh dấu flaky và không được chọn cho change-based testing. Nhiều team lớn lấy PFS làm mục tiêu cải thiện.

## Vì sao
- Theo Facebook, PFS là công cụ mạnh thứ hai chống test không đáng tin sau retry tốn tài nguyên.
- Vì mọi test đều flaky ở mức nào đó, PFS cho biết nên đầu tư sửa test nào (lợi ích kỳ vọng) và khi nào dừng: so PFS của test thật với test đơn giản nhất trong cùng framework, khi hai điểm gần nhau thì chỉ còn sửa được framework. Một project sau đó dựng framework end-to-end nội bộ khiến rất khó viết test không tin cậy và gần như không tự thêm flakiness.

## Cái giá
Mô hình không dự đoán kết quả tương lai hay cho biết một lần fail cụ thể do code, môi trường hay flakiness. Bài nói chưa có lời giải thích lý thuyết tại sao pass/fail bất đối xứng ở thực hành. Test xấu đi chỉ bị đánh dấu flaky, mất khỏi change-based testing, đổi lại độ phủ giảm.

## Bài học cho SWE
- Khi bộ test lớn mất tin cậy thì đo mức flaky từng test từ kết quả CI sẵn có và gắn hậu quả cho owner (vì PFS tính bằng một phần giây mỗi test và không cần chạy thêm).
- Khi quyết định đầu tư độ tin cậy test thì so với mức nền của framework (vì dưới mức đó sửa test không còn hiệu quả).

## Liên quan
- [[kiem-thu-do-tin-cay]] · [[ci-va-build-quy-mo-lon]]
- [[meta-2017-one-world-test-resources]] · [[meta-2021-fix-fast]]
