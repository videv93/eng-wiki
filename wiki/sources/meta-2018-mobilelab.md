---
type: "source"
company: "Meta"
year: 2018
year_note: "Ngày đăng 2018-10-19 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 76, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "5. Frontend & client"
url: "https://engineering.fb.com/2018/10/19/android/mobilelab/"
tags: "MobileLab, Performance regression, A/A experiment, Variance, CPU governor, Record and replay, tmpfs, Bisect, t-test"
concepts: ["kiem-thu-do-tin-cay", "kien-truc-frontend"]
fulltext: true
---
# MobileLab: bắt regression hiệu năng mobile nhỏ tới 1% (2018)

**[[meta]] · 2018 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2018/10/19/android/mobilelab/)

> Theo Facebook, 2018. Số liệu là theo bài. Bài trước: [[meta-2016-mobile-device-lab]], [[meta-2016-browserlab]], [[meta-2018-profilo]].

## Bối cảnh
- Khi app đã được tối ưu nhiều, việc quan trọng là chặn regression nhỏ: Facebook phải kiểm hàng nghìn commit mỗi ngày để bắt thay đổi nhỏ tới 1%. Hệ thống cũ chỉ tốt với thay đổi lớn, và dùng chính end-to-end correctness test làm performance test nên chạy lâu và thiếu deterministic; tốc độ và độ chính xác là than phiền chính.
- MobileLab so build control (tốt đã biết) với build treatment (mới) và chấp nhận 5% false positive, dùng t-test; test này giả định các trial độc lập và cùng phân phối (IID).

## Thay đổi chính
1. **Validation framework trước:** chạy nhiều A/A experiment (hai build giống nhau, kỳ vọng không có khác biệt) và cặp build có regression biết trước để đo false positive thực tế, variance, và tương quan giữa số thứ tự trial với giá trị đo. Trial ban đầu hoá ra không IID: có bước nhảy hiệu năng giữa chừng.
2. **Khoá tần số CPU/GPU:** benchmark CPU riêng cho thấy Android đổi tần số theo nhiệt độ và pin, nên máy chậm dần khi nóng. Facebook khoá CPU và GPU ở tần số cố định bằng governor; các máy cùng model thành fungible.
3. **HTTP proxy record/replay:** qua `adb reverse`, ghi request/response rồi replay để dữ liệu và timing từ server (GraphQL) không làm nhiễu, và chỉ còn test runner cùng điện thoại trong hệ thống.
4. **Khôi phục trạng thái đĩa:** sao lưu trạng thái app trước trial đầu và khôi phục giữa các trial.
5. **Bỏ các nguồn nhiễu còn lại:** mount thư mục data lên RAM disk (tmpfs) vì ghi đĩa dao động; đặt lại đồng hồ thiết bị (code TTL của cache đổi nhánh theo thời gian); đóng crash dialog trước mỗi trial; app gửi metric qua socket thay vì tail logcat.

Test API tối giản, không poll UI hay nạp thêm thư viện, để đi tới điểm đo nhanh nhất. MobileLab chạy mỗi giờ so nhánh production với master, phát hiện step change, tự bisect ra commit, báo người viết commit và chặn release cho tới khi sửa.

## Vì sao
- Kết quả: confidence interval tốt hơn 7 lần, false positive giảm 75% so với hệ thống cũ; variance giảm một bậc, bắt được regression dưới 1% chỉ với 50 trial; đã chặn hàng nghìn regression.
- Cái giá: tmpfs và record/replay làm benchmark ít giống production, nên Facebook bổ sung metric tiêu thụ (class đã nạp, byte ghi đĩa, memory cấp phát) và chỉ cần đúng hướng, không cần đúng độ lớn; mọi test chạy dạng A/B và báo chênh lệch. Regression lọt production thì dùng để bù chỗ hổng của lab.

## Bài học cho SWE
- Khi cần bắt regression nhỏ thì dựng framework A/A trước và cô lập từng nguồn nhiễu (tần số CPU, network, trạng thái đĩa, đồng hồ) (vì giả định IID của t-test sai sẽ làm false positive lệch hẳn).

## Liên quan
- [[kiem-thu-do-tin-cay]] · [[kien-truc-frontend]]
- [[meta-2016-mobile-device-lab]] · [[meta-2016-browserlab]] · [[meta-2018-profilo]]
