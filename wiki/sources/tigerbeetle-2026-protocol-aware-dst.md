---
type: "source"
company: "TigerBeetle"
year: 2026
year_note: "Ngày đăng 2026-08-20 (trong URL)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "1. Bức tranh tổng thể"
url: "https://tigerbeetle.com/blog/2026-08-20-protocol-aware-dst"
tags: "Deterministic simulation testing, VOPR, Safety, Liveness, Viewstamped Replication, Strict serializability, Jepsen, Antithesis, Physical determinism, Assertion ở production, WAL checksum, Block repair"
concepts: ["kiem-thu-do-tin-cay", "failover-va-replica"]
fulltext: true
---
# Protocol-Aware Deterministic Simulation Testing

**[[tigerbeetle]] · 2026 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://tigerbeetle.com/blog/2026-08-20-protocol-aware-dst)

> Bài nhà cung cấp; mọi nhận định ghi "theo TigerBeetle".

## Bối cảnh
- TigerBeetle dùng Viewstamped Replication (VSR): **liveness** là còn phản hồi khi đa số replica sống; **safety** là các replica thống nhất thứ tự (dẫn tới strict serializability).
- Năm 2025 họ đã qua **Jepsen** (kiểm tra từ ngoài vào qua API, sinh input ngẫu nhiên, fault injection): không thấy vi phạm strict serializability. Theo TigerBeetle, kiểm tra từ ngoài vào (Jepsen, hay hypervisor deterministic kiểu Antithesis) không thấy được bất biến nằm dưới ranh giới API; với hạ tầng nền tảng phải kiểm thêm **từ trong ra**.

## Thay đổi chính
- **Deterministic cả logic lẫn vật lý:** như FoundationDB, code DB deterministic và tránh multithreading ở control plane; thêm nữa các replica hội tụ về trạng thái **giống nhau từng byte**. Nhờ đó chạy được **code đồng thuận và storage thật** trong simulator VOPR: network, đĩa, thời gian đều giả lập; cả cluster chạy trong một process, thời gian tăng tốc nhiều bậc; sinh ngẫu nhiên network partition, hỏng đĩa, crash replica khi client đang ghi; lỗi tìm được thì tái hiện y hệt.
- **Bất biến an toàn sâu:** ở production, assertion bật sẵn và **crash replica khi phát hiện vi phạm** (hạ vi phạm an toàn thành mất khả dụng), nhưng chỉ kiểm được rẻ (WAL so khi nhận commit, `checkpoint_id` của LSM). Trong simulator thì kiểm đắt hơn: mọi request đã commit có checksum khớp giữa mọi replica; cấu trúc manifest LSM khớp hoàn toàn; checksum dữ liệu thật (superblock, grid, phản hồi client) để khẳng định giống nhau từng byte.
- **Liveness theo từng replica:** đa số sống có thể che giấu replica bị kẹt. Kiểm: replica không hỏng đầu WAL thì **không bao giờ** phải nhờ cluster để khôi phục (nếu không, cả cluster cùng khởi động lại có thể kẹt); khi mỗi replica thiếu 6/9 block nhưng gộp lại vẫn đủ, mỗi replica phải tự sửa bằng cách lấy **đúng các block thiếu** từ replica khác (nhờ deterministic vật lý), thay vì chép toàn bộ trạng thái như phần lớn consensus protocol.
- Cũng dùng simulator để hỏi "nếu… thì sao" bằng vài chục dòng code và đo tối ưu giao thức không bị nhiễu phần cứng.

## Bài học cho SWE
- Thiết kế cho determinism từ đầu là điều kiện để mô phỏng chạy code thật; khó thêm vào sau.
- Kiểm hệ phân tán ở hai tầng: hành vi nhìn từ client và bất biến bên trong từng node.
- Assertion bật ở production biến lỗi im lặng (dữ liệu sai) thành lỗi ồn (node chết), dễ phát hiện và rẻ hơn.

## Liên quan
- [[tigerbeetle-2024-transaction-processing]] · [[tigerbeetle-2026-trillion-transactions]] · [[doordash-2022-fault-injection]]
- [[kiem-thu-do-tin-cay]] · [[failover-va-replica]]
