---
type: "source"
company: "Uber"
year: 2016
year_note: "Năm theo bản Wayback sớm nhất (2016-02-25)."
stage: "2. Tăng trưởng"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://www.uber.com/us/en/blog/go-geofence-highest-query-per-second-service/"
tags: "Geofence, Go, In-memory index, Read-write lock, Point-in-polygon"
concepts: ["geospatial", "he-thong-do-tre-thap"]
fulltext: true
---
# Geofence của Uber: điểm này thuộc vùng nào, không cần index không gian (Uber, 2016)

**[[uber]] · 2016 · 2. Tăng trưởng · Độ khó: Trung bình** — [bài gốc](https://www.uber.com/us/en/blog/go-geofence-highest-query-per-second-service/)

> Theo Uber, 2016. Số liệu tải là của đêm giao thừa 2015, không gồm Trung Quốc.

## Bối cảnh
Geofence là một vùng do người vẽ: sân bay, khu tính giá riêng. Mọi request từ app phải biết mình đang ở vùng nào trong **hàng chục nghìn vùng**.

## Thu hẹp trước khi tính
Kiểm từng đa giác thì tốn CPU. Uber bỏ qua R-tree và S2, vì vùng nào cũng gắn với một thành phố:
1. Quét danh sách ranh giới thành phố để tìm thành phố.
2. Chỉ quét các vùng của thành phố đó.

Vẫn là O(N), nhưng N chỉ còn hàng trăm.

## Mỗi máy giữ cả thế giới
Mỗi instance định kỳ kéo toàn bộ vùng vào RAM, nên request tới máy nào cũng được. Thao tác atomic trên con trỏ nhanh hơn nhưng code khó giữ đúng; Uber chọn **read-write lock**, dựng index mới ở bên cạnh rồi tráo vào.

## Vì sao chọn Go
Team quen Node.js nhất, nhưng Node.js chỉ có một thread: đang parse JSON thì mọi query phải chờ.

## Kết quả
170.000 QPS trên 40 máy ở mức 35% CPU; p95 dưới 5 ms, p99 dưới 50 ms.

## Cái giá
Lock làm latency tăng nhẹ so với cách dùng atomic. Bài không nêu dung lượng RAM.

## Bài học cho SWE
- Khi dữ liệu có một ranh giới nghiệp vụ tự nhiên thì lọc theo nó trước khi dùng index phức tạp (vì hai lần quét ngắn có thể đã đủ nhanh).
- Khi nạp nền ghi vào cấu trúc đang được đọc thì dựng bản mới riêng rồi tráo (vì lock chỉ bị giữ trong lúc tráo).

## Liên quan
- [[geospatial]] · [[he-thong-do-tre-thap]]
- [[uber-2018-h3]] (cùng công ty, chia bản đồ thành ô đều)
