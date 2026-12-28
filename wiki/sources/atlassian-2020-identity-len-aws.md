---
type: "source"
company: "Atlassian"
year: 2020
year_note: "`datePublished` 2020-07-25."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://www.atlassian.com/engineering/migrating-the-atlassian-identity-platform-to-aws"
tags: "AWS, Cloud migration, Decomposition, Multi-tenant, Optimistic locking, Identity"
concepts: ["cloud-migration", "monolith-va-microservices", "migration-khong-downtime"]
fulltext: true
---
# Atlassian dời Identity Platform: code đi trước, dữ liệu đi sau (Atlassian, 2020)

**[[atlassian]] · 2020 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://www.atlassian.com/engineering/migrating-the-atlassian-identity-platform-to-aws)

> Theo Atlassian, 2020. Bài không nêu thời gian hay số liệu tải.

## Bối cảnh
User Management là một monolith single-tenant trong data center, giữ người dùng, nhóm và session. Atlassian muốn nó thành các service multi-tenant trên AWS.

## Hai cách, và cách ở giữa
- **Lift and shift:** ít đổi code. Nhưng có thể vẫn phải sửa nhiều mới chạy được ở nơi mới, và team vẫn kẹt với monolith. Jira và Confluence đi đường này.
- **Viết lại hết:** tới đích sớm hơn, nhưng dễ trễ hạn và sai hành vi.

Identity chọn ở giữa, tách theo thứ tự:
1. Bỏ chức năng không còn ai cần.
2. Cắt dọc theo mảng ít dính nhau, như quản lý người dùng và session, để nhiều team làm song song.
3. Trong mỗi mảng, dời **business logic** lên AWS trước, vẫn gọi về monolith và database ở data center.
4. Dời domain model và dữ liệu thành một pha riêng.

## Vì sao
Dời code dễ hơn dời dữ liệu, nên tách hai việc thì mỗi pha nhỏ lại. Cắt dọc còn cho mỗi mảng chọn kho phù hợp, vì session đổi thường xuyên hơn nhiều so với thành viên nhóm.

## Đổi chỗ ghi mà không dừng
Dữ liệu được copy dần ở nền. Lúc chuyển, trong chốc lát cả hai hệ đều có thể nhận ghi; Atlassian chấp nhận vì tần suất ghi thấp, rồi so dữ liệu trước và sau để sửa chỗ lệch. Họ gọi cách này là chưa hoàn hảo nhưng rẻ hơn dual write. Session thì không dời: để hết hạn, cái mới tạo ở hệ mới.

## Cái giá
Cùng lúc đó họ còn một migration khác, gộp tài khoản người dùng, kéo dài vì để người dùng tự chọn lúc chuyển. Hai cuộc cùng chạy vẫn xong, nhưng Atlassian **không khuyên ai làm vậy**. Migration dở dang giữ chân kỹ sư và làm kiến trúc phức tạp thêm.

## Bài học cho SWE
- Khi dời một monolith thì tách pha dời code khỏi pha dời dữ liệu (vì mỗi pha có kiểu rủi ro riêng).
- Khi lên kế hoạch migration thì định sẵn lúc chuyển từ tự nguyện sang bắt buộc, và đụng nhóm khách phức tạp từ sớm (vì phần đuôi quyết định ngày xong).

## Liên quan
- [[cloud-migration]] · [[monolith-va-microservices]] · [[migration-khong-downtime]]
- [[atlassian-2019-multi-region-latency-thap]] (chạy nhiều region để giảm latency)
