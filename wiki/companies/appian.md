---
type: "company"
name: "Appian"
years: "2019–2019"
sources: 2
---
# Appian

## Mạch tiến hoá
Nguồn duy nhất của Appian (nền tảng low-code) trong wiki là series 2019 về kiểm data store cam kết linearizability ở cấu hình HA (leader ghi, replica đọc) bằng Jepsen: chạy trong Docker với Kafka/Zookeeper đứng ngoài tầm gây lỗi [[appian-2019-jepsen-chaos-testing-phan-1]], rồi đưa vào Jenkins trên mỗi thay đổi vào master, phân biệt "phát hiện vi phạm" với "test hỏng" [[appian-2019-jepsen-chaos-testing-phan-2]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2019 | 3. Quy mô lớn | Jepsen trong Docker kiểm linearizability và read-your-own-writes của cấu hình HA; Knossos kiểm lịch sử thao tác. | [[appian-2019-jepsen-chaos-testing-phan-1]] |
| 2019 | 3. Quy mô lớn | Đưa Jepsen vào Jenkins: dịch vụ đi kèm ngoài tầm nemesis, credential qua biến môi trường, kết quả UNSTABLE/FAILURE. | [[appian-2019-jepsen-chaos-testing-phan-2]] |

## Concept liên quan
- [[ci-va-build-quy-mo-lon]]
- [[kiem-thu-do-tin-cay]]
