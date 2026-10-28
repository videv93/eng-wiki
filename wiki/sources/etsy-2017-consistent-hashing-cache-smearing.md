---
type: "source"
company: "Etsy"
year: 2017
year_note: "Đăng 2017-11-30 theo URL gốc codeascraft.com/2017/11/30/; toàn văn lấy từ bản Wayback 2023 của etsy.com/codeascraft/how-etsy-caches. Ngoài Roadmap đọc (sheet 'Tất cả bài')."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://www.etsy.com/codeascraft/how-etsy-caches"
tags: "memcached, Varnish, consistent hashing, Ketama, modulo hashing, hot key, cache smearing, power law"
concepts: ["cache-va-invalidation", "hot-partition-va-thundering-herd"]
fulltext: true
---
# How Etsy caches: hashing, Ketama, and cache smearing

**[[etsy]] · 2017 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://www.etsy.com/codeascraft/how-etsy-caches)

## Bối cảnh
- Etsy dùng **memcached** làm look-aside cache (kết quả query DB, search, tính toán đắt) cho PHP và Java, và **Varnish** làm cache HTTP cho request nội bộ giữa API server (key gồm URL, query, header trong `Vary` như locale).
- Cache lưu hàng terabyte, hàng triệu lookup/giây (2017); một máy không chịu nổi nên scale ngang thành pool.

## Thay đổi chính
- **Modulo hashing** dùng hết không gian cache nhưng đổi kích thước pool là đa số key chuyển máy: từ 4 lên 5 máy chỉ 20% key còn ở chỗ cũ, hit rate tụt cho tới khi cache ấm lại.
- **Consistent hashing bằng Ketama** (mặc định của thư viện memcached PHP): chia không gian hash thành các dải, mỗi máy giữ hàng chục đến hàng trăm dải. Từ 4 lên 5 máy, 50% key (trong ví dụ đơn giản) vẫn ở chỗ cũ; tránh đợt tải dồn khi đổi pool.
- **Hot key**: lượt đọc theo phân phối luỹ thừa; có key được đọc nhiều và giá trị đủ lớn để làm bão hoà network card của máy chứa nó. Thêm máy không giúp vì chỉ dời key nóng sang máy khác. Tìm bằng mctop, memkeys, distributed tracing.
- **Cache smearing**: với vài key nóng nhất (chọn thủ công), thêm số ngẫu nhiên trong dải nhỏ (0–8 hoặc 0–16) vào key mỗi lần đọc/ghi, biến một key thành vài key nằm trên nhiều máy. Với Varnish thì thêm một query parameter ngẫu nhiên.
- Đánh đổi kích thước dải: rộng quá thì nhân bản thừa và một user có thể thấy giá trị lệch giữa các request; hẹp quá thì không trải tải (thậm chí các bản vẫn rơi vào cùng máy).

## Vì sao
- Etsy chọn nhiều máy rẻ thay vì ít máy mạnh; nên phải trải tải của key nóng ra nhiều máy thay vì mua network card nhanh hơn.

## Bài học cho SWE
- Cách ánh xạ key → máy quyết định chi phí của mỗi lần đổi kích thước pool.
- Consistent hashing cân tải theo key, không theo lượt đọc; key nóng vẫn cần xử lý riêng.
- Nhân bản key nóng là đổi không gian lấy throughput, kèm rủi ro đọc lệch giữa các bản.

## Liên quan
- [[cache-va-invalidation]] · [[hot-partition-va-thundering-herd]]
- Etsy shard MySQL và Vitess: [[etsy-2026-sharding-sang-vitess]]
