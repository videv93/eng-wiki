---
type: "source"
company: "Zalando"
year: 2024
year_note: "Bài đăng 6/2024 (theo URL)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.zalando.com/posts/2024/06/failing-to-auto-scale-elasticsearch-in-kubernetes.html"
tags: "Elasticsearch, Kubernetes operator, Scheduled scaling, Zone awareness, Partial failure, Postmortem"
concepts: ["tu-dong-hoa-van-hanh", "su-co-va-postmortem", "ha-tang-tim-kiem"]
fulltext: true
---
# Failing to Auto Scale Elasticsearch in Kubernetes

**[[zalando]] · 2024 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.zalando.com/posts/2024/06/failing-to-auto-scale-elasticsearch-in-kubernetes.html)

## Bối cảnh
- Lounge by Zalando lưu mô tả sản phẩm trong một cluster **Elasticsearch trên Kubernetes**, vận hành bằng **es-operator** (custom resource ElasticsearchDataSet → StatefulSet). Pod rải qua mọi AZ; Elasticsearch bật **zone awareness** để rải shard theo AZ.
- Giờ cao điểm buổi sáng tải gấp khoảng **3 lần**, nên họ scale theo **lịch** bằng một bộ cronjob khá phức tạp (sửa số node trong resource). Sáng mà không scale ra được là thảm hoạ.

## Diễn biến
1. **Ngày 1:** cảnh báo thiếu node Elasticsearch buổi sáng, rồi tự đóng trước khi kịp làm theo playbook. Đêm trước, cluster **kẹt ở 7 node** thay vì 6: StatefulSet luôn bỏ pod số lớn nhất, mà pod đó lại là node **duy nhất ở eu-central-1a**; vì zone awareness, Elasticsearch **từ chối dời shard** ra khỏi nó. Operator thử dời 999 lần suốt đêm.
   - Lẽ ra khi resource đổi (lịch scale ra buổi sáng) operator phải bỏ việc đang làm để theo trạng thái mới; nhưng **vòng retry khi drain node không phản ứng với huỷ context**. Bug đã sửa upstream.
   - Vì sao giờ mới xảy ra: pod chạy trên ephemeral storage (dữ liệu dựng lại được) nên Kubernetes không cam kết giữ AZ của pod; hôm trước cluster vừa **nâng cấp lên 1.28**, có lẽ đã làm xáo phân bố pod theo AZ.
2. **Sửa tạm 1:** tăng số node ban đêm để không phải drain node cuối ở 1a. Sáng hôm sau **cảnh báo y hệt**: lần này không bỏ được node số 7 dù 1a còn hai node.
   - Bug thứ hai: quy trình scale vào là đánh dấu node bị loại trừ → chờ hết shard → xoá pod → **dọn danh sách loại trừ**. Bị ngắt giữa chừng thì bước dọn không bao giờ chạy, nên node số 6 hôm trước vẫn bị loại trừ vĩnh viễn ("zombie"), và node 7 thành node dùng được duy nhất ở 1a.
   - Gỡ tay node zombie khỏi danh sách. Sửa gốc khó hơn nhiều: thêm `if` cho trường hợp huỷ không đủ, vì operator có thể **crash giữa chừng** (lỗi một phần). PR còn dở; họ tạm chấp nhận xử lý tay.
3. **Ngày 3:** cảnh báo lần nữa, vì bản sửa tạm chỉ chạm cronjob scale đêm chính, quên một cronjob của dự án thử nghiệm.

## Bài học (theo Zalando)
**Đọc code**: hiểu quy trình ở mức trừu tượng không đủ; chi tiết mới là tài liệu cuối cùng.

## Bài học cho SWE
- Operator nhiều bước phải **bỏ việc dở được khi trạng thái mong muốn đổi**, và phải để lại trạng thái sạch khi bị ngắt hay crash giữa chừng ([[tu-dong-hoa-van-hanh]]).
- Guardrail (zone awareness) và tự động hoá (scale theo lịch) có thể chặn nhau; cần mô hình hoá cả hai, như cách Stripe coi sửa chữa là tìm đường qua các trạng thái an toàn ([[stripe-2026-tu-sua-fleet-database]]).
- Một thay đổi nền (nâng cấp Kubernetes) làm lộ bug đã nằm sẵn; incident "tự khỏi" vẫn cần tìm gốc ([[su-co-va-postmortem]]).
- Sửa tạm phải phủ **mọi** đường gây ra lỗi (cả cronjob phụ).

## Liên quan
- [[tu-dong-hoa-van-hanh]]
- [[su-co-va-postmortem]]
- [[ha-tang-tim-kiem]]
- Cùng công ty: [[zalando-2025-query-tu-dos-search]], [[zalando-2026-chuyen-sang-flink]]
