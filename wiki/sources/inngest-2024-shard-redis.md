---
type: "source"
company: "Inngest"
year: 2024
year_note: "Ngày trong metadata: 2024-07-23."
stage: "2. Tăng trưởng"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://www.inngest.com/blog/sharding-at-inngest"
tags: "Redis Cluster, Hash tag, Lua, Cutover, Rollout policy"
concepts: ["sharding-va-tach-database", "migration-khong-downtime"]
fulltext: true
---
# Shard Redis trong một tuần bằng cách không dời dữ liệu cũ (Inngest, 2024)

**[[inngest]] · 2024 · 2. Tăng trưởng · Độ khó: Khó** — [bài gốc](https://www.inngest.com/blog/sharding-at-inngest)

> Số liệu là theo Inngest, nhà cung cấp nền tảng durable execution, 2024.

## Bối cảnh
Trạng thái của mọi function run nằm trong một cluster Redis chỉ có một shard, hơn 50.000 thao tác mỗi giây. Redis xử lý lệnh trên một thread, nên CPU cao là latency cao. Tháng 6/2024 lượng khách tăng vượt dự báo, dung lượng cũng sắp hết.

## Vì sao không mở rộng cluster cũ
- Đổi sang máy lớn hơn: ít nhất 20 phút downtime.
- Thêm node: Redis tự dời key bằng `MIGRATE`, lock cả hai máy trong lúc dời, không biết bao lâu.

## Cách làm
Dựng một cluster mới nhiều node. Run **mới** ghi vào đó, run **cũ** ở lại cluster cũ tới khi chạy xong rồi bị xoá. Không dữ liệu nào phải dời.

1. Shard key là run ID, nhỏ nhất có thể nên tải chia đều nhất.
2. Key của cùng một run dùng chung hash tag để nằm trên một slot.
3. Script Lua được sửa để chỉ chạm một slot. Vài chỗ phải tách ra và thêm kiểm tra idempotent.
4. Hàm tạo key nằm cùng chỗ với hàm chọn client, nên dùng nhầm key cho cluster sẽ lỗi lúc compile.

## Chốt mốc chuyển thế nào
Lúc deploy, container cũ có thể còn chạy vài giờ. Nếu hai container hiểu khác nhau thì một run bị ghi ở nơi này và đọc ở nơi kia.

Feature flag bị loại: mất kết nối tới hệ flag thì client dùng giá trị mặc định, tức là quay ngược về cluster cũ. Họ viết **ngày giờ chuyển vào trong binary**, đặt xa đủ để mọi container đều đã cập nhật. Khách gói Hobby chuyển trước, enterprise sau cùng.

## Kết quả
Timeout lúc cao điểm giảm 80%, latency từ 35–50 ms còn 7 ms. Làm trong một tuần, không downtime.

## Cái giá
Hai cluster chạy song song tới khi run cũ kết thúc, mà có run kéo dài hàng tháng. Script Lua cũng phải viết lại cho vừa giới hạn một slot.

## Bài học cho SWE
- Khi dữ liệu có vòng đời ngắn thì cho dữ liệu mới vào chỗ mới và để dữ liệu cũ tự hết (vì dời dữ liệu là phần rủi ro nhất).
- Khi mọi process phải đổi hành vi cùng lúc thì đặt mốc trong code (vì flag có thể rơi về giá trị mặc định khi mất kết nối).

## Liên quan
- [[sharding-va-tach-database]] · [[migration-khong-downtime]]
- [[inngest-2026-migrate-foundationdb]] (về sau rời Redis) · [[grab-2024-migrate-streaming]] (cũng chốt mốc chuyển trong code vì flag có thể lệch)
