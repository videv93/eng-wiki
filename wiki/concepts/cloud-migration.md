---
type: concept
name: Cloud migration
sources: [netflix-2016-cloud-migration, netflix-2016-billing-migration-phan-1, capitalone-2017-mobile-len-aws, spotify-2019-roi-data-center-gcp, atlassian-2020-identity-len-aws, airbnb-2021-hieu-qua-chi-phi-cloud, stackoverflow-2023-teams-len-azure, stackoverflow-2023-teams-len-azure-phan-2, basecamp-2023-roi-cloud, stackoverflow-2025-site-public-len-cloud, istio-2026-roi-gcp-sang-aws]
---
# Cloud migration

## Bài toán
Dời cả hệ thống sang một nơi chạy khác trong khi người dùng vẫn đang dùng. Ba câu hỏi lặp lại ở mọi nguồn: **dời nguyên trạng hay viết lại**, **dời cái gì trước**, và **chi phí thật sau khi dời**. Phần nguy hiểm nhất là giai đoạn chạy cả hai nơi, nên nhiều lựa chọn thực ra là cách rút ngắn nó. Trang này nói về việc đổi nơi chạy; kỹ thuật đổi database không downtime nằm ở [[migration-khong-downtime]].

## Diễn tiến theo thời gian
- **2008→2016 · Netflix:** không dời nguyên trạng mà xây lại cho cloud, mất bảy năm. [[netflix-2016-cloud-migration]]
- **2015→2018 · Spotify:** dời nguyên trạng trước, mỗi team một sprint hai tuần, rồi đóng bốn data center. [[spotify-2019-roi-data-center-gcp]]
- **2016 · Netflix:** billing là mảnh cuối cùng, chuyển sau khi đã dọn bớt dữ liệu và chia nhỏ code. [[netflix-2016-billing-migration-phan-1]]
- **2017 · Capital One:** giành quyền điều khiển traffic trước, rồi đi từ 1% tới 50%. [[capitalone-2017-mobile-len-aws]]
- **2020 · Atlassian:** business logic lên AWS trước, dữ liệu là một pha riêng. [[atlassian-2020-identity-len-aws]]
- **2021 · Airbnb:** đã ở trên cloud từ đầu, phải học cách biết tiền đi đâu. [[airbnb-2021-hieu-qua-chi-phi-cloud]]
- **2023 · Stack Overflow:** Teams tách khỏi hạ tầng chung ngay trong data center rồi mới lift and shift lên Azure. [[stackoverflow-2023-teams-len-azure]] [[stackoverflow-2023-teams-len-azure-phan-2]]
- **2023 · 37signals:** đi ngược lại, đưa ba ứng dụng từ Kubernetes trên cloud về máy của mình. [[basecamp-2023-roi-cloud]]
- **2025 · Stack Overflow:** site public lên GCP trước hạn chót đóng cửa data center, load test làm trước tiên. [[stackoverflow-2025-site-public-len-cloud]]
- **2026 · Istio:** đổi từ GCP sang AWS, tắt địa chỉ cũ từng đợt ngắn để tìm người còn dùng. [[istio-2026-roi-gcp-sang-aws]]

## Các lựa chọn và đánh đổi
| Cách | Hợp khi | Cái giá | Nguồn |
|---|---|---|---|
| Lift and shift | Cần rút ngắn giai đoạn chạy hai nơi | Mang theo giới hạn cũ | [[spotify-2019-roi-data-center-gcp]] [[stackoverflow-2023-teams-len-azure-phan-2]] |
| Viết lại cho cloud | Kiến trúc cũ chính là lý do phải đi | Mất nhiều năm | [[netflix-2016-cloud-migration]] |
| Code trước, dữ liệu sau | Monolith tách được theo mảng | Một thời gian code trên cloud gọi về data center | [[atlassian-2020-identity-len-aws]] |
| Rời cloud | Ứng dụng đơn giản, team đã quen tự vận hành | Tự lo lại cấp máy, database, DNS | [[basecamp-2023-roi-cloud]] |

## Quy tắc rút ra
1. **Nắm bộ điều hướng traffic trước tiên.** Mọi bước sau chỉ còn là đổi tỉ lệ. [[capitalone-2017-mobile-len-aws]]
2. **Test hiệu năng lại từ đầu.** Phần cứng dư ở data center che lỗi. [[capitalone-2017-mobile-len-aws]] [[stackoverflow-2025-site-public-len-cloud]]
3. **Bắt đầu từ thứ ít quan trọng, để thứ nhạy cảm nhất đi cuối.** [[basecamp-2023-roi-cloud]] [[netflix-2016-cloud-migration]]
4. **Cho việc dời một khoảng thời gian và đội riêng.** [[spotify-2019-roi-data-center-gcp]] [[stackoverflow-2025-site-public-len-cloud]]
5. **Gắn chi phí với chủ ngay khi lên cloud.** Máy thừa không làm hỏng gì nên không ai thấy. [[airbnb-2021-hieu-qua-chi-phi-cloud]]

## Câu hỏi mở
- Spotify coi dời nguyên trạng là an toàn hơn, Netflix coi đó là mang theo mọi vấn đề cũ. Hai bên có mục tiêu khác nhau, và chưa nguồn nào so hai cách trên cùng một hệ.
- Chưa nguồn nào công bố tổng chi phí trước và sau khi dời, kể cả chiều rời cloud.
- Liên hệ: [[chi-phi-ha-tang]], [[migration-khong-downtime]], [[load-test-va-capacity]], [[monolith-va-microservices]].
