---
type: "source"
company: "Redpanda"
year: 2025
year_note: "Incident GCP ngày 12/6/2025; bài viết ngay sau đó (theo nội dung)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://www.redpanda.com/blog/gcp-outage-june-redpanda-cloud"
tags: "Postmortem, GCP outage, Cell-based, Kafka API, Dependency, Observability"
concepts: ["su-co-va-postmortem", "do-tin-cay-va-multi-region", "cell-based-va-blast-radius"]
fulltext: true
---
# Behind the scenes: Redpanda Cloud's response to the GCP outage

**[[redpanda]] · 2025 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://www.redpanda.com/blog/gcp-outage-june-redpanda-cloud)

> Bài của nhà cung cấp (Kafka-compatible streaming), có phần quảng bá; mọi nhận định là theo Redpanda. Cùng ngày incident với [[cloudflare-2025-workers-kv-thiet-ke-lai]].

## Bối cảnh
- 12/6/2025, GCP sập toàn cầu do **một bản cập nhật quota tự động** vào hệ quản lý API. Cloudflare cũng bị kéo theo.
- Redpanda Cloud (mô hình BYOC: cluster chạy trong tài khoản cloud của khách, Redpanda vận hành) có hàng trăm cluster trên GCP.

## Diễn biến (theo Redpanda)
- TAM của Google báo trước khi có ticket nào. **Monitoring suy giảm**: dữ liệu observability tự host, nhưng dashboard và cảnh báo dùng bên thứ ba, bên đó bị ảnh hưởng nên metric vẫn xem được mà **không có thông báo cảnh báo**. Họ tự query stack metric/log của mình để đánh giá.
- Chủ động mở một **incident mức thấp** để điều phối nhiều incident *tiềm năng*. Vendor quản lý marketplace cũng hỏng (vì Cloudflare), xếp sau vì không quan trọng.
- Cảnh báo đến trễ, chủ yếu là lỗi **tiered storage** (không phải storage chính); không có cảnh báo đầy đĩa. Họ chủ động liên hệ khách có tỉ lệ lỗi cao nhất. Kết thúc ở SEV4, không thấy ảnh hưởng tiêu cực tới khách.
- Về sau phát hiện **một cluster staging** ở `us-central-1` mất một node và GCP mất khoảng hai giờ mới cấp được node thay.

## Vì sao không bị ảnh hưởng (theo Redpanda, có thừa nhận thiên kiến nhìn lại)
- Cluster **không đẩy metadata hay dịch vụ quan trọng ra ngoài**: mọi thứ để đọc ghi, quản lý topic, ACL nằm cùng chỗ (một binary). Kiến trúc **cell-based** được đưa thành nguyên tắc sản phẩm. Theo Redpanda, các sản phẩm có metadata tập trung và kiến trúc diskless thì chịu toàn bộ sức nặng của incident (so sánh: [[warpstream-2025-chiu-su-co-region]] đặt metadata ở DynamoDB/Spanner).
- Dữ liệu chính trên **NVMe cục bộ**, dữ liệu cũ đẩy bất đồng bộ lên tiered storage; replication factor bắt buộc ít nhất 3; Kafka API, Schema Registry, HTTP Proxy đều dư thừa.
- Critical path chỉ có VPC, compute, đĩa gắn trực tiếp (trừ khi bật Private Service Connect).
- Chừa dung lượng đĩa trống và dung lượng cache có thể thu hồi khi cần.
- Chaos test và load test liên tục; chứng nhận throughput từng tier trên từng cloud; rollout theo pha có feedback loop (dừng khi thấy lỗi phía người dùng).
- Mất hai năm sau khi ra mắt mới dám cam kết SLA 99,99%; cluster multi-AZ thiết kế cho SLO ít nhất 99,999%.
- Năm trước đã chuyển sang observability tự host vì quy mô và chi phí; nếu còn dựa hết vào bên thứ ba thì đã mất khả năng tìm log toàn fleet.

## Bài học cho SWE
- **Đếm dependency trên critical path**: mỗi dịch vụ ngoài (metadata, control plane, alerting) là một cách để incident của người khác thành incident của mình ([[do-tin-cay-va-multi-region]]).
- Cảnh báo cũng là dependency: có đường thứ hai để biết hệ đang thế nào khi alerting hỏng ([[su-co-va-postmortem]]).
- Mở incident sớm ở mức thấp để điều phối, thay vì chờ chắc chắn có ảnh hưởng.
- Incident dây chuyền (GCP → Cloudflare → vendor marketplace) có thể chạm mình qua đường không ngờ.

## Liên quan
- [[su-co-va-postmortem]]
- [[do-tin-cay-va-multi-region]]
- [[cell-based-va-blast-radius]]
- Cùng ngày incident: [[cloudflare-2025-workers-kv-thiet-ke-lai]]; so sánh: [[warpstream-2025-chiu-su-co-region]]
