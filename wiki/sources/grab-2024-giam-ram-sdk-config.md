---
type: "source"
company: "Grab"
year: 2024
year_note: "Ngày đăng 2024-10-30 (trên trang)."
stage: "4. Điều chỉnh"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.grab.com/reduced-memory-cpu-usage-grabx-sdk"
tags: "Config SDK, S3, Partition, Changelog, JSON decoding"
concepts: ["feature-flag-va-dynamic-config", "chi-phi-ha-tang"]
fulltext: true
---
# SDK config của Grab: mọi service tải lại toàn bộ config mỗi phút (Grab, 2024)

**[[grab]] · 2024 · 4. Điều chỉnh · Độ khó: Trung bình** — [bài gốc](https://engineering.grab.com/reduced-memory-cpu-usage-grabx-sdk)

> Theo Grab, 2024. Kết quả là số benchmark, bài nói là mức có thể đạt.

## Bối cảnh
GrabX giữ config sản phẩm cho mọi backend. Mọi config của mọi service nằm trong **một file JSON** trên S3, hơn 100 MB. Mỗi phút SDK kiểm version; có thay đổi là tải lại cả file, decode, nạp vào RAM.

Một thay đổi nhỏ của team này khiến mọi service của team khác decode lại hơn 100 MB. Decode chiếm CPU của chính service, làm latency p99 tăng.

## Đo trước khi sửa
98% service chỉ cần **dưới 1%** dữ liệu. Service dùng nhiều nhất cũng chỉ cần 20%.

## Thay đổi chính
1. Chia dữ liệu theo service; SDK chỉ đăng ký service mình cần đọc.
2. Mỗi config một file riêng, mỗi file một prefix S3, vì S3 giới hạn số request theo prefix.
3. Mỗi service có một **changelog** ghi version và config nào đổi.
4. SDK đọc changelog, chỉ tải các config đã đổi.

Benchmark: RAM giảm tới 70%, CPU đỉnh giảm hơn 50%.

## Vì sao
Tải toàn bộ chỉ cần lúc khởi động. Sau đó phần lớn thời gian chỉ có vài config đổi, nên chi phí nên tỉ lệ với thay đổi, không với tổng dữ liệu.

## Cái giá
SDK phải khai báo trước mình đọc service nào. Thay đổi vẫn mất khoảng một phút mới tới nơi. Bài không nêu kết quả đo trên production.

## Bài học cho SWE
- Khi client giữ bản sao config thì chia theo nơi dùng (vì một file chung bắt mọi người trả giá cho config của người khác).
- Khi client poll theo version thì cho nó biết cái gì đã đổi (vì biết "có đổi" mà không biết "đổi gì" thì phải tải lại hết).

## Liên quan
- [[feature-flag-va-dynamic-config]] · [[chi-phi-ha-tang]]
- [[airbnb-2026-sitar-agent-sidecar-config]] (snapshot rồi chỉ lấy phần thay đổi)
