---
type: "source"
company: "Uber"
year: 2023
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://www.uber.com/us/en/blog/cinnamon-using-century-old-tech-to-build-a-mean-load-shedder/"
tags: "Load shedding, PID controller, Priority, Goodput"
concepts: ["load-shedding-va-backpressure"]
fulltext: true
---
# Cinnamon: load shedder không cần cấu hình (Uber, 2023)

**[[uber]] · 2023 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://www.uber.com/us/en/blog/cinnamon-using-century-old-tech-to-build-a-mean-load-shedder/)

> Theo Uber, 2023.

## Bối cảnh
Uber có hàng nghìn microservice. Load shedder trước đó, QALM, dùng CoDel để phát hiện quá tải, nhưng service phải tự khai mức ưu tiên của caller và số request đồng thời tối đa. Phần cấu hình cản việc áp dụng; con số đồng thời lại đổi theo request, phần cứng và hàng xóm trên host. Ưu tiên theo caller còn sai khi một service vừa phục vụ app vừa phục vụ hệ test.

## Thay đổi chính
Cinnamon là RPC middleware cho service Go. Đường đi của một request:
1. Edge gắn mức ưu tiên và truyền xuống mọi service qua Jaeger: 6 tier, mỗi tier 128 cohort chia theo user (768 mức), nên các service cùng cắt một nhóm user.
2. Rejector quyết định bỏ hay nhận; endpoint bị coi là quá tải khi queue không rỗng lần nào trong khoảng 10 giây.
3. Request được nhận vào priority queue.
4. Scheduler chỉ cho một số request chạy đồng thời (inflight limit).
5. Đợi quá lâu (thường 33% timeout của request) thì trả lỗi rate limit.

Hai vòng điều khiển chạy nền: PID controller chỉnh tỉ lệ cắt theo luồng vào và ra của queue, auto-tuner chỉnh inflight limit theo latency ([[uber-2023-cinnamon-auto-tuner]]).

## Vì sao
Chỉ giới hạn đồng thời thì queue vẫn hình thành; chỉ đặt ngưỡng cắt thì service vẫn có thể nhận việc quá sức. PID tìm ra mức cắt nhanh rồi hạ chậm, nên tránh được kiểu CoDel dao động giữa cắt hết và không cắt gì.

Thử nghiệm năm 2023 trên hai instance, năng lực tổng khoảng 1.300 RPS, nửa traffic tier 1, nửa tier 5: ở 3.000 RPS, tổng goodput của QALM còn 552 (khoảng 40% năng lực), Cinnamon giữ gần năng lực. P99 của tier 1 dưới Cinnamon ở dưới 500 ms, P50 khoảng 180 ms; QALM tiến tới timeout 1 giây.

## Cái giá
Ở 1.500 RPS, QALM cho goodput nhỉnh hơn một chút, vì auto-tuner cần vài phút tìm inflight limit. Request bị từ chối vẫn tốn tài nguyên, nên năng lực giảm dần khi tải đẩy vào càng cao.

## Bài học cho SWE
- Khi load shedder phải chạy trên hàng nghìn service thì bỏ tham số do người khai (vì chúng tốn công và lỗi thời).
- Khi nhiều layer cùng cắt tải thì truyền một mức ưu tiên từ edge (vì mỗi service tự quyết mà vẫn thống nhất bỏ cái gì).

## Liên quan
- [[load-shedding-va-backpressure]]
- [[uber-2023-cinnamon-auto-tuner]] (phần về inflight limit)
