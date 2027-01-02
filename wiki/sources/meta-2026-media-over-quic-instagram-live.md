---
type: "source"
company: "Meta"
year: 2026
year_note: "Ngày đăng 2026-10-12 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 68)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "4. Hành trình tiến hoá"
url: "https://engineering.fb.com/2026/10/12/video-engineering/shipping-media-over-quic-at-meta-scale-for-instagram-live-ingest/"
tags: "Media over QUIC, MoQ, RUSH, Instagram Live, Ingest, moxygen, mvfst, Edge translation, Rollout, TCP fallback"
concepts: ["migration-khong-downtime", "realtime-va-fan-out", "deploy-va-release-an-toan", "transport-protocol"]
fulltext: true
---
# Shipping Media Over QUIC at Meta Scale for Instagram Live Ingest (2026)

**[[meta]] · 2026 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2026/10/12/video-engineering/shipping-media-over-quic-at-meta-scale-for-instagram-live-ingest/)

> Số liệu là theo Meta, năm 2026.

## Bối cảnh
- Gần mười năm, ingest live video của Meta chạy trên RUSH, giao thức nội bộ trên QUIC thay RTMP. Một user vừa live vừa gọi thoại đi qua ba protocol stack, mỗi stack có hạ tầng và monitoring riêng.
- MoQ là chuẩn IETF đang soạn: đơn vị là **track** (luồng object có địa chỉ), publisher đẩy, subscriber nhận qua relay; relay cache và forward theo metadata mà không đọc payload, và hai subscriber của cùng track có thể chạy ở latency khác nhau.
- Meta chọn ingest Instagram Live trước vì đây là surface live lớn nhất, và RUSH do một mình Meta phát triển nên tụt sau hệ sinh thái mở.

## Thay đổi chính
Mục tiêu là đổi transport mà user không thấy khác:
1. **App broadcaster** (bốn app) nhúng publisher MoQ dựng trên moxygen và mvfst; một config parameter chọn MoQ hay RUSH cho từng buổi live.
2. **Server tạo stream URL** đưa buổi live thuộc nhóm experiment tới endpoint hỗ trợ MoQ, nên tăng giảm tỉ lệ trong vài phút, không phụ thuộc user cập nhật app.
3. **Edge endpoint** nhận kết nối MoQ và một translation layer đổi frame MoQ sang định dạng RUSH; backend phía sau không đổi gì. Lớp dịch là tạm, sẽ bỏ khi backend đọc MoQ trực tiếp.
4. **Client** đua handshake TCP và QUIC lúc bắt đầu buổi live và giữ bên thắng cho cả phiên, vì UDP/443 vẫn bị chặn hoặc giới hạn ở một phần network doanh nghiệp và nhà mạng; nhánh TCP tạm dùng fallback của RUSH.

## Vì sao
- Lớp dịch ở edge tách việc đổi wire format khỏi việc viết lại pipeline; rollback chỉ là đổi config.
- Định tuyến ở server cho phép rollout theo nhóm experiment thay vì chờ phiên bản app phủ rộng.
- Spec còn đổi nên team ghim từng bản draft và giữ shim cho client cũ. QUIC mã hoá cả framing, nên team thêm tracing hiểu MoQ ở edge để thấy event theo object.
- Kết quả sau vài tháng experiment: MoQ ngang RUSH trên các chỉ số chất lượng stream và độ tin cậy dùng cho rollout. Bài không công bố số nào, và mục tiêu chỉ là ngang bằng, chưa phải tốt hơn.

## Bài học cho SWE
- Khi thay protocol dưới một hệ thống đang chạy, dịch sang định dạng cũ ở biên trước rồi mới sửa backend, vì gộp hai thay đổi làm khó tìm lỗi và khó rollback.
- Khi một transport mới có thể bị network chặn, chọn transport mỗi phiên bằng cách đua handshake, vì đoán trước theo loại network sẽ sai ở các trường hợp lẻ.

## Liên quan
- [[transport-protocol]]
- [[migration-khong-downtime]] · [[realtime-va-fan-out]] · [[deploy-va-release-an-toan]]
- [[meta-2020-quic]] · [[meta-2020-live-streaming]]
