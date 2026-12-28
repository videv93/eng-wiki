---
type: concept
name: Counter và aggregation gần đúng
sources: [meta-2008-election-counter, reddit-2017-view-counting, meta-2018-hyperloglog-presto, pinterest-2018-dem-hanh-dong-quang-cao, cloudflare-2020-bloom-filter-cham, linkedin-2021-theta-sketch, uber-2024-dem-chuyen-bang-pinot, netflix-2024-distributed-counter, grab-2025-counter-trong-ram, grab-2026-counter-storage, uber-2026-count-distinct-chinh-xac]
---
# Counter và aggregation gần đúng

## Bài toán
Đếm trên một máy là một phép cộng. Đếm ở quy mô lớn thì mọi writer tranh nhau một dòng, retry cộng hai lần, và "bao nhiêu **người khác nhau**" buộc phải nhớ từng người. Lối ra gần như luôn là bỏ bớt một thứ: độ chính xác, freshness, hoặc độ bền.

## Diễn tiến theo thời gian
- **2008 · Facebook:** counter ngày bầu cử cộng từ log, nhân key ra 20 bản cache cho hàng triệu browser. [[meta-2008-election-counter]]
- **2017 · Reddit:** HyperLogLog trong Redis đếm người xem từng bài, 12 KB thay cho 8 MB. [[reddit-2017-view-counting]]
- **2018 · Facebook:** Presto lưu sketch HLL lại để cộng dồn thay vì quét lại dữ liệu gốc. [[meta-2018-hyperloglog-presto]]
- **2018 · Pinterest:** Aperture giữ event gốc theo bucket thời gian, dedup và đếm lúc đọc. [[pinterest-2018-dem-hanh-dong-quang-cao]]
- **2020 · Cloudflare:** bloom filter không vừa L3 cache thua hash table đơn giản. [[cloudflare-2020-bloom-filter-cham]]
- **2021 · LinkedIn:** theta sketch để ước lượng giao của nhiều tập, việc HLL không làm được. [[linkedin-2021-theta-sketch]]
- **2024 · Uber:** đếm chuyến trên Pinot; bloom filter bỏ qua 99% segment phải mở. [[uber-2024-dem-chuyen-bang-pinot]]
- **2024 · Netflix:** lưu từng event rồi cộng dồn ở nền trong khoảng thời gian đã đóng. [[netflix-2024-distributed-counter]]
- **2025 · Grab:** cộng trong RAM ứng dụng rồi ghi gộp, lệnh cập nhật giảm từ 140 xuống 45 QPS. [[grab-2025-counter-trong-ram]]
- **2026 · Grab:** mỗi counter một record chứa map theo thời gian, thay cho mỗi bucket một dòng. [[grab-2026-counter-storage]]
- **2026 · Uber:** count distinct chính xác cho 3,6 tỉ ID, vì báo cáo tài chính không nhận sai số. [[uber-2026-count-distinct-chinh-xac]]

## Các lựa chọn và đánh đổi
| Cách | Bỏ đi | Hợp khi | Nguồn |
|---|---|---|---|
| Cộng trong RAM, ghi gộp | Độ bền: máy chết là mất | Số để hiển thị | [[grab-2025-counter-trong-ram]] |
| Tăng trên cache | Retry an toàn, nhiều region | A/B test ngắn | [[netflix-2024-distributed-counter]] |
| Lưu event, cộng ở nền | Freshness: chậm vài giây | Cần đúng và kiểm lại được | [[netflix-2024-distributed-counter]] |
| Lưu event, đếm lúc đọc | Chi phí đọc | Nhiều chiều, luật dedup phức tạp | [[pinterest-2018-dem-hanh-dong-quang-cao]] |
| Bucket thời gian cộng sẵn | Chi tiết từng event | Hỏi theo khoảng thời gian, key biết trước | [[grab-2026-counter-storage]] |
| HyperLogLog | Vài phần trăm chính xác, phép giao | Đếm người khác nhau | [[reddit-2017-view-counting]] |
| Theta sketch | Chính xác khi giao rất nhỏ | Giao của nhiều tập | [[linkedin-2021-theta-sketch]] |

## Quy tắc rút ra
1. **Hỏi sai số chấp nhận được trước khi chọn database.** [[grab-2025-counter-trong-ram]] [[reddit-2017-view-counting]]
2. **Giữ thứ đếm tiếp được,** event hay sketch, đừng chỉ giữ con số. [[reddit-2017-view-counting]] [[netflix-2024-distributed-counter]]
3. **Sketch chọn theo phép tính:** hợp, giao hay kiểm có mặt. [[linkedin-2021-theta-sketch]]
4. **Chỉ cộng dồn khoảng thời gian không còn nhận event.** [[netflix-2024-distributed-counter]]
5. **Cấu trúc ít bộ nhớ chưa chắc nhanh.** Bloom filter đáng dùng khi nó tránh được một lần đọc đĩa, không phải khi nó tạo thêm lần đọc RAM. [[uber-2024-dem-chuyen-bang-pinot]] [[cloudflare-2020-bloom-filter-cham]]

## Câu hỏi mở
- Chưa có nguồn nào kể count-min sketch hay top-K gần đúng ở production.
- Pinterest và Netflix chọn ngược nhau, đếm lúc đọc và cộng ở nền; chưa có nguồn so hai cách trên cùng workload.
- Liên hệ: [[time-series-storage]], [[stream-processing]], [[hot-partition-va-thundering-herd]].
