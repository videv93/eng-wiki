---
type: "source"
company: "GitLab"
year: 2021
year_note: "Đăng lại 2021-02-12 (ghi đầu bài)."
stage: "2. Tăng trưởng"
difficulty: "Khó"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://about.gitlab.com/blog/this-sre-attempted-to-roll-out-an-haproxy-change/"
tags: "HAProxy, Config rollout, opensnoop, BPF, PROXY protocol"
concepts: ["feature-flag-va-dynamic-config", "xu-ly-su-co-va-on-call"]
fulltext: true
---
# GitLab đổi port trong HAProxy mà HAProxy vẫn dùng port cũ (GitLab, 2021)

**[[gitlab]] · 2021 · 2. Tăng trưởng · Độ khó: Khó** — [bài gốc](https://about.gitlab.com/blog/this-sre-attempted-to-roll-out-an-haproxy-change/)

> Theo GitLab, 2021. Lỗi xảy ra ở staging, trên một trong hai node.

## Bối cảnh
GitLab bật PROXY protocol cho GitLab Pages: đổi port backend từ 1443 sang 2443 trong `haproxy.cfg` và thêm cờ gửi header PROXY. Sau reload, node đó lỗi TLS.

## Tìm nguyên nhân
1. Bắt gói tin: **không có traffic nào tới 2443**, vẫn đi 1443.
2. Loại các nghi phạm thường gặp: sai file, chưa reload, process cũ còn sống, health check. Không cái nào đúng.
3. Chạy config gần giống ở máy cá nhân thì lại đúng.
4. Đổi câu hỏi: port 1443 không còn trong config, vậy HAProxy đọc nó ở đâu?
5. Dùng `opensnoop` (BPF) xem process mở file nào lúc khởi động, thấy một **file state**.

## Vì sao
HAProxy có tính năng ghi state của backend ra file để giữ qua restart, ví dụ server đang bảo trì. Khi reload:
- process cũ ghi state, gồm cả port cũ;
- process mới đọc config có port mới;
- rồi đọc file state, khớp theo **tên server**, và ghi đè port cũ lên.

Kết quả là dữ liệu PROXY được gửi vào port TLS thường, và backend đóng kết nối.

## Cách sửa
Đổi tên server trong config, để không khớp với file state. Quy trình rollout HAProxy của GitLab phải tính tới điều này.

## Cái giá
Mỗi lần đổi port phải nhớ đổi tên. Bài không nói có bỏ file state không.

## Bài học cho SWE
- Khi process không làm theo config thì hỏi nó đang đọc những file nào (vì config có thể đúng mà bị nguồn khác ghi đè).
- Khi giữ state qua restart thì xác định rõ trường nào state được phép thắng config (vì nếu không, thay đổi biến mất mà không có lỗi nào).

## Liên quan
- [[feature-flag-va-dynamic-config]] · [[xu-ly-su-co-va-on-call]]
- [[meta-2010-outage-config-error]] (config và state mâu thuẫn, ở quy mô khác)
