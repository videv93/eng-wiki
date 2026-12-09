---
type: "source"
company: "Meta"
year: 2019
year_note: "Ngày đăng 2019-10-16 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 77, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2019/10/16/security/partially-blind-signatures/"
tags: "Blind signatures, Partially blind signatures, Digital signature, Anti-fraud, Data minimization, Linkability, Nonce, Replay attack, Rate limiting, W3C"
concepts: ["bao-mat-ha-tang-va-secret", "ma-hoa-dau-cuoi-va-quyen-rieng-tu"]
fulltext: true
---
# Fighting fraud using partially blind signatures (2019)

**[[meta]] · 2019 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2019/10/16/security/partially-blind-signatures/)

> Theo Facebook, 2019 (đề xuất nghiên cứu trình bày ở @Scale 2019, chưa phải hệ thống đang chạy).

## Bối cảnh
- Facebook cung cấp API để bên thứ ba báo event (ví dụ click ngoài Facebook) và phải phân biệt event thật với giả, như bot click tự động.
- Cách phổ biến là thu tín hiệu khó giả từ thiết bị (accelerometer, mức pin, các tín hiệu entropy cao). Theo bài, loại dữ liệu này khó để user biết và dễ gây lo ngại về privacy dù dùng chống fraud.
- Câu hỏi của Facebook: lượng thông tin tối thiểu cần thu để vẫn chặn được fraud ở quy mô lớn là gì.

## Thay đổi chính
Facebook đề xuất (2019), cùng browser maker và app developer, báo event kèm chữ ký thay cho tín hiệu thiết bị:
1. User journey có N touchpoint; mỗi bên vận hành touchpoint ký một giá trị bằng private key của mình. Report chỉ thêm N+1 tham số: một nonce ngẫu nhiên và N chữ ký.
2. Chữ ký thường cho phép mỗi bên nối report với log nội bộ của mình (linkability). Nên browser hoặc OS blind nonce trước khi gửi đi ký: bên ký chỉ thấy `blinded_nonce` và chữ ký; sau đó unblind thành chữ ký hợp lệ cho nonce gốc mà bên ký chưa từng thấy.
3. Mỗi touchpoint dùng `blinding_factor` khác nhau, nên các bên có chung dữ liệu cũng không nối được các request.
4. Browser hoặc OS tự sinh nonce và blinding factor, gọi endpoint ký out-of-band ngoài tầm với code app và extension, và thêm độ lệch ngẫu nhiên vào thời điểm gửi report.
5. Chặn replay bằng cách lưu nonce đã thấy và bỏ nonce trùng; chặn tài khoản giả hay bị chiếm bằng cách mỗi click chỉ nhận một chữ ký và rate limit tài khoản bất thường.
6. Partially blind signature: gắn thêm thông tin công khai vào chữ ký, ở đây là thứ tự touchpoint hay đích của quảng cáo, bằng cách dùng một cặp key cho mỗi URL đích. Chữ ký từ click quảng cáo chỉ hợp lệ cho hành trình tới đúng đích đó.

## Vì sao
- Attacker không giả được N chữ ký nếu không có N private key; vì mỗi bên chỉ thấy giá trị đã blind nên chữ ký không thể nối ngược về từng user.
- Nếu một touchpoint (ví dụ advertiser) không rate limit endpoint ký, attacker dùng tài khoản giả click quảng cáo bất kỳ, lấy chữ ký, rồi lấy tiếp chữ ký ở touchpoint yếu. Gắn đích vào chữ ký buộc attacker phải được phục vụ đúng quảng cáo dẫn tới touchpoint yếu, điều attacker không điều khiển được.

## Cái giá
Bài thừa nhận phương án không giải quyết mọi ca, kẻ tấn công quyết liệt vẫn chiếm được tài khoản. Nhiều key khó vận hành; cách khác dùng pairing-based curves nhưng thiếu implementation phổ biến trên các platform. Cần browser, OS vendor, app và website cùng triển khai API, và mọi touchpoint phải tự dựng endpoint ký có throttling.

## Bài học cho SWE
- Khi chống fraud bằng tín hiệu thiết bị gây lo ngại privacy thì chuyển sang chứng nhận có chữ ký mà bên ký không thấy giá trị gốc (vì report chỉ thêm nonce và chữ ký, không thêm dữ liệu về user).
- Khi chuỗi nhiều bên cùng cấp chữ ký thì gắn metadata như đích hoặc thứ tự vào chữ ký và rate limit từng endpoint (vì attacker luôn tìm mắt xích yếu nhất).

## Liên quan
- [[bao-mat-ha-tang-va-secret]] · [[ma-hoa-dau-cuoi-va-quyen-rieng-tu]]
- [[meta-2019-off-facebook-activity]] · [[meta-2019-delegated-credentials]]
