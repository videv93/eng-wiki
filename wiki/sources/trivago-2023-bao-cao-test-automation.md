---
type: "source"
company: "trivago"
year: 2023
year_note: "Ngày trong URL (2023-02-15)."
stage: "3. Quy mô lớn"
difficulty: "Cơ bản"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://tech.trivago.com/post/2023-02-15-how-we-improved-reporting-and-monitoring-of-test-automation-results"
tags: "End-to-end test, Selenium, Flaky test, GitHub Actions, Kafka, ELK, Grafana alert, Test report, GCS"
concepts: ["ci-va-build-quy-mo-lon"]
fulltext: true
---
# How we improved reporting and monitoring of test automation results

**[[trivago]] · 2023 · 3. Quy mô lớn · Độ khó: Cơ bản** — [bài gốc](https://tech.trivago.com/post/2023-02-15-how-we-improved-reporting-and-monitoring-of-test-automation-results)

## Bối cảnh
- Từ 2015 trivago đã đẩy kết quả test tự động vào ELK. Với web app viết lại (Warp) và continuous delivery, sản phẩm chính có hàng chục release mỗi ngày, nên cần biết nhanh một test e2e hỏng là do PR hay do flaky.
- Test Selenium đạt tỉ lệ qua trung bình hơn 99% (dưới 1% hỏng trên nhánh main trong lượt chạy đêm), nhưng phần hỏng lẻ tẻ còn lại vẫn gây nghi ngờ.
- Chuyển từ Jenkins nội bộ (report HTML gắn vào job, Jenkins phục vụ luôn) sang GitHub Actions với runner tự host trên GCP; đính report dạng zip vào workflow thì phải tải và giải nén mới xem, khó link từ dashboard.

## Thay đổi chính
- **Test report server:** sau mỗi lượt chạy, report HTML (plugin Cluecumber) được `gsutil rsync` lên bucket GCS theo đường dẫn repo/workflow/run id, phục vụ qua một proxy GCS có liệt kê file; link gắn vào status badge, comment PR, Slack.
- **Kết quả test thành dữ liệu:** plugin của framework test đẩy từng kết quả (từ JSON của Cucumber) lên Kafka, kèm link report; Logstash → Elasticsearch → Kibana, từ một lỗi trên dashboard bấm một lần ra report đầy đủ (bước, ảnh, video). Dashboard mẫu dùng chung, team tự làm dashboard riêng.
- **Alert flaky xuyên nhánh:** Grafana gom lỗi theo tên kịch bản và đếm số base URL khác nhau (mỗi PR/nhánh có máy preview riêng); một kịch bản hỏng trên nhiều nhánh cùng lúc thì báo Slack, vì đó là lỗi chung hoặc flaky chứ không phải lỗi của một PR. Bổ trợ cho job phát hiện flaky chạy đêm trên main.

## Vì sao
- Theo trivago: tăng mạnh độ tin vào test tự động; report server được team khác dùng cho cả test API và báo cáo Webpack bundle vì không gắn với loại test hay framework.

## Bài học cho SWE
- Một lỗi test chỉ hữu ích khi trả lời nhanh được "lỗi của PR này hay lỗi chung"; số nhánh cùng hỏng một kịch bản là tín hiệu rẻ cho câu hỏi đó.
- Đưa kết quả test vào pipeline log/metric sẵn có thì có luôn dashboard, truy vấn và alert.

## Liên quan
- [[ci-va-build-quy-mo-lon]]
- [[reddit-2024-flaky-tests]] · [[riotgames-2016-test-pipeline-league-client]] · [[trivago-2018-tach-monitoring-monolith]]
