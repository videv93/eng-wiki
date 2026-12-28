---
type: "source"
company: "Netflix"
year: 2018
year_note: "Ngày trên trang: Nov 5, 2018. Đọc qua trình duyệt (Medium chặn crawler, Wayback rỗng). Ngoài Roadmap đọc (sheet 'Tất cả bài')."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://netflixtechblog.com/scaling-time-series-data-storage-part-ii-d67939655586"
tags: "Cassandra, time series, shard theo loại dữ liệu, shard theo tuổi, TTL, summary, data rotation, EVCache, backward compatible API"
concepts: ["chon-database-theo-workload", "sharding-va-tach-database", "cache-va-invalidation", "time-series-storage"]
fulltext: false
read_via: browser
---
# Scaling Time Series Data Storage — Part II

> Phần 2/2. Phần 1: [[netflix-2018-time-series-storage-phan-1]].

**[[netflix]] · 2018 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://netflixtechblog.com/scaling-time-series-data-storage-part-ii-d67939655586)

## Bối cảnh
- 1/2016 Netflix mở ra 130 nước, 20 ngôn ngữ; cuối 2016 thêm video preview khi duyệt trên TV. Kiến trúc phần 1 coi mọi dữ liệu xem như nhau.
- Cuối 2016 kho dữ liệu này tăng 30% trong một quý; rollout preview bị hoãn vì ảnh hưởng tới nó. Cluster Cassandra đã lớn nhất và gần giới hạn kích thước mà ít ai vượt qua được.
- Client library lấy toàn bộ dữ liệu rồi mới lọc theo loại/thời gian/mức chi tiết ở phía client: thừa dữ liệu truyền và p99 dao động mạnh.

## Thay đổi chính
- Phân tích truy cập: ba loại dữ liệu (xem đầy đủ, xem preview, ngôn ngữ phụ đề/lồng tiếng); mọi loại đều chủ yếu đọc dữ liệu gần đây, càng cũ càng cần ít chi tiết. Thương lượng với bên dùng dữ liệu nào cần ở mức chi tiết nào trong bao lâu.
- **Shard cluster theo loại dữ liệu**, rồi với dữ liệu xem đầy đủ **shard theo tuổi**: Recent (vài ngày), Past (vài ngày đến vài năm), Historical (chỉ bản tóm tắt). Mỗi loại tăng trưởng độc lập, client đơn giản đi.
- Giảm dữ liệu: không lưu preview quá ngắn (không phải tín hiệu); ngôn ngữ chỉ lưu lựa chọn đầu và các thay đổi (đa số người dùng chỉ một bản ghi); TTL ngắn hơn cho preview và ngôn ngữ.
- Dùng lại Live + Compressed ở phần 1; cluster dữ liệu cũ lưu nén hoàn toàn (đổi CPU lúc đọc lấy chi phí lưu trữ).
- **Xoay dữ liệu giữa cluster** bất đồng bộ: đọc Recent thấy bản ghi quá hạn thì xếp task chuyển sang Past (gộp, nén, ghi phiên bản mới, xoá bản cũ, chunk nếu lớn), có gom batch để không chạy mỗi lần đọc; tương tự Past → Historical (tóm tắt lại).
- Đọc song song các cluster và ghép lại; bản tóm tắt ở Historical không chứa vài năm gần đây nên phải bổ sung từ Recent/Past.
- Cache EVCache dựng giống kiến trúc lưu trữ, hit rate gần 99%; cache "Summary" giữ tóm tắt nén của toàn bộ lịch sử.
- Kết quả sơ bộ (hơn nửa chặng migrate): chỉ riêng shard theo loại đã cải thiện compaction, GC, latency; dư địa cho ít nhất 5 lần tăng trưởng; tiết kiệm nhờ nén và TTL. API cũ vẫn chạy (tương thích ngược), API mới cho tập con cần client đổi, nên server và từng client migrate độc lập.

## Vì sao
- Mục tiêu chịu 5 lần tăng trưởng với chi phí hợp lý và latency dễ đoán; một cluster chung cho mọi loại dữ liệu trộn lẫn tốc độ tăng khác nhau.

## Bài học cho SWE
- Phân loại dữ liệu theo cách dùng (loại, tuổi, mức chi tiết) trước khi scale phần cứng; một phần lớn dữ liệu có thể không cần giữ.
- Đẩy bộ lọc từ client vào thiết kế lưu trữ.
- Giữ API cũ tương thích để tách tiến độ server khỏi tiến độ client.

## Liên quan
- [[time-series-storage]]
- [[chon-database-theo-workload]] · [[sharding-va-tach-database]] · [[cache-va-invalidation]]
