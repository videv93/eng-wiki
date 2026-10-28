---
type: "company"
name: "Disney Hotstar"
years: "2018–2020"
sources: 6
---
# Disney Hotstar

## Mạch tiến hoá
Traffic "sóng thần" của cricket: đỉnh user đồng thời 4,7 triệu (2017) → 10,3 triệu (2018) → 25 triệu (2019). Sau IPL 2018, EC2 + ASG không theo kịp (khởi động chậm, giới hạn region, bị throttle API), nên họ chuyển sang Kubernetes [[hotstar-2020-ec2-sang-container]] và tự viết auto-scaler với buffer theo thời gian scale-up [[hotstar-2019-traffic-song-than]]. Từ 2018 Hotstar đã chạy phần không giữ trạng thái (service stateless, task node EMR, máy load test) trên EC2 Spot để giảm chi phí [[hotstar-2018-ec2-spot]]. Cũng năm 2020, Platform Team đổi CI/CD sang GoCD trên Kubernetes để biết chính xác artifact nào đang ở production [[hotstar-2020-gocd-tren-kubernetes]]. Cùng năm 2019, Social Feed realtime cần pub/sub cho 50 triệu kết nối: họ bỏ cơ chế cluster của broker MQTT, để mỗi node subscribe tự kéo tin từ node publish [[hotstar-2019-pubsub-50m-ket-noi]]. Đầu 2020, đội security mới lập siết hơn 20 tài khoản cloud trước mùa cricket bằng giám sát realtime vi phạm mới và dọn dần vi phạm cũ [[hotstar-2020-infrastructure-security-as-a-product]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2018 | 3. Quy mô lớn | IPL 2018 trên EC2/ELB, 10,3M user đồng thời; scale trước sự kiện vì không tin ASG. | [[hotstar-2020-ec2-sang-container]] |
| 2018 | 2. Tăng trưởng | EC2 Spot cho service stateless, task node EMR và máy tạo tải; tiết kiệm 75–80%. | [[hotstar-2018-ec2-spot]] |
| 2019 | 3. Quy mô lớn | 40–50 ứng dụng lõi lên Kubernetes; auto-scaler theo traffic/bậc thang; 25M user đồng thời. | [[hotstar-2020-ec2-sang-container]] |
| 2019 | 3. Quy mô lớn | Buffer +2M user / +30% trong sự kiện live; hơn 2 lần tải với ít hơn 10 lần compute (theo Hotstar). | [[hotstar-2019-traffic-song-than]] |
| 2019 | 3. Quy mô lớn | Pub/sub MQTT (EMQX) cho Social Feed IPL: tách node publish, ELB pre-warm, reverse bridge thay cluster; 50 triệu kết nối với 200 node. | [[hotstar-2019-pubsub-50m-ket-noi]] |
| 2020 | 3. Quy mô lớn | CI/CD: Jenkins → GoCD trên Kubernetes; elastic agent lấy secret từ Vault, pipeline và cấu hình GoCD là code, tự viết backup và exporter. | [[hotstar-2020-gocd-tren-kubernetes]] |
| 2020 | 3. Quy mô lớn | Security hạ tầng như sản phẩm: control line + mop-up, snapshot tài nguyên AWS dùng chung, chống subdomain takeover, quyền có thời hạn. | [[hotstar-2020-infrastructure-security-as-a-product]] |

## Concept liên quan
- [[bao-mat-ha-tang-va-secret]]
- [[chi-phi-ha-tang]]
- [[ci-va-build-quy-mo-lon]]
- [[deploy-va-release-an-toan]]
- [[hot-partition-va-thundering-herd]]
- [[load-test-va-capacity]]
- [[migration-khong-downtime]]
- [[nen-tang-noi-bo-cho-service]]
- [[realtime-va-fan-out]]
