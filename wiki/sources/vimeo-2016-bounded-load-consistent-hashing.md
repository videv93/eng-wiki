---
type: "source"
company: "Vimeo"
year: 2016
year_note: "Thân bài không ghi ngày; mốc muộn nhất được nhắc là bản HAProxy 1.7.0 ngày 25/11/2016."
stage: "2. Tăng trưởng"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://medium.com/vimeo-engineering-blog/improving-load-balancing-with-a-new-consistent-hashing-algorithm-9f1bd75709ed"
tags: "Consistent hashing, HAProxy, Cache locality, Memcached"
concepts: ["service-mesh-va-load-balancing", "cache-va-invalidation", "hot-partition-va-thundering-herd"]
fulltext: true
---
# Consistent hashing có giới hạn tải: giữ cache mà không dồn vào một máy (Vimeo, 2016)

**[[vimeo]] · 2016 · 2. Tăng trưởng · Độ khó: Trung bình** — [bài gốc](https://medium.com/vimeo-engineering-blog/improving-load-balancing-with-a-new-consistent-hashing-algorithm-9f1bd75709ed)

> Số liệu là theo Vimeo, 2016.

## Bối cảnh
Skyfire cắt video thành từng đoạn ngay khi có người xem, gần một tỉ request mỗi ngày. Muốn cắt thì phải có **index** của file video, và tạo index tốn CPU. Nên các request của cùng một video cần tới cùng một server, nơi index đã nằm sẵn trong bộ nhớ.

## Hai cách, mỗi cách mất một thứ
| Cách chia | Cache | Tải |
|---|---|---|
| Consistent hashing theo ID video | Hit tốt | Video hot dồn vào vài server |
| Ít kết nối nhất | Hit kém, cần thêm cache chung | Đều |

Tháng 11/2015 họ chọn cách thứ hai, thêm memcached dùng chung. Chạy ổn một năm, nhưng memcached trở thành single point of failure và ăn nhiều bandwidth.

Tác giả từng thử dùng "power of two choices" để có cả hai. Mô phỏng cho thấy quá nhiều request đi nhầm server.

## Thuật toán
Ý tưởng lấy từ một paper tháng 8/2016. Chọn hệ số `c` lớn hơn 1, ví dụ 1,25.

1. Load balancer tính tải trung bình: số request đang mở chia cho số server.
2. Mỗi server chỉ được nhận tối đa `c` lần mức trung bình.
3. Request tới server gần nhất trên hash ring như thường.
4. Server đó đầy thì đi tiếp dọc ring tới server còn chỗ.

Vì đi theo ring nên một video luôn tràn sang **cùng một server thứ hai**, cache ở đó cũng dùng được. Các video khác nhau thì tràn sang những server khác nhau, nên không có máy nào hứng hết.

`c` càng lớn càng giống consistent hashing thường, càng gần 1 càng giống chia đều. Tác giả thấy từ 1,25 tới 2 là hợp.

## Kết quả
Cache tại chỗ được dùng nhiều hơn hẳn, dù số server lên xuống theo ngày. Mỗi memcached từ đỉnh 400–500 Mbit/s còn dưới 100. Bản sửa được nhận vào HAProxy 1.7.

Response time **không đổi**, và bài nói thẳng điều đó. Cái được là còn chỗ để tăng tải, và mất một memcached thì ít ảnh hưởng hơn.

## Bài học cho SWE
- Khi cần cả cache locality lẫn tải đều thì đặt trần tải cho consistent hashing (vì chỉ phần tràn mới mất locality).
- Khi server đầy thì tràn theo thứ tự cố định (vì server thứ hai cũng sẽ có cache).

## Liên quan
- [[service-mesh-va-load-balancing]] · [[cache-va-invalidation]] · [[hot-partition-va-thundering-herd]]
- [[zalando-2026-client-side-load-balancing]] (cùng ý tưởng, đổi cách đo tải)
