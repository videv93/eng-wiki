---
type: concept
name: Kiểm thử độ tin cậy (chaos, fault injection, mô phỏng tất định)
sources: [netflix-2011-bai-hoc-aws-outage, netflix-2013-active-active-multi-region, whatsapp-2014-kien-truc-erlang, dream11-2021-scale-in-scale-out, doordash-2022-fault-injection, openai-2024-su-co-12-12, tigerbeetle-2026-protocol-aware-dst]
---
# Kiểm thử độ tin cậy (chaos, fault injection, mô phỏng tất định)

## Bài toán
Lỗi trong hệ phân tán là chắc chắn (máy chết, zone mất, dependency chậm, cấu hình sai), nhưng phần lớn lỗi nằm ở những tổ hợp hiếm mà test chức năng không chạm tới. Bài toán là **chủ động gây lỗi** để biết hệ thống phản ứng thế nào trước khi lỗi thật xảy ra: ở production (chaos), ở môi trường dev/CI (fault injection có hệ thống), hay trong một simulator chạy code thật (mô phỏng tất định), và kiểm cả bất biến nhìn từ client lẫn bên trong từng node.

Trang này nói về cách kiểm chứng độ bền. Kiến trúc nhiều vùng ở [[do-tin-cay-va-multi-region]]; cơ chế failover trong một cụm ở [[failover-va-replica]].

## Diễn tiến theo thời gian
- **2011 · Netflix:** sự cố AWS US-East là bài kiểm tra lớn đầu tiên; Chaos Monkey (giết instance ngẫu nhiên) đã có nhưng không mô phỏng mất cả một AZ, nên Chaos Gorilla ra đời. Diễn tập chỉ chứng minh được thứ nó mô phỏng. [[netflix-2011-bai-hoc-aws-outage]]
- **2011→2014 · WhatsApp (qua HighScalability):** tải tổng hợp không mô phỏng được thế giới thật ở quy mô hàng triệu kết nối mỗi máy, nên kiểm bằng traffic production: rẽ nhánh traffic sang hệ riêng, đưa một máy vào DNS vài lần để nhận gấp đôi, gấp ba tải. [[whatsapp-2014-kien-truc-erlang]]
- **2013 · Netflix:** diễn tập Split-brain (cắt mạng giữa region) và Chaos Kong (dồn phần lớn traffic sang một region hơn 24 giờ) trước khi tin active-active; Latency Monkey tiêm latency và lỗi theo phân phối cho trường hợp dependency hỏng một phần thời gian. [[netflix-2013-active-active-multi-region]]
- **2021 · Dream11:** game day hiệu năng (Torque) theo mức dự báo trước sự kiện lớn: tìm năng lực từng service, điểm bão hoà, hiệu ứng dây chuyền, kể cả giới hạn của cloud provider. [[dream11-2021-scale-in-scale-out]]
- **2021→2022 · DoorDash:** chaos ở production không hợp (khách mất đơn đồ ăn); thử Filibuster: phân tích tĩnh tìm lỗi có thể ở từng chỗ gọi RPC, tiêm có hệ thống (đơn lẻ rồi tổ hợp) khi chạy test chức năng, buộc developer viết assertion cho hành vi khi dependency lỗi; prototype trên hai service. [[doordash-2022-fault-injection]]
- **2024 · OpenAI:** sau sự cố control plane Kubernetes, cam kết test data plane sống không có control plane lâu hơn, và **cố ý rollout thay đổi xấu** để kiểm việc phát hiện và rollback; diễn tập thay nguyên một cụm. [[openai-2024-su-co-12-12]]
- **2025→2026 · TigerBeetle:** qua Jepsen (kiểm từ ngoài vào), rồi kiểm từ trong ra bằng mô phỏng tất định có hiểu giao thức: chạy code đồng thuận và storage thật trong simulator, kiểm checksum từng request đã commit, cấu trúc LSM và dữ liệu giống nhau từng byte giữa replica, liveness theo từng replica (tự khôi phục mà không cần cụm, chỉ lấy block thiếu). Assertion bật ở production hạ vi phạm an toàn thành mất khả dụng. [[tigerbeetle-2026-protocol-aware-dst]]

## Các lựa chọn và đánh đổi
| Lựa chọn | Được | Mất | Nguồn |
|---|---|---|---|
| Chaos ở production | Kiểm đúng môi trường thật, cả phản ứng của tổ chức | Khách có thể chịu lỗi; không hợp mọi sản phẩm | [[netflix-2013-active-active-multi-region]], [[doordash-2022-fault-injection]] |
| Fault injection có hệ thống lúc dev/CI | Phủ mọi lỗi ở từng chỗ gọi; rẻ, sớm | Cần instrumentation; chỉ kiểm được thứ test chức năng chạm tới | [[doordash-2022-fault-injection]] |
| Traffic production rẽ nhánh / dồn tải | Tải thật, hành vi thật | Phải chặn tác dụng phụ; khó kiểm soát | [[whatsapp-2014-kien-truc-erlang]] |
| Jepsen (từ ngoài vào) | Kiểm bất biến client thấy | Không thấy bất biến bên trong | [[tigerbeetle-2026-protocol-aware-dst]] |
| Mô phỏng tất định chạy code thật | Thời gian tăng tốc, tái hiện y hệt, kiểm bất biến nội bộ | Phải thiết kế tất định từ đầu | [[tigerbeetle-2026-protocol-aware-dst]] |

## Quy tắc rút ra
1. **Diễn tập chỉ chứng minh được thứ nó mô phỏng:** mất máy, mất zone, mất region, cắt mạng, dependency chậm một phần là các bài kiểm tra khác nhau. [[netflix-2011-bai-hoc-aws-outage]] [[netflix-2013-active-active-multi-region]]
2. **Staging nhỏ không bắt được lỗi tỉ lệ theo quy mô;** cần rollout theo pha có theo dõi cả hạ tầng nền, hoặc tải thật. [[openai-2024-su-co-12-12]] [[whatsapp-2014-kien-truc-erlang]]
3. **Kiểm cả đường phát hiện và rollback,** không chỉ đường chạy đúng: cố ý đẩy thay đổi xấu. [[openai-2024-su-co-12-12]]
4. **Tiêm lỗi có hệ thống thay vì ngẫu nhiên** để không bỏ sót đúng tổ hợp gây sự cố. [[doordash-2022-fault-injection]]
5. **Tính tất định là điều kiện thiết kế,** không thêm được sau, nếu muốn mô phỏng chạy code thật. [[tigerbeetle-2026-protocol-aware-dst]]

## Câu hỏi mở
- Mức đầu tư hợp lý cho diễn tập theo quy mô công ty: chưa có nguồn nêu ngưỡng (xem câu hỏi tương tự ở [[su-co-va-postmortem]]).
- Chưa có nguồn đo số lỗi tìm được bởi chaos so với fault injection hay mô phỏng trên cùng hệ.
- Ứng viên bổ sung trong sheet: Appian Jepsen (2 phần), Stripe 2026 test microservice bằng Spark, CockroachDB 2025 stress test.
- Liên hệ: [[do-tin-cay-va-multi-region]], [[failover-va-replica]], [[deploy-va-release-an-toan]], [[su-co-va-postmortem]].
