---
type: "source"
company: "Indeed"
year: 2018
year_note: "Năm theo đường dẫn bài (2/2018)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "http://engineering.indeedblog.com/blog/2018/02/indeed-mph/"
tags: "Minimal perfect hash, Immutable store, Serialization, LevelDB"
concepts: ["key-value-store", "storage-engine", "compression"]
fulltext: true
---
# MPH: khi đã biết trước mọi key, bảng tra có thể bỏ luôn key (Indeed, 2018)

**[[indeed]] · 2018 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](http://engineering.indeedblog.com/blog/2018/02/indeed-mph/)

> Benchmark là theo Indeed, trên dữ liệu production của họ; các hệ được so không có cùng tính năng.

## Bối cảnh
Nhiều service ở Indeed chỉ cần dữ liệu mới sau mỗi vài phút hay vài giờ. Thay vì hỏi một database chung, họ phát **nguyên bản sao** tới từng consumer. Cách này chỉ chạy được khi dữ liệu gần như chỉ đọc và đủ nhỏ. Dựng lại file theo batch giải điều kiện đầu; phần còn lại là ép kích thước.

## Thay đổi chính
Dựng theo batch nghĩa là biết trước mọi key. Khi đó tính được một **minimal perfect hash**: n key vào đúng n số nguyên liên tiếp, không đụng nhau. Hàm này tốn khoảng 2,2 bit mỗi key, tức chừng 26 MB cho 100 triệu entry.

Mỗi bảng là một thư mục ba file: dữ liệu thô, mảng offset, và hàm hash. Đọc một key là tính hash, lấy offset, nhảy tới đúng chỗ.

Từ đó bớt dần:
1. **Offset.** Với entry nhỏ, mảng offset có thể to hơn cả dữ liệu. Thay bằng một bitmap đánh dấu byte đầu mỗi entry và phép `select`. Nếu cỡ entry đều theo công thức thì chỉ lưu phần biến thiên: một ví dụ của bài còn khoảng 2,5 MB cho 250 MB dữ liệu. Thư viện tự tính cả hai cách rồi chọn.
2. **Key.** Nếu chắc key có trong bảng thì khỏi lưu. Nếu không chắc, lưu chữ ký k bit: key lạ chỉ lọt qua với xác suất 2^-k.
3. **Khoá ngoại.** Bảng này trỏ sang bảng kia bằng giá trị hash 4 byte thay cho key 8 byte, và khỏi hash lại.

## Kết quả
Với 50 triệu key, bản đủ tối ưu nhỏ hơn các hệ khác khoảng một bậc độ lớn, và đọc nhanh nhất. SQLite, LevelDB và LSM tree của Indeed vẫn làm được việc MPH không làm: sửa tại chỗ và đọc theo khoảng. TinyCDB bị loại vì ở 3 GB đã mất 30% key.

## Cái giá
Không cập nhật được từng dòng: đổi gì cũng phải dựng và phân phối cả bảng lần nữa. Bỏ key thì phải chấp nhận một tỉ lệ nhận nhầm nhỏ.

## Bài học cho SWE
- Khi dữ liệu chỉ đổi theo batch thì cân nhắc phát bản sao bất biến tới từng máy (vì tra cục bộ tránh được cả network lẫn database chung).
- Khi tập key cố định thì đo riêng phần key, offset và value (vì với value nhỏ, hai phần đầu mới là phần lớn).

## Liên quan
- [[key-value-store]] · [[storage-engine]] · [[compression]]
- [[linkedin-2017-venice-helix]] (cũng phục vụ dữ liệu dẫn xuất nạp theo batch)
