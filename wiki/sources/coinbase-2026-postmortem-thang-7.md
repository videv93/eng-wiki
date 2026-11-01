---
type: "source"
company: "Coinbase"
year: 2026
year_note: "Bài đăng 2026-07-21; incident ngày 2026-07-14."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki   # sheet "Roadmap đọc" không có stage/difficulty
roadmap: "3. Vận hành & độ tin cậy"
url: "https://www.coinbase.com/blog/a-postmortem-of-our-july-14-2026-incident"
tags: "Postmortem, Kubernetes, Istio, Config change, Circular dependency, Break-glass"
concepts: ["su-co-va-postmortem", "deploy-va-release-an-toan"]
fulltext: false
read_via: browser   # crawler bị chặn; đọc qua trình duyệt ngày 2026-10-17
---
# A postmortem of our July 14, 2026 incident

**[[coinbase]] · 2026 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://www.coinbase.com/blog/a-postmortem-of-our-july-14-2026-incident)

> Incident thứ hai của Coinbase trong năm 2026 có trong wiki; incident trước: [[coinbase-2026-postmortem-thang-5]].

## Bối cảnh
- Một cluster Kubernetes production **dùng chung** chứa các service hạ tầng lõi; lưu lượng vào cluster đi qua **Istio ingress gateway**.
- Ở Coinbase, tiền di chuyển qua các **workflow bất đồng bộ**: khớp xong giao dịch, chuyển tiền, uỷ quyền thẻ đều là workflow, và chúng cần gọi các service hạ tầng trong cluster này.

## Diễn biến (14/7/2026, giờ ET)
- **12:34:** một thay đổi cấu hình thường lệ (thuộc đợt migrate sang mô hình deploy service mới) được review và đi qua pipeline chuẩn như một thay đổi **rủi ro thấp**.
- Do **trùng tên resource** mà kiểm tra trước production không phát hiện, thay đổi vô tình sửa resource của ingress gateway, làm gateway ngừng hoạt động. **12:37:** mọi lưu lượng vào cluster dừng; gần như mọi workflow nội bộ tạm dừng trên toàn nền tảng.
- Ảnh hưởng khoảng **50 phút**: không chuyển tiền ra/vào được (giao dịch đang bay hiện là "kẹt" chứ không lỗi, và xong sau khi hồi), thẻ debit bị từ chối, swap onchain qua DEX không dùng được, chuyển tiền và settlement của Exchange/Prime lỗi hoặc trễ, khách developer platform không nạp/rút được.
- **13:20** gateway phục hồi, **13:23** coi như đã giảm thiểu; backlog workflow chạy hết trong vài giờ sau. Theo Coinbase, tiền của khách không lúc nào gặp rủi ro.

## Vì sao khôi phục chậm hơn cần thiết
Cách sửa đơn giản: deploy lại gateway bản ổn định gần nhất. Hai thứ làm nó khó:
1. **Circular dependency:** truy cập network của kỹ sư tới công cụ deploy lại đi qua chính ingress gateway vừa hỏng, nên không rollback được theo quy trình thường.
2. **Đường break-glass có ma sát có chủ đích:** kỹ sư phải gọi tay workflow rollback trong cloud provider bằng quyền đặc quyền cấp tạm (just-in-time). Đường này chạy được, nhưng các bước kiểm tra quyền và thủ tục làm tốn thêm thời gian.

## Khắc phục
- Mở rộng guardrail lúc deploy để **phát hiện và chặn trùng tên resource**, để một deploy không thể sửa resource của thành phần bên cạnh; stress-test các guardrail này.
- Tăng độ dư giữa công cụ deploy và hạ tầng nó quản lý, để **công cụ cần dùng trong incident không bị chính incident đánh sập**.
- Kiểm toán và **diễn tập định kỳ đường break-glass** để nó nhanh và chắc khi cần.

## Bài học cho SWE
- "Thay đổi rủi ro thấp" trên cluster dùng chung có thể chạm thành phần dùng chung; kiểm tra phạm vi ảnh hưởng (resource bị đổi) chứ không chỉ nội dung thay đổi ([[deploy-va-release-an-toan]]).
- **Đường phục hồi không được đi qua thứ đang hỏng**: công cụ deploy, truy cập của kỹ sư phải có lối riêng ([[su-co-va-postmortem]]).
- Break-glass mà không diễn tập thì chậm đúng lúc cần nhanh; ma sát an ninh cần được cân với thời gian phục hồi.
- Workflow bất đồng bộ giúp giao dịch "chờ" thay vì "hỏng": khách thấy kẹt, nhưng không mất việc.

## Liên quan
- [[su-co-va-postmortem]]
- [[deploy-va-release-an-toan]]
- Cùng công ty: [[coinbase-2026-postmortem-thang-5]]
