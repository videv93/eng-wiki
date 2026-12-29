---
type: "source"
company: "Airbnb"
year: 2026
year_note: "Theo ngày đăng trên trang airbnb.tech (25/2/2026); thân bài không ghi ngày."
stage: "4. Điều chỉnh"
difficulty: "Khó"
assessed_by: wiki
roadmap: "4. Hành trình tiến hoá"
url: "https://airbnb.tech/infrastructure/building-a-next-generation-key-value-store-at-airbnb/"
tags: "Mussel, NewSQL, Kafka, Blue/green, Range sharding, Bulk load"
concepts: ["key-value-store", "migration-khong-downtime"]
fulltext: true
---
# Mussel v2: thay cả storage của key-value store mà không ngừng phục vụ (Airbnb, 2026)

**[[airbnb]] · 2026 · 4. Điều chỉnh · Độ khó: Khó** — [bài gốc](https://airbnb.tech/infrastructure/building-a-next-generation-key-value-store-at-airbnb/)

> Số liệu là theo Airbnb. Bài gọi backend mới là "NewSQL" và không nêu tên sản phẩm.

## Bối cảnh
Mussel giữ dữ liệu dẫn xuất của Airbnb: nạp hàng loạt từ warehouse, đọc trong vài ms. Bản v1 đuối dần:
- thêm hay thay node phải chạy nhiều bước Chef;
- chia theo hash cố định nên có node quá tải;
- ít lựa chọn về consistency;
- không ai thấy team nào tốn bao nhiêu.

## Thay đổi chính
- **Dispatcher** stateless trên Kubernetes đứng giữa client và storage. Nó dịch API, retry, rate limit, và biết dual write lẫn shadow read.
- **Ghi** vào Kafka trước, rồi mới áp vào database theo thứ tự.
- **Chia theo khoảng key** và tách động, thay cho hash.
- **TTL** thành service riêng, quét song song theo khoảng key. V1 nhờ compaction dọn hộ, và không theo kịp.

## Migration
V1 không có snapshot theo bảng, cũng không có CDC. Mỗi bảng đi riêng:
1. Lấy mẫu từ backup của v1 để biết phân bố key.
2. Tạo bảng v2 đã chia shard sẵn.
3. Nạp dữ liệu, có checkpoint; bước này mất hàng giờ tới hàng ngày.
4. So checksum, rồi đuổi phần Kafka còn dồn.
5. Hai bản cùng đọc một topic Kafka. V1 trả lời, v2 chạy shadow; sau đó đổi vai.
6. V2 lỗi nhiều hay tụt lại thì circuit breaker trả traffic về v1.

Kết quả: hơn một petabyte, hàng nghìn bảng, không downtime.

## Chỗ khó
- Từ eventual sang strong consistency thì write conflict lộ ra. Phải thêm dedup, chặn hot key và sửa ghi muộn.
- Chia theo khoảng thì nạp key liên tiếp dồn vào một shard. Vì vậy bước lấy mẫu là bắt buộc.
- V2 đẩy filter theo khoảng xuống kém hơn, nên client phải tự phân trang.

## Cái giá
Write path vẫn qua Kafka; Airbnb muốn bỏ nó sau này để giảm latency. V2 giữ p99 đọc dưới 25 ms với hơn 100.000 lượt ghi mỗi giây.

## Bài học cho SWE
- Khi đổi từ hash sang range thì lấy mẫu và chia sẵn trước khi nạp (vì dữ liệu nạp theo thứ tự sẽ dồn vào một shard).
- Khi hệ cũ không có CDC mà ghi đã đi qua log thì cho hệ mới đọc cùng log (vì được dual write mà không sửa client).

## Liên quan
- [[key-value-store]] · [[migration-khong-downtime]]
- [[airbnb-2026-adaptive-traffic-kv-store]] (QoS trên hệ này) · [[airbnb-2016-nebula]] (thế hệ trước)
