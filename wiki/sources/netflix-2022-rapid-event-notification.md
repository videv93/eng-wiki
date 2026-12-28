---
type: "source"
company: "Netflix"
year: 2022
year_note: "Năm theo queue; bản Wayback sớm nhất 2022-03-23."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://netflixtechblog.com/rapid-event-notification-system-at-netflix-6deb1d2b57d1"
tags: "Notification, Priority queue, Push and pull, Dedup, Bulkhead, SQS"
concepts: ["notification-platform", "realtime-va-fan-out", "load-shedding-va-backpressure"]
fulltext: true
---
# RENO: hệ báo thay đổi tới mọi thiết bị của Netflix (Netflix, 2022)

**[[netflix]] · 2022 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://netflixtechblog.com/rapid-event-notification-system-at-netflix-6deb1d2b57d1)

> Theo Netflix, 2022.

## Bối cảnh
Khi member xem một tập phim, đổi gói hay sửa hồ sơ, mọi thiết bị của họ phải cập nhật. Điện thoại gần như luôn online, còn smart TV tắt phần lớn thời gian. Lúc đỉnh có khoảng **150.000 event/giây**.

## Thay đổi chính
Đường đi của một event:
1. Manhattan, framework event nội bộ, gom event từ nhiều service về một nguồn.
2. Event vào queue SQS theo **priority** của ca dùng; mỗi priority có cluster xử lý riêng.
3. Cluster bỏ event quá cũ, gộp event trùng, tìm thiết bị đang online và phù hợp.
4. Hệ gửi đẩy tới từng nền tảng song song: APNS, FCM, hoặc Zuul Push cho web và TV.
5. Cassandra giữ mọi notification theo thiết bị để thiết bị tự hỏi lại sau.

**Push kết hợp pull:** server đẩy ngay, và thiết bị vẫn hỏi lại ở một số thời điểm trong vòng đời app.

## Vì sao
- **Không chỉ pull:** app hỏi liên tục sẽ chạm giới hạn hoạt động của iOS và Android.
- **Không chỉ push:** TV đang tắt sẽ lỡ thông báo; thiết bị đời cũ không hỗ trợ push.
- **Lọc theo tuổi trước tiên:** event cũ không còn giá trị, và khi upstream bị dồn thì chúng làm ngập queue.
- **Tách theo nền tảng:** một dịch vụ push bên ngoài hỏng không chặn các nền tảng còn lại.
- **Scale lên nhanh hơn scale xuống,** để đuổi kịp queue khi tải tăng đột ngột.

## Cái giá
Việc giao là best-effort theo từng nền tảng; guaranteed delivery và batching mới đang được cân nhắc. Bài không nêu latency đầu cuối, tỉ lệ mất hay incident nào.

## Bài học cho SWE
- Khi thiết bị đích không luôn online thì lưu notification để thiết bị tự lấy lại, bên cạnh push (vì push chỉ tới được thiết bị đang mở).
- Khi event chỉ có giá trị lúc còn mới thì lọc theo tuổi ngay đầu pipeline (vì backlog cũ chiếm chỗ của event đang cần).

## Liên quan
- [[notification-platform]] · [[realtime-va-fan-out]] · [[load-shedding-va-backpressure]]
- [[uber-2020-ramen-push-platform]] (cùng bài toán, chọn push hoàn toàn)
