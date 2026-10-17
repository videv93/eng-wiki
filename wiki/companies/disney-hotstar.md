---
type: "company"
name: "Disney Hotstar"
years: "2019–2020"
sources: 2
---
# Disney Hotstar

## Mạch tiến hoá
Traffic "sóng thần" của cricket: đỉnh user đồng thời 4,7 triệu (2017) → 10,3 triệu (2018) → 25 triệu (2019). Sau IPL 2018, EC2 + ASG không theo kịp (khởi động chậm, giới hạn region, bị throttle API), nên họ chuyển sang Kubernetes [[hotstar-2020-ec2-sang-container]] và tự viết auto-scaler với buffer theo thời gian scale-up [[hotstar-2019-traffic-song-than]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2018 | 3. Quy mô lớn | IPL 2018 trên EC2/ELB, 10,3M user đồng thời; scale trước sự kiện vì không tin ASG. | [[hotstar-2020-ec2-sang-container]] |
| 2019 | 3. Quy mô lớn | 40–50 ứng dụng lõi lên Kubernetes; auto-scaler theo traffic/bậc thang; 25M user đồng thời. | [[hotstar-2020-ec2-sang-container]] |
| 2019 | 3. Quy mô lớn | Buffer +2M user / +30% trong sự kiện live; hơn 2 lần tải với ít hơn 10 lần compute (theo Hotstar). | [[hotstar-2019-traffic-song-than]] |

## Concept liên quan
- [[chi-phi-ha-tang]]
- [[hot-partition-va-thundering-herd]]
- [[migration-khong-downtime]]
- [[nen-tang-noi-bo-cho-service]]
