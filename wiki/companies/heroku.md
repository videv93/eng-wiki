---
type: "company"
name: "Heroku"
years: "2018–2018"
sources: 1
---
# Heroku

## Mạch tiến hoá
Nền tảng PaaS, quản lý hàng triệu database cho khách. Nguồn duy nhất trong wiki là bài 6/2018: vá một lỗ hổng Redis bị cấm công bố trên toàn fleet trong năm tuần nhờ image bất biến, thay standby trước rồi failover trong cửa sổ maintenance của từng khách, và lên lịch thay máy theo giờ làm việc của on-call engineer [[heroku-2018-rolling-redis-fleet]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2018 | 3. Quy mô lớn | Fleet roll Redis (CVE-2018-11218): image mới, thay standby, failover theo cửa sổ maintenance, giới hạn song song, chỉ chạy trong giờ làm việc của on-call; xong trong 5 tuần. | [[heroku-2018-rolling-redis-fleet]] |

## Concept liên quan
- [[bao-mat-ha-tang-va-secret]]
- [[failover-va-replica]]
- [[tu-dong-hoa-van-hanh]]
- [[xu-ly-su-co-va-on-call]]
