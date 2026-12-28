---
type: "source"
company: "Zalando"
year: 2021
year_note: "Tháng 11/2021 (trong URL)."
stage: "3. Quy mô lớn"
difficulty: "Dễ"
assessed_by: wiki
roadmap: "4. Hành trình tiến hoá"
url: "https://engineering.zalando.com/posts/2021/11/technical-debt.html"
tags: "Technical debt, Rotation, Backlog, Prioritization, Engineering management"
concepts: ["deprecation-va-technical-debt"]
fulltext: true
---
# Zalando giảm nợ kỹ thuật bằng phiên trực mỗi tuần (Zalando, 2021)

**[[zalando]] · 2021 · 3. Quy mô lớn · Độ khó: Dễ** — [bài gốc](https://engineering.zalando.com/posts/2021/11/technical-debt.html)

> Theo một engineering lead của Zalando, 2021, cho một team hơn chục service.

## Bối cảnh
Team Merchant Orders có hơn **70** ticket nợ kỹ thuật, cái cũ nhất từ ba năm trước. Không có quy trình nào, nên danh sách chỉ dài ra.

## Thay đổi chính
Dọn nợ thành một **phiên trực** như on-call: mỗi tuần một kỹ sư.
1. Đầu tuần, kỹ sư tới phiên chọn việc: một ticket có sẵn, hoặc mở một service ra đọc để tìm nợ chưa ai ghi.
2. Việc này được làm trước backlog thường, ít nhất một ngày trong tuần, và được tính khi lập kế hoạch.
3. Ticket được chấm độ phức tạp và tác động từ 1 tới 5. Nên bắt đầu từ việc dễ mà tác động khá.
4. Lead theo dõi xem các ticket đã đóng có cân bằng không.

## Vì sao để kỹ sư tự chọn
Ticket nằm ba năm cho thấy không ai muốn làm. Xếp hạng rồi giao xuống sẽ mất phần động lực đó. Lead chỉ ra lợi ích đo được, ví dụ một việc đã giảm **500 USD** tiền AWS mỗi tuần.

Việc khẩn không vào đây: nó là bug hoặc việc vận hành, phải làm ngay.

## Vì sao có phần đọc service
Có loại nợ không ai biết là nợ: thiết kế từng đúng nhưng nay đã có cách tốt hơn. Đọc lại code mới thấy, và on-call cũng hiểu service hơn.

## Kết quả
Tám tuần đầu xong hơn mười cải tiến. Danh sách ngừng phình trong hai tuần, rồi giữ ngang, và sau khoảng sáu tháng thì bắt đầu giảm, lần đầu trong ba năm.

## Cái giá
Mỗi tuần mất ít nhất một ngày công. Để tự chọn thì việc quan trọng mà khó chịu có thể bị né, nên lead vẫn phải nhìn. Việc lớn không vừa một tuần, phải gom thành project riêng.

## Bài học cho SWE
- Khi nợ kỹ thuật chỉ tăng thì gán một người mỗi tuần (vì việc của cả team là việc không của ai).
- Khi đo tiến độ thì nhìn tốc độ tăng trước, tổng số sau (vì ngừng phình là dấu hiệu đầu tiên thấy được).

## Liên quan
- [[deprecation-va-technical-debt]]
- [[linkedin-2017-khai-tu-inbox-war]] (dọn một service cũ tới cùng)
