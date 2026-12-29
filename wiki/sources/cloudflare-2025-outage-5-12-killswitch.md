---
type: "source"
company: "Cloudflare"
year: 2025
year_note: "Incident 5/12/2025 (trong URL)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://blog.cloudflare.com/5-december-2025-outage/"
tags: "Outage, Killswitch, Global config, Lua, WAF"
concepts: ["feature-flag-va-dynamic-config", "su-co-va-postmortem"]
fulltext: true
---
# Cloudflare 5/12/2025: tắt một công cụ test làm lỗi 28% traffic (Cloudflare, 2025)

**[[cloudflare]] · 2025 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://blog.cloudflare.com/5-december-2025-outage/)

> Theo Cloudflare, 2025. Giờ UTC.

## Bối cảnh
Để chặn một lỗ hổng của React Server Components, Cloudflare tăng buffer đọc body của WAF từ 128 KB lên 1 MB. Thay đổi này đi qua hệ rollout dần. Công cụ test WAF nội bộ không chịu được buffer mới, nên team tắt nó bằng một thay đổi thứ hai.

## Diễn biến
1. Thay đổi thứ hai đi qua **hệ config toàn cục**, tới mọi server trong vài giây, không có bậc rollout.
2. Killswitch bỏ qua rule có hành động `execute` đúng như thiết kế.
3. Đoạn code xử lý kết quả vẫn đọc object của hành động đã bị bỏ qua, gặp giá trị nil và ném lỗi Lua.
4. Khách dùng proxy đời cũ kèm bộ rule Managed Ruleset nhận HTTP 500 cho gần như mọi request.
5. Cảnh báo tự động sau ba phút; hoàn tác xong sau 25 phút.

## Vì sao
Killswitch đã dùng nhiều lần, có quy trình chuẩn và được làm đúng quy trình, nhưng **chưa từng dùng với hành động `execute`**. Lỗi nằm yên nhiều năm trên một nhánh không ai chạy. Bản proxy mới viết bằng Rust không gặp lỗi này.

Hai tuần trước, một file config khác cũng lan toàn network và gây outage. Các thay đổi để chặn kiểu lỗi đó đã lên kế hoạch nhưng **chưa làm xong**.

## Thay đổi sau incident
- Config có version, rollout theo bậc, kiểm health và rollback như phần mềm.
- **Fail-open:** config hỏng thì ghi log, dùng trạng thái tốt gần nhất hoặc cho traffic qua.
- Khoá mọi thay đổi trên network cho tới khi có công cụ tốt hơn.

## Bài học cho SWE
- Khi có killswitch thì test nó với mọi loại đối tượng nó có thể tắt (vì nó được dùng lần đầu đúng lúc không được phép hỏng).
- Khi một thay đổi trông vô hại thì vẫn đi đường rollout dần (vì đường tới mọi server trong vài giây chỉ đáng dùng khi đang có incident).

## Liên quan
- [[feature-flag-va-dynamic-config]] · [[su-co-va-postmortem]]
- [[cloudflare-2025-outage-18-11-feature-file]]
