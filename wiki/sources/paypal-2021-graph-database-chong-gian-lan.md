---
type: "source"
company: "PayPal"
year: 2021
year_note: "Ngày đăng 14/12/2021 hiện trên trang (bản Wayback của Medium). Sheet không ghi năm."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://medium.com/paypal-tech/how-paypal-uses-real-time-graph-database-and-graph-analysis-to-fight-fraud-96a2b918619a"
tags: "Graph database, Gremlin, Apache TinkerPop, Aerospike, fraud detection, real-time graph, interactive graph, analytics graph, graph embedding, mirror graph, build vs buy, near real-time update"
concepts: ["chon-database-theo-workload", "nen-tang-ml"]
fulltext: false
read_via: webfetch
---
# How PayPal Uses Real-time Graph Database and Graph Analysis to Fight Fraud

**[[paypal]] · 2021 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://medium.com/paypal-tech/how-paypal-uses-real-time-graph-database-and-graph-analysis-to-fight-fraud-96a2b918619a)

> Đọc qua bản Wayback bằng WebFetch (Medium chặn crawler); `raw/` chỉ là placeholder. Bài nói rõ mô hình đồ thị minh hoạ không phải mô hình chạy production. Phần graph embedding chỉ tóm tắt ngắn.

## Bối cảnh
- PayPal có hơn 400 triệu người mua và người bán hoạt động, vài nghìn giao dịch mỗi giây (2021). Quan hệ giữa tài khoản, thiết bị, IP, địa chỉ là tín hiệu rủi ro mạnh, nhưng theo PayPal quá lớn để duyệt bằng DB quan hệ; graph DB coi quan hệ là thành phần hạng nhất.
- **Build vs buy:** đã đánh giá các graph DB thương mại và mã nguồn mở, không cái nào đáp ứng được quy mô dữ liệu và hiệu năng truy vấn, nên tự xây.

## Thay đổi chính
- **Ba tầng nền tảng đồ thị:** *real-time* (kết quả dưới một giây, làm feature cho rule rủi ro hay embedding cho model, chặn gian lận online); *interactive* (vài giây đến vài phút, có trực quan hoá, cho điều tra viên và chống rửa tiền); *analytics* (thuật toán đồ thị, sinh feature, train model đồ thị).
- **Yêu cầu của tầng real-time:** API truy vấn tuỳ biến, latency dưới giây, dữ liệu tươi trong vài giây, scale ngang có chịu lỗi, khoảng một triệu QPS, nạp lại từ offline linh hoạt, tuân thủ bảo mật và quyền riêng tư.
- **Đường ghi:** kênh batch nạp snapshot và delta hằng ngày/tuần (cũng là cách khôi phục khi có thảm hoạ, và cách nạp lịch sử cho loại đỉnh/cạnh mới) cộng kênh event: tiêu thụ message đăng nhập, giao dịch để tạo đỉnh và cạnh mới trong vài giây.
- **Đường đọc:** Gremlin (TinkerPop) làm ngôn ngữ truy vấn, viết lại tầng lưu trữ trên **Aerospike** kèm tối ưu song song, gom lô, cache; truy vấn 2 bước nhảy trung bình khoảng 10 ms, SLA 100 ms. Query service bọc truy vấn thành API mẫu cho service quyết định rủi ro. Có graph viewer cho người điều tra.
- **Embedding (tóm tắt):** "mirror graph" sinh hàng xóm nhiều bước song song ở quy mô lớn để train embedding đỉnh.
- **Ví dụ:** bảy tài khoản bị khoá cùng gắn với một tài sản hồ sơ trong bảy ngày; ngày thứ tám tài khoản mới gắn cùng tài sản đó bị nối ngay vào nhóm xấu.

## Vì sao
- Theo PayPal, kẻ gian lặp lại tấn công rất nhanh sau khi bị chặn, nên quan hệ phải có trong vài giây chứ không chờ batch. Gần như mọi model rủi ro của họ đã dùng feature đồ thị.

## Bài học cho SWE
- Tách tầng đồ thị theo yêu cầu latency (giây con, phút, batch) thay vì một hệ cho mọi việc.
- Giữ một đường nạp batch song song với đường event: vừa nạp lịch sử khi thêm loại dữ liệu, vừa là đường khôi phục.

## Liên quan
- [[paypal-2021-ml-model-ci-cd-shadow]] · [[paypal-2021-incident-process]] · [[ebay-2023-similarity-engine]]
- [[chon-database-theo-workload]] · [[nen-tang-ml]]
