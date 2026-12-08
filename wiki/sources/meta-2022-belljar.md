---
type: "source"
company: "Meta"
year: 2022
year_note: "Ngày đăng 2022-05-05 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 65)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2022/05/05/developer-tools/belljar/"
tags: "BellJar, Recoverability, Disaster recovery, Circular dependency, Fault injection, Allowlist, Runbook, Recovery graph, DNS, Configuration, PKI, CI/CD"
concepts: ["kiem-thu-do-tin-cay", "do-tin-cay-va-multi-region"]
fulltext: true
---
# BellJar: A new framework for testing system recoverability at scale (2022)

**[[meta]] · 2022 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2022/05/05/developer-tools/belljar/)

> Theo Meta, năm 2022. Bài không nêu số service đã dùng hay số dependency vòng tìm được.

## Bối cảnh
- Hạ tầng nền của Meta cũng là software bình thường: cần chỗ chạy, upgrade, config, state bền, gọi service khác. Tự viết lại mọi thứ cho từng hệ thống để cô lập hoàn toàn là phi thực tế, nhưng dựa vào hạ tầng chung mà không kiểm soát thì sinh ra circular dependency không ai biết.
- Thứ tự khôi phục hệ thống A trước hay B trước từng phải tìm trong wiki, hỏi kỹ sư lâu năm hay đọc commit history.
- Cách test thường là bỏ từng dependency: "Foo ra sao nếu mất Bar?". Với hàng nghìn dependency, liệt kê hết các trường hợp là không thể.

## Thay đổi chính
Meta lấy **recoverability** làm ràng buộc thiết kế: coupling chấp nhận được nếu nó không cản việc khôi phục. BellJar hỏi ngược lại: "Foo cần những gì tối thiểu để lên được trạng thái khoẻ?"
1. **Môi trường BellJar** là một nhóm VM tạm, xoay vòng lease, xoá, cập nhật. **Fault injection engine** blackhole traffic trên mọi interface, kể cả loopback, nên máy trông như lúc toàn bộ hạ tầng Meta sập, chỉ còn OS.
2. **Service owner** mở lại từng thứ theo allowlist: DNS, một storage cluster cụ thể, read path của package backend.
3. **Service owner** viết test bằng vài dòng Python: service cần test, phần cứng, runbook khôi phục (chính các lệnh shell người vận hành sẽ gõ), tiêu chí khoẻ, tool, và allowlist điều kiện khôi phục. Kết quả là đúng hoặc sai.
4. **CI/CD** chạy test cho mọi release candidate; mỗi lần test pass, tài liệu runbook HTML được sinh lại.
5. **Team BellJar** ghép các yêu cầu "bước đầu" của từng service thành recovery graph toàn hệ thống để tìm vòng phụ thuộc bắc cầu.

## Vì sao
- Test theo allowlist bắt được dependency mới mà không cần biết trước chúng tồn tại. Bài kể vài dependency lạ: nâng Python 2 lên 3 làm tool khôi phục phụ thuộc một service ít ai biết; kiểm tra quyền làm tool khẩn cấp phụ thuộc web front end; library logging và tracing làm tool container dừng bằng SIGABRT.
- Cache và fallback làm hệ thống khó hỏng, nhưng che mất RPC: nhiều team lần đầu thấy production không có cache config và service discovery là trong BellJar.
- Onboard từng bước: viết runbook khi mọi thứ còn chạy, rồi rút dần allowlist tới mức tối thiểu; mỗi lần rút lộ ra dependency cần gỡ.
- Recovery graph khác với quan hệ runtime thấy qua distributed tracing, nên tracing không thay được test này.
- Pattern chung: PKI phải được đầu tư sớm vì mọi container cần certificate; DNS bị coi như tài nguyên cục bộ dù là hệ thống remote, nên một số hệ thống discovery dùng IP cố định qua routing protocol; chính hệ thống config cũng cần giá trị đóng gói sẵn và đường giao khẩn cấp.
- Cái giá theo bài: team BellJar phải tốn nhiều công để môi trường test hỏng thật sự theo cách tệ nhất, và phải làm tool chung (dựng container khi orchestrator chết, phân phối binary khẩn cấp, ACL cho tool khẩn cấp).

## Bài học cho SWE
- Khi kiểm khả năng khôi phục của service hạ tầng, bắt đầu từ môi trường không có gì rồi mở dần theo allowlist, vì liệt kê từng dependency để tắt không bao giờ đủ và library đổi liên tục sẽ thêm dependency mới.
- Khi runbook khôi phục hiếm khi được dùng, viết nó thành test chạy trong CI và sinh tài liệu từ test, vì runbook không chạy sẽ cũ dần.
- Khi tool khẩn cấp dựa vào DNS hoặc config, cho chúng nhận IP trực tiếp và có giá trị đóng gói sẵn, vì chính DNS và hệ thống config có thể là thứ đang hỏng.

## Liên quan
- [[kiem-thu-do-tin-cay]] · [[do-tin-cay-va-multi-region]]
- [[meta-2020-zookeeper-twine]] · [[meta-2021-outage-4-thang-10]] · [[meta-2022-foqs-disaster-ready]]
