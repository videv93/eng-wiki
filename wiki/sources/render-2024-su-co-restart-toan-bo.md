---
type: "source"
company: "Render"
year: 2024
year_note: "Incident ngày 26/3/2024, theo tiêu đề bài."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://render.com/blog/root-cause-analysis-extended-service-disruption-3-26-24"
tags: "Feature flag, Blast radius, Disk attach, Rate limit"
concepts: ["su-co-va-postmortem", "deploy-va-release-an-toan", "cell-based-va-blast-radius"]
fulltext: true
---
# Một thay đổi restart mọi workload, và đĩa là thứ về sau cùng (Render, 2024)

**[[render]] · 2024 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://render.com/blog/root-cause-analysis-extended-service-disruption-3-26-24)

> Số liệu là theo Render, 2024.

## Bối cảnh
16:07 UTC, một thay đổi code ở control plane làm **mọi** workload của khách và của hệ thống restart cùng lúc. Không mất dữ liệu. Service không có đĩa về trong 20 phút, còn database và service có đĩa mất tới 18:45 với gói trả phí, 20:00 với gói miễn phí.

## Vì sao lọt tới production
- Thay đổi nằm sau feature flag, nhưng chính code của flag có lỗi nên phần hỏng **không chạy** ở môi trường thử.
- Hạ tầng test của staging và production khác nhau.
- Code đó chỉ cần chạm vài tài nguyên, nhưng có quyền restart service của khách.

## Vì sao phục hồi lâu
Service có đĩa khi restart thường sang máy khác, nên phải tháo đĩa rồi gắn lại. Một lần chỉ vài phút. Hàng trăm nghìn lần cùng lúc thì chạm rate limit của Render và của nhà cung cấp hạ tầng. Team nâng giới hạn, đồng thời tạm dừng Postgres miễn phí để ưu tiên khách trả tiền. Một phần logging và metric cũng cần đĩa nên mất theo.

## Sửa lâu dài
Tháo gắn đĩa theo batch, mục tiêu nhanh gấp khoảng 10 lần; siết quyền của control plane; thống nhất môi trường test.

Status page cũng đăng trễ 12 phút, ban đầu ghi nhẹ hơn thực tế.

## Bài học cho SWE
- Khi test một thay đổi sau feature flag thì xác nhận nhánh mới thật sự đã chạy (vì flag hỏng làm test xanh mà không thử gì).
- Khi tính thời gian phục hồi thì thử trường hợp mọi thứ restart cùng lúc (vì rate limit đặt cho từng ca lẻ).

## Liên quan
- [[su-co-va-postmortem]] · [[deploy-va-release-an-toan]] · [[cell-based-va-blast-radius]]
- [[render-2025-song-sot-su-co-aws]] · [[neon-2024-su-co-pageserver]]
