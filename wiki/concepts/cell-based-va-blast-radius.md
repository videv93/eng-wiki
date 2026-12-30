---
type: concept
name: Cell-based và blast radius
sources: [amazon-2020-shuffle-sharding-route-53, amazon-2020-static-stability-az, grafana-2021-shuffle-sharding-cortex, slack-2023-kien-truc-cell, doordash-2024-zone-aware-routing, redpanda-2025-su-co-gcp, uber-2026-m3db-subcluster, render-2024-su-co-restart-toan-bo]
---
# Cell-based và blast radius

## Bài toán
Thêm bản sao chống được một máy hỏng. Nó không chống được lỗi mà **mọi bản sao cùng gặp**: request độc hại, tenant quá tải, deploy sai, hay một AZ lúc được lúc không. Blast radius là phần hệ thống mất theo khi một thứ hỏng. Muốn nó nhỏ thì phải chia hệ thành những phần không phụ thuộc nhau, và trả giá bằng công suất dự phòng cùng công vận hành.

## Diễn tiến theo thời gian
- **2020 · Amazon:** Route 53 cho mỗi domain bốn trong 2.048 name server ảo, để tấn công vào một domain không lan sang domain khác. [[amazon-2020-shuffle-sharding-route-53]]
- **2020 · Amazon:** cấp sẵn công suất cho lúc mất một AZ, và giữ traffic của service nền tảng trong cùng AZ. [[amazon-2020-static-stability-az]]
- **2021 · Grafana Labs:** áp dụng shuffle sharding cho Cortex; mô phỏng để chọn số node mỗi tenant giữa cô lập và cân tải. [[grafana-2021-shuffle-sharding-cortex]]
- **2021→2023 · Slack:** một AZ lỗi chập chờn mà multi-AZ không che được; biến AZ thành cell và thêm nút rút traffic. [[slack-2023-kien-truc-cell]]
- **2024 · DoorDash:** cell cô lập nhiều AZ; ưu tiên gọi trong AZ, lần này vì chi phí truyền dữ liệu. [[doordash-2024-zone-aware-routing]]
- **2024 · Render:** code control plane chỉ cần chạm vài tài nguyên nhưng có quyền restart mọi service của khách, ở mọi region. [[render-2024-su-co-restart-toan-bo]]
- **2025 · Redpanda (nhà cung cấp):** GCP sập toàn cầu mà cluster của khách vẫn chạy, vì mỗi cluster tự chứa metadata của nó. [[redpanda-2025-su-co-gcp]]
- **2026 · Uber:** chia cluster M3DB thành subcluster không chung shard, để một node hỏng không kéo phần lớn cluster vào việc phục hồi. [[uber-2026-m3db-subcluster]]

## Các lựa chọn và đánh đổi
| Ranh giới | Chặn được | Cái giá | Nguồn |
|---|---|---|---|
| AZ là cell | Lỗi của một AZ, kể cả gray failure | Cấp dư công suất; mọi service phải giữ traffic trong AZ | [[slack-2023-kien-truc-cell]], [[amazon-2020-static-stability-az]] |
| Shuffle sharding theo tenant | Request độc hại, tenant quá tải | Client phải retry; tải khó đều hơn | [[amazon-2020-shuffle-sharding-route-53]], [[grafana-2021-shuffle-sharding-cortex]] |
| Subcluster trong một database | Ảnh hưởng khi phục hồi, bảo trì song song được | Chỉ scale theo bội số của subcluster | [[uber-2026-m3db-subcluster]] |
| Mỗi khách một cluster tự chứa | Lỗi của dịch vụ trung tâm | Nhiều cluster phải vận hành | [[redpanda-2025-su-co-gcp]] |

## Quy tắc rút ra
1. **Chọn ranh giới theo kiểu lỗi muốn chặn.** AZ không chặn được request độc hại; shard theo tenant không chặn được AZ hỏng. [[amazon-2020-static-stability-az]] [[amazon-2020-shuffle-sharding-route-53]]
2. **Đường thoát không được cần control plane.** Rút traffic hay chạy bằng phần đã có sẵn, đừng tạo máy mới giữa incident. [[amazon-2020-static-stability-az]] [[slack-2023-kien-truc-cell]]
3. **Cluster to lên thì xác suất hỏng quorum cũng tăng,** nên cô lập phải tính lại theo kích thước. [[grafana-2021-shuffle-sharding-cortex]]
4. **Tìm thứ còn nằm ngoài cell.** Service ở cell chung hay load balancer ở giữa phá ranh giới. [[doordash-2024-zone-aware-routing]]

## Câu hỏi mở
- Chưa có nguồn nào kể cách **chuyển một khách từ cell này sang cell khác** khi cell đầy.
- Chưa có nguồn nêu chi phí công suất dự phòng thật sự của kiến trúc cell.
- Lớp định tuyến vào cell là phần dùng chung còn lại; chỉ Slack mô tả cách nhân bản nó.
- Liên hệ: [[do-tin-cay-va-multi-region]], [[multi-tenancy-va-co-lap-tenant]], [[sharding-va-tach-database]].
