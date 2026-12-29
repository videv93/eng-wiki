---
type: "source"
company: "Cloudflare"
year: 2023
year_note: "Năm lấy từ danh sách nguồn; log trong bài là từ tháng 11/2022."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://blog.cloudflare.com/a-debugging-story-corrupt-packets-in-af_xdp-kernel-bug-or-user-error/"
tags: "AF_XDP, Linux kernel, Race condition, ftrace, NAPI"
concepts: ["hardware-failure-va-data-corruption"]
fulltext: true
---
# Packet hỏng sau khi đã đọc đúng: từ log tới một race trong kernel (Cloudflare, 2023)

**[[cloudflare]] · 2023 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://blog.cloudflare.com/a-debugging-story-corrupt-packets-in-af_xdp-kernel-bug-or-user-error/)

> Mô tả là theo Cloudflare, 2023.

## Bối cảnh
flowtrackd chống tấn công TCP, nhận packet qua AF_XDP: kernel và ứng dụng dùng chung một vùng memory chia thành frame. Mỗi frame có một descriptor chạy vòng qua bốn queue FILL, RX, TX, COMPLETION. Thỉnh thoảng chương trình crash vì packet bị cụt ở lần đọc **thứ hai**, dù lần đầu vẫn đúng.

## Truy tìm
1. Ghi lại packet thay vì crash. Độ dài trong header lệch với độ dài trong descriptor, và hai packet thường **đổi độ dài cho nhau**.
2. In thêm địa chỉ. Gần như mọi packet hỏng trên một server dùng chung một descriptor: cùng một frame đang nằm trong queue hai lần. Tài liệu AF_XDP nói đây thường là lỗi của ứng dụng.
3. Dùng state machine theo dõi descriptor. Kết quả mâu thuẫn, lúc chỉ vào kernel, lúc chỉ vào app.
4. Dựng 10 máy ảo chạy tải liên tục, tái hiện được khoảng một lần mỗi ngày. Dùng **ftrace** như hộp đen: ghi vòng tròn sự kiện của cả app lẫn kernel, dừng ngay khi thấy sai.
5. Kiểm tra thêm một luật chặt hơn: thứ tự vào FILL phải khớp thứ tự ra RX. Lỗi giờ bị bắt sớm hơn nhiều.
6. Ghi `0xdeadbeef…` vào ô RX đã đọc. Nhận lại đúng giá trị đó chứng minh app đang đọc một ô **chưa được ghi**.

## Nguyên nhân
Driver `veth` báo đã xong lượt xử lý rồi mới flush queue. Trong khe đó, một CPU khác được phép chạy tiếp, tăng con trỏ trước khi ghi địa chỉ. Lệnh flush của CPU đầu làm lộ ô còn mang địa chỉ cũ. Bản vá đưa flush lên trước khi báo xong, và đã vào kernel.

## Cái giá
Lỗi hiếm, có server chạy cả ngày mới gặp. Tác động là latency tăng nhẹ do TCP phải gửi lại packet bị bỏ. Bài không nêu số giờ điều tra hay tỉ lệ packet hỏng.

## Bài học cho SWE
- Khi lỗi hiếm và log quá nhiều thì ghi vòng tròn rồi dừng lúc phát hiện sai (vì chỉ vài sự kiện ngay trước lỗi mới đáng xem).
- Khi kiểm tra bất biến thì chọn điều kiện chặt nhất có thể (vì điều kiện lỏng chỉ báo sau khi lỗi đã đi rất xa).

## Liên quan
- [[hardware-failure-va-data-corruption]]
- [[mistral-2026-ro-ri-bo-nho-vllm]] · [[allegro-2023-lmdb-khoa-ghi-khi-doc]]
