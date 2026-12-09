---
type: "source"
company: "Meta"
year: 2021
year_note: "Ngày đăng 2021-04-27 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 77, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2021/04/27/developer-tools/reverse-debugging/"
tags: "Reverse debugging, Intel Processor Trace, Intel PT, eBPF, LLDB, Circular buffer, Symbolication, Execution trace, Latency analysis, Tracery, Production debugging"
concepts: ["observability-va-monitoring", "xu-ly-su-co-va-on-call"]
fulltext: true
---
# Reverse debugging at scale (2021)

**[[meta]] · 2021 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2021/04/27/developer-tools/reverse-debugging/)

> Theo Facebook, 2021. Bài mô tả công cụ đang xây, không có số đo overhead.

## Bối cảnh
- Ví dụ trong bài: service crash trên 0,1% server sau khi deploy, tức hàng nghìn server ở quy mô Facebook, khó tái tạo; dev có thể mất cả ngày.
- Giải pháp ghi rồi tua lại có sẵn, theo bài, có overhead quá lớn cho production cỡ Facebook.

## Thay đổi chính
Facebook trace CPU trên production và khi crash thì lưu lịch sử process để xem sau (2021):
1. Collector thu liên tục Intel Processor Trace (Intel PT, phần cứng chuyên dụng ghi các bước thực thi) cho mọi process vào circular buffer để giới hạn memory.
2. Khi process crash, một eBPF kernel probe báo collector trong vài mili giây để dừng thu và copy buffer của process đó; mọi cách thử khác chậm hơn. Trace và binary được lưu trên data center để phân tích sau trên máy khác, vì crash thường để máy ở trạng thái xấu.
3. Một component trong LLDB dựng lại instruction cùng symbol, rồi dựng cây lời gọi hàm, kể cả khi trace bắt đầu giữa chương trình.
4. Cây này trả lời nhanh stack trace tại một điểm lịch sử và hỗ trợ reverse-step-over mà không phải duyệt từng instruction (một hàm có thể có hàng triệu instruction).
5. Trace có timing chính xác nên dùng được cho latency analysis: so hai loại request cho thấy request B flush cache trước khi lấy dữ liệu, điều call stack sampling tổng hợp không thấy.

## Vì sao
- Hỗ trợ phần cứng của Intel PT làm tracing đủ rẻ để chạy production liên tục; vì không biết process nào crash khi nào nên phải thu liên tục, và buffer vòng giữ phần lịch sử gần crash nhất.
- Server lớn sinh hàng trăm megabyte trace mỗi giây; delay giữa crash và copy buffer càng lớn thì dữ liệu liên quan càng bị ghi đè, nên cần probe báo trong vài mili giây.

## Cái giá
Bài không nêu CPU overhead hay dung lượng trace, không có ví dụ bug đã giải bằng công cụ; VSCode và Tracery còn là kế hoạch.

## Bài học cho SWE
- Khi crash chỉ xảy ra ở một phần nhỏ fleet và không tái tạo được thì thu trace phần cứng liên tục vào buffer vòng và chỉ giữ khi crash (vì không biết trước process nào sẽ lỗi).

## Liên quan
- [[observability-va-monitoring]] · [[xu-ly-su-co-va-on-call]]
- [[meta-2021-fix-fast]] · [[meta-2020-health-compass-incident-tracker]]
