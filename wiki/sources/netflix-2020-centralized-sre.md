---
type: "source"
company: "Netflix"
year: 2020
year_note: "datePublished 2020-05-27 trong metadata bản Wayback 2022."
stage: "3. Quy mô lớn"
difficulty: "Dễ"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://netflixtechblog.com/keeping-customers-streaming-the-centralized-site-reliability-practice-at-netflix-205cc37aa9fb"
tags: "SRE, Incident manager, Service ownership, Business KPI alert, Post-incident analysis, Sociotechnical"
concepts: ["xu-ly-su-co-va-on-call", "mo-hinh-to-chuc-sre"]
fulltext: true
---
# Keeping Customers Streaming — The Centralized Site Reliability Practice at Netflix

**[[netflix]] · 2020 · 3. Quy mô lớn · Độ khó: Dễ** — [bài gốc](https://netflixtechblog.com/keeping-customers-streaming-the-centralized-site-reliability-practice-at-netflix-205cc37aa9fb)

## Bối cảnh
- Netflix theo mô hình **service ownership** ("full cycle developer"): team vận hành cái mình xây; phần lớn lỗi được team sở hữu bắt trước khi khách thấy.
- Vẫn cần một bên lo độ tin cậy **của toàn bộ dịch vụ**: team **CORE** (Critical Operations and Reliability Engineering) gồm SRE, Applied Resilience Engineer và Performance Engineer.

## Thay đổi chính (cách CORE làm việc)
- Khác phần lớn team SRE: CORE **không sở hữu service nào phục vụ khách**, không thường xuyên sửa code production, không xây hạ tầng, **không nhúng vào team service**.
- CORE cấu hình và trực các alert trên **KPI kinh doanh cấp cao** (ví dụ số lượt bắt đầu stream mỗi giây). Alert kêu thì on-call engineer CORE đánh giá phạm vi, xác định service liên quan, gọi team sở hữu, rồi **làm Incident Manager**.
- Incident Manager làm hoặc giao: điều phối, ra quyết định (ví dụ có sơ tán một region không), ghi chép, hỗ trợ điều tra kỹ thuật, liên lạc với các bộ phận khác. Không theo mô hình ITIL.
- Sau incident: hầu hết đi qua bước **"memorialization"** (viết lại diễn biến, giảm thiểu, việc tiếp theo); incident đặc biệt có Incident Review hoặc điều tra dài. Phân tích tập trung vào khía cạnh **sociotechnical**, chia sẻ ra ngoài nhóm liên quan.
- Ngoài giờ trực: sửa dashboard, alert, automation; tư vấn độ tin cậy (kiến trúc, observability, sức khoẻ on-call); cùng các team tìm và sửa rủi ro hệ thống mà incident lộ ra; xây công cụ incident.

## Vì sao
- Theo Netflix: tập trung riêng vào độ tin cậy cho CORE bandwidth để vừa chủ động tìm rủi ro vừa phản ứng; **góc nhìn toàn hệ** giúp thấy rủi ro hệ thống đang hình thành; là team trung tâm nên chia sẻ bài học và tư vấn cho cả tổ chức dễ hơn.

## Bài học cho SWE
- "Team tự trực" và "một nhóm trung tâm" không loại trừ nhau: team sở hữu bắt lỗi của service, nhóm trung tâm canh **tín hiệu kinh doanh** và incident commander liên team ([[xu-ly-su-co-va-on-call]]).
- Alert trên KPI kinh doanh bắt được những gì alert từng service bỏ sót.
- Postmortem nên nhìn cả con người và tổ chức, không chỉ máy.

## Liên quan
- [[mo-hinh-to-chuc-sre]]
- [[netflix-2011-bai-hoc-aws-outage]] · [[netflix-2016-cloud-migration]] · [[netflix-2018-evcache-ram-sang-ssd]]
- So với [[mercari-2022-embedded-sre]] (SRE nhúng vào team) và [[booking-2019-reliability-va-product-team]] (mức hỗ trợ theo độ quan trọng)
- [[monzo-2022-scaling-on-call]] (alert về team sở hữu, giữ nhóm technical incident manager chung)
- [[xu-ly-su-co-va-on-call]]
