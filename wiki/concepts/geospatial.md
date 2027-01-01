---
type: concept
name: "Geospatial: index không gian và vị trí realtime"
sources: [meta-2012-location-api, uber-2016-geofence-go, uber-2018-h3, tinder-2019-geosharding, grab-2020-pharos, doordash-2020-dasher-dispatch, gojek-2022-geo-search-10x]
---
# Geospatial: index không gian và vị trí realtime

## Bài toán
"Cái gì ở gần đây?" không trả lời được bằng index một chiều thường dùng, và "gần" có nhiều nghĩa: cùng một vùng, trong một bán kính, hay tới nơi nhanh nhất. Vị trí của người và xe còn đổi mỗi vài giây, nên index phải chịu được ghi liên tục. Dân cư lại dồn vào vài thành phố, nên chia đều theo diện tích sẽ lệch tải.

## Diễn tiến theo thời gian
- **2012 · Facebook:** index place vào bốn polygon kích thước tăng dần, giao với ba chữ đầu của tên. [[meta-2012-location-api]]
- **2016 · Uber:** geofence lọc theo thành phố rồi quét tuần tự, bỏ qua R-tree và S2; 170.000 QPS trên 40 máy. [[uber-2016-geofence-go]]
- **2018 · Uber:** H3 chia bản đồ thành lục giác nhiều cỡ để tính giá và so các khu với nhau. [[uber-2018-h3]]
- **2019 · Tinder:** shard Elasticsearch theo ô S2, cân bằng theo số user thay vì diện tích. [[tinder-2019-geosharding]]
- **2020 · DoorDash:** solver mới nhanh hơn tới 10 lần cho phép ghép trên vùng lớn hơn, bớt mất mát ở ranh giới vùng. [[doordash-2020-dasher-dispatch]]
- **2020 · Grab:** Pharos tìm tài xế theo đồ thị đường trong RAM, thay cho lưới và đường chim bay. [[grab-2020-pharos]]
- **2022 · Gojek:** chia một query thành nhiều vùng nhỏ, chạy song song trên replica Redis. [[gojek-2022-geo-search-10x]]

## Các lựa chọn và đánh đổi
| Cách | Hợp khi | Cái giá | Nguồn |
|---|---|---|---|
| Lọc theo ranh giới nghiệp vụ rồi quét | Dữ liệu ít, luôn gắn với thành phố | Vẫn O(N), mọi máy giữ đủ dữ liệu | [[uber-2016-geofence-go]] |
| Lưới lục giác H3 | Gom sự kiện, so vùng, tính láng giềng | Ô con không khít trong ô cha | [[uber-2018-h3]] |
| Ô S2 làm shard | Chia index theo địa lý, cân theo tải | User qua ranh giới phải dời index | [[tinder-2019-geosharding]] |
| Đồ thị đường trong RAM | "Gần" là thời gian tới nơi | Chia theo thành phố, không ghép chéo được | [[grab-2020-pharos]] |
| Geo query trên Redis | Tài xế di chuyển, chấp nhận sai số | Bỏ bớt tính đầy đủ để lấy latency | [[gojek-2022-geo-search-10x]] |

## Quy tắc rút ra
1. **Định nghĩa "gần" trước khi chọn index.** [[grab-2020-pharos]]
2. **Tận dụng ranh giới có sẵn của nghiệp vụ** trước khi dùng cấu trúc phức tạp. [[uber-2016-geofence-go]]
3. **Chia theo tải, không theo diện tích.** [[tinder-2019-geosharding]]
4. **Mọi cách chia vùng đều mất ở ranh giới.** Tính xem mất bao nhiêu. [[doordash-2020-dasher-dispatch]] [[grab-2020-pharos]]
5. **Vị trí cũ vài giây chấp nhận được;** đổi nó lấy throughput. [[grab-2020-pharos]] [[gojek-2022-geo-search-10x]]

## Câu hỏi mở
- Chưa có nguồn đo H3, S2 và geohash trên cùng một workload.
- Chưa có nguồn nào kể cách xử lý một vùng nóng đột ngột, ví dụ sau một trận đấu.
- Liên hệ: [[sharding-va-tach-database]], [[he-thong-do-tre-thap]], [[hot-partition-va-thundering-herd]].
