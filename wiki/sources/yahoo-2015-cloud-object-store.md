---
type: "source"
company: "Yahoo"
year: 2015
year_note: "Thân bài nói kế hoạch \"in 2015\"; trang không ghi ngày."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://yahooeng.tumblr.com/post/116391291701/yahoo-cloud-object-store-object-storage-at"
tags: "Ceph, Object storage, Erasure coding, Tail latency, Recovery"
concepts: ["object-storage-va-file-system", "failover-va-replica"]
fulltext: true
---
# Nhiều cluster Ceph nhỏ thay vì một cluster lớn (Yahoo, 2015)

**[[yahoo]] · 2015 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://yahooeng.tumblr.com/post/116391291701/yahoo-cloud-object-store-object-storage-at)

> Số liệu là theo Yahoo, 2015.

## Bối cảnh
Yahoo giữ hơn 250 tỉ object, nửa exabyte ảnh, video và file đính kèm, tăng 20–25% mỗi năm. Họ muốn bỏ thiết bị chuyên dụng để chạy trên server phổ thông, mỗi ứng dụng tự chọn mức giá và latency. Họ xem Swift, Ceph và vài sản phẩm thương mại, rồi chọn Ceph vì một hệ lo được cả object, block và file.

## Thay đổi chính
**Giữ cluster nhỏ.** Mỗi cluster Ceph chỉ khoảng 3 petabyte thô. Khi đĩa hỏng, Ceph chép lại dữ liệu và request đọc chậm đi; chặn cỡ cluster là chặn luôn mức ảnh hưởng. Nhiều cluster ghép thành một supercluster, và thư viện phía client hash object để chọn cluster.

**Mở rộng bằng supercluster mới.** Thêm máy vào cluster cũ sẽ khiến dữ liệu bị xếp lại, kéo dài thời gian chậm.

**Erasure coding 8/3.** Object chia thành 8 mảnh dữ liệu và 3 mảnh dự phòng, chịu được ba lỗi cùng lúc. Theo Yahoo phần thêm khoảng 30%, so với 200% khi giữ ba bản.

## Kéo latency xuống
Hơn 40 chỉnh sửa trong Ceph giảm trung bình 50%, và 70% ở p99,99. Ba cái chính:
- **Đọc thừa:** xin cả 11 mảnh, đủ 8 mảnh đầu tiên thì dựng object luôn. Latency trung bình giảm khoảng 40%.
- **Throttle phục hồi:** latency trung bình trong lúc phục hồi giảm khoảng 60%.
- **Chia bucket:** Ceph giữ danh sách của một bucket trên một node, và node đó thành hotspot. Yahoo chia nó ra nhiều node.

## Cái giá
Erasure coding chậm hơn replication một chút. Object vài KB chưa được tối ưu, và replication giữa các vùng vẫn do ứng dụng tự làm.

## Bài học cho SWE
- Khi phục hồi làm chậm request thì giới hạn cỡ cluster (vì ảnh hưởng của một lần hỏng không vượt quá cluster đó).
- Khi đọc nhiều mảnh song song thì xin dư vài mảnh (vì latency khỏi phụ thuộc mảnh chậm nhất).

## Liên quan
- [[object-storage-va-file-system]] · [[failover-va-replica]]
- [[yahoo-2015-sherpa-rocksdb]] · [[meta-2014-hdfs-raid]] (erasure coding trên HDFS)
