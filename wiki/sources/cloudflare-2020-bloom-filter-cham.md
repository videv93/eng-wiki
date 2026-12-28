---
type: "source"
company: "Cloudflare"
year: 2020
year_note: "Ngày đăng 2020-03-02 (trên trang)."
stage: "1. Khởi đầu"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://blog.cloudflare.com/when-bloom-filters-dont-bloom/"
tags: "Bloom filter, Hash table, CPU cache, Profiling, Linear probing"
concepts: ["counter-va-aggregation-gan-dung", "he-thong-do-tre-thap"]
fulltext: true
---
# Bloom filter chậm vì RAM, không phải vì hash (Cloudflare, 2020)

**[[cloudflare]] · 2020 · 1. Khởi đầu · Độ khó: Trung bình** — [bài gốc](https://blog.cloudflare.com/when-bloom-filters-dont-bloom/)

> Theo một kỹ sư Cloudflare, 2020. Đây là công cụ chạy trên một máy, không phải hệ production.

## Bối cảnh
Tác giả cần dedup danh sách IP khoảng một tỉ dòng. Trên file thử 40 triệu dòng, `sort` mất hơn hai phút. Mất vài dòng cũng không sao, nên **bloom filter** trông rất hợp: ít bộ nhớ, sai số tính trước được.

## Nhanh hơn, nhưng vẫn lạ
Bản đầu chạy 12 giây. Trong khi đó `wc -l` chỉ mất 0,45 giây trên cùng file, và tính hash cho mọi dòng chỉ mất khoảng 2 giây. Mười giây còn lại nằm ở đâu?

Profiler chỉ vào đúng **một lệnh đọc bộ nhớ**. Bloom filter 128 MB không vừa L3 cache. Tám hàm hash trỏ tới tám chỗ ngẫu nhiên, nên mỗi dòng gây gần tám lần chờ RAM, mỗi lần khoảng 100 ns.

## Giảm số lần hash không cứu được
Chỉ dùng một hàm hash thì để giữ cùng sai số phải cần **64 GB**. Hệ điều hành mất 22 giây chỉ để cấp bộ nhớ, và phần tính vẫn mất 11 giây.

## Thay đổi chính
Tác giả bỏ bloom filter, dùng **hash table** lưu hash 64-bit và dò tuyến tính. Mỗi dòng chỉ đọc một chỗ ngẫu nhiên; nếu ô đã có người thì đọc ô bên cạnh, mà CPU đoán trước được. Bản này nhanh hơn và ít sai hơn. Sau khi gom dòng thành lô để nạp trước vào cache, thời gian còn 2,1 giây.

## Vì sao
CPU đọc tuần tự rất nhanh nhưng phải đứng chờ khi đọc ngẫu nhiên. Bloom filter tối ưu **dung lượng**, không tối ưu số lần truy cập. Khi nó còn vừa cache thì hai điều này không khác nhau.

## Cái giá
Hash table tốn nhiều bộ nhớ hơn và vẫn có thể trùng hash, khoảng một trên 23.000 bộ dữ liệu cỡ này.

## Bài học cho SWE
- Khi cấu trúc dữ liệu không vừa L3 cache thì đếm số lần đọc ngẫu nhiên (vì đó mới là chi phí chính).
- Khi code tốn CPU mà không rõ vì sao thì xem số lệnh mỗi chu kỳ (vì dưới 1 thường là đang chờ bộ nhớ).

## Liên quan
- [[counter-va-aggregation-gan-dung]] · [[he-thong-do-tre-thap]]
- [[uber-2024-dem-chuyen-bang-pinot]] (bloom filter dùng đúng chỗ: bỏ qua cả segment)
