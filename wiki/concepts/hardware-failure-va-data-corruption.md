---
type: concept
name: Hardware failure và data corruption
sources: [meta-2014-ios-file-corruption, meta-2014-hdfs-raid, dropbox-2016-pocket-watch, meta-2017-halo-hardware-analytics, cloudflare-2018-loi-cpu-broadwell, yelp-2018-black-box-auditing, meta-2020-hardware-remediation, meta-2021-silent-data-corruption, discord-2022-super-disk, meta-2022-silent-errors, rubrik-2026-cpu-tinh-sai, redpanda-2026-kafka-compaction-lech-replica, cloudflare-2023-af-xdp-race]
---
# Hardware failure và data corruption

## Bài toán
Máy chết thì dễ thấy, và replica lo được. Khó hơn là máy **vẫn chạy mà cho kết quả sai**: đĩa trả nhầm bit, CPU tính sai một lệnh, hay một replica giữ dữ liệu mà các replica khác đã xoá. Không có gì crash, nên dữ liệu hỏng được copy tiếp và lộ ra sau nhiều tháng. Bài toán là phát hiện, rồi tìm ra đúng chỗ hỏng.

## Diễn tiến theo thời gian
- **2014 · Facebook:** file SQLite trên iOS bị hỏng do network stack ghi nhầm; bắt bằng file mồi. [[meta-2014-ios-file-corruption]]
- **2014 · Facebook:** HDFS RAID thay bớt replica bằng parity cho dữ liệu nguội. [[meta-2014-hdfs-raid]]
- **2016 · Dropbox:** hơn nửa tải đĩa của Magic Pocket dành cho verifier; cố ý làm hỏng staging để thử chúng. [[dropbox-2016-pocket-watch]]
- **2017 · Facebook:** gom tín hiệu phần cứng của cả fleet để tìm lỗi mang tính hệ thống. [[meta-2017-halo-hardware-analytics]]
- **2017→2018 · Cloudflare:** core dump vô lý mỗi ngày dẫn tới một lỗi của CPU Broadwell. [[cloudflare-2018-loi-cpu-broadwell]]
- **2018 · Yelp:** kiểm MySQL và Redshift bằng độ giống, vì hai đầu không bao giờ khớp cùng lúc. [[yelp-2018-black-box-auditing]]
- **2020 · Facebook:** máy lỗi tự được phát hiện, sửa hoặc chuyển thành ticket. [[meta-2020-hardware-remediation]]
- **2021 · Facebook:** một core tính sai một phép luỹ thừa, làm mất file mà không báo lỗi. [[meta-2021-silent-data-corruption]]
- **2022 · Discord:** ghép Local SSD với Persistent Disk, vì ScyllaDB tự tắt khi gặp bad sector. [[discord-2022-super-disk]]
- **2022 · Meta:** tìm CPU lỗi bằng test lúc bảo trì và test ngắn trong production. [[meta-2022-silent-errors]]
- **2023 · Cloudflare:** packet hỏng trong AF_XDP: race ở driver `veth` làm lộ ô queue chưa được ghi, một frame bị dùng hai lần. Bắt được nhờ ftrace dạng vòng tròn và giá trị đánh dấu. [[cloudflare-2023-af-xdp-race]]
- **2024→2026 · Rubrik:** một lệnh CPU sai một bit làm dữ liệu mã hoá không mở được. [[rubrik-2026-cpu-tinh-sai]]
- **2026 · Redpanda:** compaction của Kafka xoá tombstone quá sớm, replica quay lại mang dữ liệu đã xoá. [[redpanda-2026-kafka-compaction-lech-replica]]

## Các lựa chọn và đánh đổi
| Cách phát hiện | Bắt được | Bỏ sót hoặc tốn | Nguồn |
|---|---|---|---|
| Quét lại toàn bộ dữ liệu | Hỏng âm thầm trên đĩa, index sai | Nhiều I/O | [[dropbox-2016-pocket-watch]] |
| Checksum hoặc authentication tag | Sai ngay khi đọc | Không nói máy nào gây ra | [[rubrik-2026-cpu-tinh-sai]] |
| Assertion trên hot path | Đúng bước và đúng máy gây lỗi | Thêm việc mỗi lần ghi | [[rubrik-2026-cpu-tinh-sai]] |
| Test CPU định kỳ | Máy lỗi trước khi hại dữ liệu | Chỉ các lệnh có trong test | [[meta-2022-silent-errors]] |
| So hai đầu pipeline | Lỗi ở bất kỳ bước nào | Hai đầu luôn lệch nhịp, phải đo độ giống | [[yelp-2018-black-box-auditing]] |

## Quy tắc rút ra
1. **Replica không cứu được thứ chưa ai biết là hỏng.** Đo thời gian phát hiện. [[dropbox-2016-pocket-watch]]
2. **Ghi tên máy và model phần cứng cùng mỗi lỗi hiếm.** Lỗi phần cứng chỉ lộ ra khi nhóm lại. [[cloudflare-2018-loi-cpu-broadwell]] [[rubrik-2026-cpu-tinh-sai]]
3. **Giữ checksum độc lập với định dạng lưu.** Nó vừa phát hiện vừa giúp khôi phục. [[rubrik-2026-cpu-tinh-sai]]
4. **Cố ý làm hỏng để thử phép kiểm.** [[dropbox-2016-pocket-watch]]
5. **Xoá vĩnh viễn thì cần mọi replica xác nhận,** không chỉ chờ hết giờ. [[redpanda-2026-kafka-compaction-lech-replica]]
6. **Lỗi hiếm thì ghi vòng tròn và dừng lúc phát hiện sai;** chọn điều kiện kiểm tra chặt nhất để dừng gần chỗ hỏng. [[cloudflare-2023-af-xdp-race]]

## Câu hỏi mở
- Bao nhiêu phần là phần cứng, bao nhiêu là bug phần mềm: chưa có nguồn nào thống kê trên cùng một hệ.
- Trên cloud, khách khó biết máy vật lý bên dưới; Rubrik mất hai máy trước khi giữ được một. Chưa có nguồn từ phía nhà cung cấp cloud.
- Liên hệ: [[tu-dong-hoa-van-hanh]], [[failover-va-replica]], [[kiem-thu-do-tin-cay]], [[ledger-va-doi-soat-tien]].
