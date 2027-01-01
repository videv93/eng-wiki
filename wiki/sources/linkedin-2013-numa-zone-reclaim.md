---
type: "source"
company: "LinkedIn"
year: 2013
year_note: "Ngày đăng 2013-10-07 (trên trang)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "4. Hạ tầng & vận hành"
url: "https://www.linkedin.com/blog/engineering/optimization/optimizing-linux-memory-management-low-latency-high-throughput-databases"
tags: "GraphDB, Linux, NUMA, Zone reclaim, Page cache, mmap"
concepts: ["timeout-va-tail-latency", "storage-engine", "he-thong-do-tre-thap"]
fulltext: true
---
# Một cờ NUMA của Linux làm GraphDB chậm từng đợt (LinkedIn, 2013)

**[[linkedin]] · 2013 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://www.linkedin.com/blog/engineering/optimization/optimizing-linux-memory-management-low-latency-high-throughput-databases)

> Số liệu là theo LinkedIn, 2013.

## Bối cảnh
GraphDB giữ social graph của LinkedIn và trả lời hàng trăm nghìn query mỗi giây. 99% query xong trong vài chục micro giây, nên chỉ cần 5 ms là cả trang web chậm thấy rõ.

Suốt phần lớn năm 2013, latency vọt lên từng đợt. Hai điều khó hiểu:

- Server 48 GB chỉ dùng khoảng 20 GB, vậy mà kernel quét 1–5 triệu page mỗi giây để tìm bộ nhớ trống.
- Chỉ thread ghi mới xin thêm bộ nhớ, vậy mà thread **đọc** lại chậm.

## Cách truy
Họ viết một chương trình giả lập cách GraphDB đọc ghi, chạy liền 24 giờ. Sau 17 giờ thì tắt `zone_reclaim_mode`, không đổi gì khác.

## Vì sao
1. GraphDB ghi kiểu log-structured và bỏ khoảng 900 file 10 MB mỗi ngày. Chừng 5 ngày là page cache đầy rác.
2. Server NUMA chia RAM thành nhiều zone. Một zone cạn là kernel dọn **zone đó**, dù zone khác còn trống.
3. Kernel dọn ngay trong thread của ứng dụng, và đẩy nhầm cả page đang dùng ra ngoài.
4. Thread đọc chạm vào page vừa mất thì phải đọc lại từ đĩa. Theo suy đoán của họ, có lúc nhiều thread còn tranh nhau một spinlock của zone.

## Thay đổi chính
- Đặt `vm.zone_reclaim_mode = 0` và chạy với `numactl --interleave=all` trên mọi server.
- Tắt Transparent HugePages. Phần này chỉ dựa trên tương quan ở production, họ không tái hiện được.
- Dùng lại file segment thay vì tạo mới, để bớt rác trong page cache. Lúc viết bài mới chỉ có kết quả thử ban đầu.

Tỉ lệ query chậm hoặc timeout còn **một phần tư**.

## Cái giá
Bỏ tối ưu NUMA thì có lúc phải đọc RAM ở socket xa. Với database giữ dữ liệu trong RAM, tránh được một lần đọc đĩa lợi hơn nhiều.

## Bài học cho SWE
- Khi latency vọt mà RAM còn trống thì xem bộ nhớ theo từng NUMA zone (vì kernel quyết định theo zone, không theo tổng).
- Khi database đọc qua `mmap` thì thử tắt zone reclaim (vì kernel có thể đẩy chính dữ liệu đang dùng ra đĩa).
- Khi hệ thống tạo nhiều file ngắn hạn thì tự dùng lại file (vì Linux dọn rác trong page cache không khéo).

## Liên quan
- [[timeout-va-tail-latency]]
- [[storage-engine]] · [[he-thong-do-tre-thap]]
- [[pinterest-2025-search-mot-phan-trieu]] (cũng là index `mmap` bị kernel làm chậm) · [[hrt-2022-huge-pages-phan-1]]
