---
type: "source"
company: "Dropbox"
year: 2020
year_note: "Ngày đăng 2020-08-04 (trên trang)."
stage: "4. Điều chỉnh"
difficulty: "Khó"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://dropbox.tech/infrastructure/-broccoli--syncing-faster-by-syncing-less"
tags: "Brotli, Rust, Sync protocol, Checksum, Fail open"
concepts: ["compression", "deploy-va-release-an-toan"]
fulltext: true
---
# Dropbox nén file trước khi sync, và những lần nén thành bottleneck (Dropbox, 2020)

**[[dropbox]] · 2020 · 4. Điều chỉnh · Độ khó: Khó** — [bài gốc](https://dropbox.tech/infrastructure/-broccoli--syncing-faster-by-syncing-less)

> Theo Dropbox, 2020.

## Bối cảnh
Client của Dropbox nén bằng zlib từ nhiều năm. Khi viết lại sync engine, đội này đo lại các thuật toán mới và chọn **Brotli**, không chỉ vì tỉ lệ nén:
- kho lưu trữ đã chứa dữ liệu Brotli, nên lúc tải xuống gửi thẳng, khỏi nén lại;
- có bản giải nén bằng Rust an toàn, quan trọng khi client gửi dữ liệu cố tình hỏng.

## Nén song song
Brotli gốc không cho ghép hai đoạn đã nén. Dropbox sửa phần nén để ghép được, đặt tên Broccoli: chia file, nén từng đoạn trên nhiều core rồi nối lại, nhanh gấp **3 lần**. Đổi lại phải bỏ từ điển có sẵn, làm file lớn thêm khoảng 0,1%.

## Một block được upload
1. Client tính hash của dữ liệu **chưa nén**, nén, rồi gửi cả hai.
2. Server giải nén và so hash trước khi lưu.

RAM của máy người dùng thường không có ECC, nên dữ liệu có thể hỏng ngay lúc nén. Dropbox trả thêm CPU để bắt lỗi này.

## Hai chuyện khi rollout
- **Nén thành bottleneck.** Ở đường truyền trên 100 Mbps, client nén không kịp để gửi. Mức nén vốn chọn cho lưu trữ lâu dài. Họ hạ mức: tiết kiệm giảm từ 33% còn 30%, tốc độ upload file lớn tăng từ 35 lên 50 Mbps.
- **Client crash ở bản alpha nội bộ.** Library giải nén có bug, và code không tính tới việc giải nén hỏng. Vì server được chọn định dạng, họ tắt nén từ phía server ngay, rồi sửa client để hỏng thì tải bản không nén.

## Kết quả
Upload: latency p50 tốt hơn khoảng 35%. Download: tiết kiệm trung bình khoảng 15%, latency p50 tốt hơn 50%.

## Cái giá
Hơn một phần tư dữ liệu không nén được, chủ yếu ảnh và video, mà client vẫn tốn CPU thử.

## Bài học cho SWE
- Khi thêm một tối ưu vào đường chính thì cho nó hỏng về cách cũ và tắt được từ server (vì client đã phát ra thì không sửa ngay được).
- Khi chọn mức nén thì xét tốc độ đường truyền (vì trên link nhanh, CPU mới là chỗ chờ).

## Liên quan
- [[compression]] · [[deploy-va-release-an-toan]]
- [[dropbox-2020-viet-lai-sync-engine]] (engine dùng cách nén này) · [[meta-2018-zstandard-5-ways]]
