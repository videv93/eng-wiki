---
type: "source"
company: "Fly.io"
year: 2022
year_note: "Năm lấy từ danh sách nguồn; thân bài không ghi ngày."
stage: "4. Điều chỉnh"
difficulty: "Khó"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://fly.io/blog/a-foolish-consistency/"
tags: "Consul, Service discovery, Raft, Gossip, SQLite"
concepts: ["consensus-va-consistency", "do-tin-cay-va-multi-region", "service-mesh-va-load-balancing"]
fulltext: true
---
# Một Consul cho cả thế giới, và vì sao không nên (Fly.io, 2022)

**[[flyio]] · 2022 · 4. Điều chỉnh · Độ khó: Khó** — [bài gốc](https://fly.io/blog/a-foolish-consistency/)

> Theo Fly.io, 2022; giọng bài là tự phê bình thiết kế của mình.

## Bối cảnh
Fly.io chạy container của khách ở nhiều region. Proxy ở mỗi nơi phải biết app nào đang chạy ở máy nào. Danh mục đó nằm trong **một** cluster Consul toàn cầu: vài server giữ log Raft, mọi máy khác chạy agent.

Consul được thiết kế cho một team quản ứng dụng của mình, còn Fly.io có hàng nghìn team và hàng chục nghìn service.

## Chỗ đau
- API trả lại **toàn bộ** dữ liệu mỗi khi có thay đổi, mà vài giây lại có một thay đổi. Công cụ template thì viết lại cả file JSON lớn.
- Muốn có metadata của từng instance, mỗi máy phải long-poll từng máy khác.
- Một bug của Consul đánh thức mọi long-poll khi bất cứ thứ gì đổi. Tất cả cộng lại thành hơn **10 Gbps** traffic Consul; vài chục dòng Go sửa được phần bug.
- DNS nội bộ trễ hàng chục giây ở vài máy, nên request đi tới máy đã tắt.

## Thay đổi chính
Họ viết `attache`: một tiến trình trên mỗi máy theo dõi Consul và giữ bản sao trong SQLite. Service khác chỉ cần đọc database cục bộ.

Rồi họ dừng lại, không đầu tư thêm vào việc sync cho giỏi, vì nhận ra đang giải sai bài toán. Cần là trả lời request nhanh và đúng, không phải một bản đồ nhất quán toàn cầu. São Paulo luôn biết trước Tokyo 260 ms, dù sync tốt tới đâu.

## Tách theo loại dữ liệu
- **Tải và sức khoẻ:** đổi quá nhanh, nên chỉ là gợi ý, lan bằng NATS, mất vài tin cũng được. Trước đây tải nằm trong Consul KV, và bài khuyên đừng bao giờ làm vậy.
- **Định tuyến:** proxy chấp nhận dữ liệu cũ; gửi nhầm tới instance đã chết thì chuyển request sang nơi khác.
- **DNS nội bộ:** vẫn cần đúng, vì ứng dụng của khách không được viết để chịu DNS đổi liên tục. Hướng đi là cho mỗi app một địa chỉ ổn định chạy qua proxy.

## Cái giá
Dữ liệu cũ thành chuyện thường, nên routing layer phải tự lo. Fly.io vẫn thích Consul cho cấu hình hạ tầng, chỉ không dùng nó làm nền cho platform toàn cầu nữa.

## Bài học cho SWE
- Khi định dùng consensus thì hỏi dữ liệu có đổi nhanh hơn tốc độ sync không (vì nếu có thì bản nhất quán cũng đã cũ).
- Khi người đọc tự sửa sai được thì gửi gợi ý thay vì sự thật (vì rẻ hơn nhiều).

## Liên quan
- [[service-mesh-va-load-balancing]]
- [[consensus-va-consistency]] · [[do-tin-cay-va-multi-region]]
- [[gitlab-2019-consul-outage]] · [[meta-2018-location-aware-distribution]]
