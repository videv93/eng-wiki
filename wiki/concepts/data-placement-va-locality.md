---
type: concept
name: Data placement và locality
sources: [netflix-2017-content-popularity, meta-2018-akkio, asana-2020-data-center-eu, meta-2020-shard-manager, meta-2020-workload-placement-fault-tolerance, atlassian-2021-data-residency, doordash-2024-zone-aware-routing, linkedin-2026-hdfs-block-placement, notion-2026-multi-region-data, zalando-2026-client-side-load-balancing]
---
# Data placement và locality

## Bài toán
Có nhiều máy, nhiều rack, nhiều region: bản copy nào nằm ở đâu? Đặt gần người dùng thì nhanh, đặt rải ra thì sống sót khi hỏng, đặt ít bản thì rẻ, và có khi luật chỉ cho đặt ở một nơi. Các mục tiêu này kéo về các hướng khác nhau. Câu trả lời lại cũ đi: người dùng di chuyển, dữ liệu nguội, máy bị thay.

## Diễn tiến theo thời gian
- **2017 · Netflix:** file được đặt gần người xem và copy nhiều bản theo độ phổ biến dự đoán. [[netflix-2017-content-popularity]]
- **2018 · Facebook:** Akkio dời từng microshard theo nơi truy cập ba ngày gần nhất và capacity còn trống. [[meta-2018-akkio]]
- **2019→2020 · Asana:** mỗi domain ở trọn một region; ràng buộc mỗi session chỉ đụng một domain shard. [[asana-2020-data-center-eu]]
- **2020 · Facebook:** Shard Manager tính việc gán shard cho server từ ràng buộc do owner khai báo. [[meta-2020-shard-manager]]
- **2020 · Facebook:** rải rack, capacity và shard qua fault domain, sau khi mất 3% server làm hỏng cả data center. [[meta-2020-workload-placement-fault-tolerance]]
- **2021 · Atlassian:** realm và shard khai báo region cho từng tenant; dời bằng cách copy hết rồi mới xoá. [[atlassian-2021-data-residency]]
- **2024 · DoorDash:** giữ traffic trong cùng AZ; phải dời service nhận nhiều traffic nhất mới tiết kiệm được. [[doordash-2024-zone-aware-routing]]
- **2026 · LinkedIn:** ba replica HDFS nằm ở ba upgrade domain, để tắt một nhóm máy không phải copy dữ liệu. [[linkedin-2026-hdfs-block-placement]]
- **2026 · Notion:** workspace ID quyết định region cho cả search, analytics và AI. [[notion-2026-multi-region-data]]
- **2026 · Zalando:** zone-aware routing làm mỗi pod gánh nhiều khoá hơn và tăng đọc DynamoDB; đang tắt. [[zalando-2026-client-side-load-balancing]]

## Các lựa chọn và đánh đổi
| Đặt theo | Được | Cái giá | Nguồn |
|---|---|---|---|
| Độ phổ biến | Nhiều traffic được phục vụ ở gần với ít đĩa | Phải dự đoán; phim mới chưa có lịch sử | [[netflix-2017-content-popularity]] |
| Nơi truy cập gần đây | Ít bản copy, latency thấp | Tra vị trí ở mỗi lần truy cập, hệ dời riêng | [[meta-2018-akkio]] |
| Ranh giới tenant | Cam kết được dữ liệu nằm ở đâu | Tenant có người dùng nhiều châu lục vẫn xa | [[atlassian-2021-data-residency]] [[asana-2020-data-center-eu]] |
| Nhóm máy hỏng hoặc bảo trì cùng nhau | Tắt một nhóm vẫn đủ replica | Phải dời dữ liệu cũ sang luật mới | [[linkedin-2026-hdfs-block-placement]] [[meta-2020-workload-placement-fault-tolerance]] |

## Quy tắc rút ra
1. **Chọn đơn vị dời có locality rõ:** một người, một tenant, một file. Đơn vị to trộn nhiều nhu cầu. [[meta-2018-akkio]] [[netflix-2017-content-popularity]]
2. **Replica phải theo đúng nhóm sẽ mất cùng lúc,** kể cả khi mất là do mình chủ động tắt. [[linkedin-2026-hdfs-block-placement]]
3. **Thêm trước, xoá sau.** Tới bước xoá mới hết đường quay lại. [[atlassian-2021-data-residency]]
4. **Dời dữ liệu cũng là tải.** Giới hạn số lần dời, hoặc gắn vào việc vốn đã phải làm. [[meta-2018-akkio]] [[linkedin-2026-hdfs-block-placement]]
5. **Đo xem traffic đi đâu trước khi tối ưu.** Một service có thể chiếm gần hết. [[doordash-2024-zone-aware-routing]]

## Câu hỏi mở
- Tenant có người dùng ở nhiều châu lục: Atlassian nêu vấn đề nhưng chưa nguồn nào có lời giải trọn vẹn.
- Chưa có nguồn đo chi phí của chính việc dời so với phần tiết kiệm được.
- Liên hệ: [[do-tin-cay-va-multi-region]], [[sharding-va-tach-database]], [[geospatial]].
- Liên hệ: [[service-mesh-va-load-balancing]] (giữ traffic trong zone bằng load balancer).
