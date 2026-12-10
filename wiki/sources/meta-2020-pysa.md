---
type: "source"
company: "Meta"
year: 2020
year_note: "Ngày đăng 2020-08-07 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 77, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2020/08/07/security/pysa/"
tags: "Pysa, Pyre, Static analysis, Taint analysis, Python, Instagram, Sanitizer, False positive, False negative, SQL injection, Open source"
concepts: ["bao-mat-ha-tang-va-secret", "ci-va-build-quy-mo-lon"]
fulltext: true
---
# Pysa: An open source static analysis tool to detect and prevent security issues in Python code (2020)

**[[meta]] · 2020 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2020/08/07/security/pysa/)

> Theo Facebook, 2020. Số liệu là theo bài (nửa đầu 2020, codebase server Instagram).

## Bối cảnh
- Sau Zoncolan cho Hack (2019), Facebook cần phân tích bảo mật tương tự cho Python. Codebase Python lớn nhất là hàng triệu dòng chạy server Instagram.
- Review tay một thay đổi có thể mất hàng tuần đến hàng tháng, trong khi mục tiêu là chặn issue trước khi code vào codebase.

## Thay đổi chính
Facebook xây Pysa (Python Static Analyzer) trên Pyre, type checker của họ, và open source cùng nhiều định nghĩa cần thiết (2020):
1. Pysa dùng cùng thuật toán và một phần code với Zoncolan: người dùng khai báo source (nơi dữ liệu quan trọng phát sinh, như `HttpRequest.GET` của Django) và sink (nơi dữ liệu không được tới, như `eval`, `os.open`).
2. Pysa chạy nhiều vòng phân tích để tính summary: hàm nào trả dữ liệu từ source, hàm nào có tham số cuối cùng chạm sink. Gặp luồng source→sink thì báo issue.
3. Để đi qua lời gọi hàm (interprocedural), Pysa cần map lời gọi tới implementation nên dùng thông tin type của Pyre.
4. Chạy trên đề xuất thay đổi của dev, Pysa trả kết quả trong khoảng một giờ; kết quả đi thẳng cho dev hoặc cho security engineer tuỳ loại issue và signal-to-noise của loại đó.
5. Để giảm false positive, Pysa có sanitizer (dừng hẳn theo dõi luồng khi đi qua hàm hay attribute nào đó) và feature (metadata gắn vào luồng, dùng lọc kết quả sau phân tích cho từng cặp source-sink, không xoá issue).

Kết quả nửa đầu 2020 trên server Instagram: Pysa phát hiện 44% issue security engineer tìm được; trong 330 issue duy nhất ở các thay đổi được đề xuất có 49 (15%) mức significant, 131 (40%) thật nhưng có yếu tố giảm nhẹ, và false positive được giữ ở 150 (45%). Một số loại issue đã tinh chỉnh cho ra 100% report hợp lệ.

## Vì sao
- Theo Facebook, nhiều issue security và privacy mô hình hoá được thành dữ liệu chảy vào chỗ không được phép (SQL injection, XSS, khung kiểm soát truy cập dữ liệu user).
- Họ thiên về tránh false negative vì bắt issue bảo mật quan trọng, chấp nhận thêm false positive; nhưng quá nhiều false positive gây alert fatigue và chìm issue thật, nên có sanitizer, feature và filter theo từng cặp.
- Họ rà các issue từ kênh khác như bug bounty để sửa false negative.

## Cái giá
Pysa chỉ bắt lỗi theo luồng dữ liệu: không kiểm được `user_is_admin` có chạy trước `delete_user` hay không. Để kịp phân tích trước khi change land, đôi khi coi cả object chứa dữ liệu (thêm false positive); chưa đưa decorator vào call graph nên có thể bỏ sót. Python động: không có type thì khó biết hàm nào được gọi, import động `os` qua chuỗi thì không thấy. Nên cần thêm type cho phần quan trọng. Bài nói thẳng không có static analyzer hoàn hảo.

## Bài học cho SWE
- Khi đã có tool taint analysis cho một ngôn ngữ thì tái dùng thuật toán và một phần code cho ngôn ngữ khác (vì Pysa dùng chung thuật toán Zoncolan và xây trên type checker có sẵn).
- Khi tool bảo mật chọn thiên về ít false negative thì cho thêm cách lọc theo từng cặp source-sink thay vì tắt cả rule (vì quá nhiều false positive làm mất tin cậy của tool).

## Liên quan
- [[bao-mat-ha-tang-va-secret]] · [[ci-va-build-quy-mo-lon]]
- [[meta-2019-zoncolan]] · [[meta-2017-finding-inter-procedural-bugs-at-scale-w]]
