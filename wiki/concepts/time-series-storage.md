---
type: concept
name: Time series storage
sources: [meta-2017-beringei-time-series, netflix-2014-atlas, pinterest-2018-goku, netflix-2018-time-series-storage-phan-1, netflix-2018-time-series-storage-phan-2, allegro-2021-mongodb-time-series, uber-2024-nang-cap-m3db, netflix-2024-timeseries-abstraction, prometheus-2026-composite-samples, uber-2026-m3db-subcluster, grafana-2021-shuffle-sharding-cortex, grab-2019-presto-talariadb]
---
# Time series storage

## Bài toán
Dữ liệu theo thời gian ghi nhiều, gần như không sửa, và giá trị giảm nhanh theo tuổi. Hai loại hay bị gộp làm một:
- **Metric:** số đo lặp lại đều đặn. Khó ở **cardinality**, tức số tổ hợp nhãn.
- **Event theo thời gian** (lượt xem, trace): mỗi bản ghi có nội dung riêng. Khó ở **hot partition** và ở việc đọc một khoảng dài.

## Diễn tiến theo thời gian
- **2012→2014 · Netflix:** Atlas để gần như mọi metric truy vấn được trong RAM, chia cluster theo tuổi; rollup bỏ chiều theo node. [[netflix-2014-atlas]]
- **2013→2017 · Facebook:** TSDB trên HBase không đọc kịp, nên giữ 24 giờ trong RAM, nén theo delta-of-delta và XOR. [[meta-2017-beringei-time-series]]
- **2018 · Pinterest:** Goku thay OpenTSDB bằng cùng ý tưởng nén, thêm inverted index và gộp tại node chứa dữ liệu. [[pinterest-2018-goku]]
- **2018 · Netflix:** lịch sử xem trên Cassandra tách phần mới không nén và phần cũ nén. [[netflix-2018-time-series-storage-phan-1]]
- **2018 · Netflix:** rồi tách cluster theo loại dữ liệu và theo tuổi, dữ liệu càng cũ càng ít chi tiết. [[netflix-2018-time-series-storage-phan-2]]
- **2019 · Grab:** TalariaDB chỉ giữ một giờ gần nhất, lưu cả lô theo cột, key là tên event cộng thời gian; không có bản sao. [[grab-2019-presto-talariadb]]
- **2021 · Allegro (thí nghiệm trên laptop):** time series collection của MongoDB nhỏ hơn và gộp nhanh hơn, đổi lại không sửa, không có index phụ mặc định. [[allegro-2021-mongodb-time-series]]
- **2021 · Grafana Labs:** cluster Cortex càng nhiều node càng dễ mất quorum; shuffle sharding cô lập tenant để lên được hàng trăm node. [[grafana-2021-shuffle-sharding-cortex]]
- **2024 · Uber:** nâng M3DB sau ba năm; cấu hình bootstrap sai làm hai trong ba replica mất cùng một khoảng dữ liệu. [[uber-2024-nang-cap-m3db]]
- **2024 · Netflix:** lớp chung cho event theo thời gian: một bảng mỗi khoảng thời gian, thêm bucket để tránh hot partition. [[netflix-2024-timeseries-abstraction]]
- **2026 · Prometheus:** chuyển histogram từ nhiều series sang một mẫu phức hợp, vì mỗi bucket là một series tốn chỗ trong index. [[prometheus-2026-composite-samples]]
- **2026 · Uber:** chia cluster M3DB thành subcluster để một node hỏng không kéo theo phần lớn cluster. [[uber-2026-m3db-subcluster]]

## Các lựa chọn và đánh đổi
| Lựa chọn | Hợp khi | Cái giá | Nguồn |
|---|---|---|---|
| TSDB in-memory cho cửa sổ gần | Cảnh báo và tool tự động cần query nhanh | RAM đắt; dữ liệu cũ cần đường khác | [[netflix-2014-atlas]], [[meta-2017-beringei-time-series]], [[pinterest-2018-goku]] |
| TSDB phân tán có replica | Phải giữ metric bền qua restart | Rollout từng node, bootstrap dễ sai | [[uber-2024-nang-cap-m3db]], [[uber-2026-m3db-subcluster]] |
| Lớp mỏng trên Cassandra | Event có nội dung, giữ lâu | Phải tự chia bucket, đọc khoảng dài tốn fan-out | [[netflix-2024-timeseries-abstraction]] |
| Tính năng có sẵn của database đang dùng | Tải vừa, query chủ yếu theo thời gian | Giới hạn về sửa, xoá, index | [[allegro-2021-mongodb-time-series]] |

## Quy tắc rút ra
1. **Chia theo tuổi trước, tối ưu sau.** Mỗi tuổi có mức chi tiết, dự phòng và chi phí riêng. [[netflix-2014-atlas]] [[netflix-2018-time-series-storage-phan-2]]
2. **Bỏ chiều gây churn khỏi dữ liệu lịch sử.** Tên node đổi mỗi lần deploy làm index phình. [[netflix-2014-atlas]]
3. **Gộp ở nơi chứa dữ liệu,** đừng kéo điểm thô về một máy. [[pinterest-2018-goku]]
4. **Cấu hình partition gắn với khoảng thời gian,** để đoán sai chỉ hỏng một khoảng. [[netflix-2024-timeseries-abstraction]]
5. **Kiểm đường phục hồi của replica trước khi restart hàng loạt.** [[uber-2024-nang-cap-m3db]]

## Câu hỏi mở
- Chưa có nguồn nào kể cách chặn một team tạo quá nhiều series trước khi nó làm sập hệ; Netflix chỉ nói đó nên là quyết định về chi phí.
- Goku lẫn Beringei để ngỏ phần dữ liệu cũ hơn một ngày.
- Chưa có nguồn so sánh chi phí tự vận hành TSDB với thuê ngoài.
- Liên hệ: [[observability-va-monitoring]], [[data-retention-va-xoa-du-lieu]], [[hot-partition-va-thundering-herd]].
