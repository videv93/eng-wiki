---
type: "source"
company: "Meta"
year: 2011
year_note: "Ngày đăng 2011-09-15 (trong URL); script đầu tiên viết khoảng hai năm trước. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 62)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2011/09/15/data-center-engineering/making-facebook-self-healing/"
tags: "FBAR, Auto-remediation, Self-healing, Alert, Job queue, Remediation plugin, Hardware repair workflow, SRE"
concepts: ["tu-dong-hoa-van-hanh", "xu-ly-su-co-va-on-call"]
fulltext: true
---
# Making Facebook Self-Healing (2011)

**[[meta]] · 2011 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2011/09/15/data-center-engineering/making-facebook-self-healing/)

> Số liệu là "theo Facebook", năm 2011.

## Bối cảnh
- Ở quy mô Facebook luôn có server và phần mềm hỏng; thường không ảnh hưởng user nhưng incident nhỏ có thể lớn dần. Hạ tầng tăng quá nhanh để team Site Reliability tự xử lý tay các incident nhỏ lặp lại; họ cần thời gian cho incident lớn.

## Thay đổi chính
- **FBAR (Facebook Auto-Remediation):** từ các script cá nhân, tách phần chung thành API mô hình hoá hạ tầng, phần còn lại thành plugin khắc phục cho từng thành phần backend, và một daemon chạy workflow gồm các plugin đó.
- **Luồng:** monitoring phát alert; vòng Alert Fetch liên tục lấy alert mới, tính workflow, đưa vào job queue; Job Engine chạy plugin theo thứ tự ưu tiên. API cho plugin truy cập dữ liệu phần cứng và cấu hình của host, alert, điều khiển nguồn, chạy lệnh trên host và cấu hình service toàn site.
- **Ví dụ ổ cứng hỏng trên web server:** plugin đầu xác nhận và phân loại lỗi `hard_drive`; workflow rẽ nhánh: rút máy khỏi production, đánh dấu cần thay linh kiện. Kỹ thuật viên thay ổ rồi đánh dấu đã sửa; FBAR kiểm tra và đưa máy trở lại. Con người chỉ thay ổ cứng; mọi bước khác đều tự động.

## Vì sao
- Theo Facebook, hai kỹ sư duy trì FBAR làm việc của khoảng 200 system administrator; FBAR quản lý hơn 50% hạ tầng, và service nào vào FBAR thì độ tin cậy tăng rõ.

## Bài học cho SWE
- Tự động hoá việc lặp lại trước, để người lo incident lớn.
- Tách API hạ tầng chung khỏi plugin theo service; theo bài, FBAR đã mở cho các team backend tự viết plugin.

## Liên quan
- [[tu-dong-hoa-van-hanh]] · [[xu-ly-su-co-va-on-call]]
- [[meta-2016-netnorad]] · [[meta-2021-pcie-faults]]
