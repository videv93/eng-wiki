---
type: "source"
company: "Cloudflare"
year: 2017
year_note: "Ngày đăng 2017-01-01 (trên trang)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://blog.cloudflare.com/how-and-why-the-leap-second-affected-cloudflare-dns/"
tags: "Leap second, Monotonic clock, DNS, Go, Panic"
concepts: ["dong-ho-va-thoi-gian", "su-co-va-postmortem", "dns-va-network"]
fulltext: true
---
# Một giây nhuận làm DNS của Cloudflare panic (Cloudflare, 2017)

**[[cloudflare]] · 2017 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://blog.cloudflare.com/how-and-why-the-leap-second-affected-cloudflare-dns/)

> Theo Cloudflare, 2017.

## Bối cảnh
Đúng 00:00 UTC ngày 1/1/2017, một giây nhuận được chèn vào. RRDNS, DNS server Cloudflare tự viết bằng Go, bắt đầu panic trên một số máy. Lúc đỉnh, khoảng **0,2%** query DNS và dưới 1% request HTTP bị lỗi.

## Chuỗi hỏng
1. RRDNS hỏi DNS resolver nội bộ khi khách dùng CNAME, và đo thời gian trả lời bằng hiệu của hai lần `time.Now()`.
2. Giờ hệ thống lùi một giây trong lúc resolver trả lời vài millisecond, nên hiệu thành số âm.
3. Hàm làm mượt gộp nhiều phép đo, và sau vài lần thì giá trị trung bình cũng âm.
4. Bước chọn resolver theo trọng số đưa số đó vào `rand.Int63n`, hàm này panic khi nhận số âm.

## Vì sao
Code tin rằng thời gian không bao giờ lùi. Go lúc đó chưa có nguồn giờ monotonic. Resolver trả lời trong vài millisecond, không bù nổi một giây.

## Cách sửa
Khi thấy hiệu âm, RRDNS quên số đo cũ của resolver đó và đo lại từ đầu. Bản sửa lên một canary node trước, rồi tới nơi lỗi nhiều nhất. Máy bị nặng nhất được vá trong 90 phút; ảnh hưởng hết hẳn lúc 06:45 UTC.

## Bài học cho SWE
- Khi đo khoảng thời gian thì dùng monotonic clock (vì giờ hệ thống có thể bị chỉnh lùi).
- Khi một số đo đi vào hàm có điều kiện đầu vào thì chặn giá trị vô lý ngay lúc ghi nhận (vì qua vài bước làm mượt sẽ khó lần ra gốc).

## Liên quan
- [[dns-va-network]]
- [[dong-ho-va-thoi-gian]] · [[su-co-va-postmortem]]
- [[meta-2020-ntp-time-service]] (smear giây nhuận ở tầng NTP)
