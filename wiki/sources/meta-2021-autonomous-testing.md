---
type: "source"
company: "Meta"
year: 2021
year_note: "Ngày đăng 2021-10-20 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 77, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2021/10/20/developer-tools/autonomous-testing/"
tags: "Integration testing, Autonomous testing, Fuzzing, Thrift, Twine, Test isolation, Record and replay, LD_PRELOAD, Mock, Test oracle, Canary"
concepts: ["kiem-thu-do-tin-cay", "ci-va-build-quy-mo-lon"]
fulltext: true
---
# Autonomous testing of services at scale (2021)

**[[meta]] · 2021 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2021/10/20/developer-tools/autonomous-testing/)

> Theo Facebook, 2021. Số liệu là theo bài.

## Bối cảnh
- Facebook tách business logic thành service viết, deploy, scale độc lập. Unit test kiểm logic trong một service nhưng không kiểm phụ thuộc giữa các service; theo bài, không có framework integration test dựng sẵn cho back-end service, nên họ tự xây.
- Test dùng mock thường underapproximate hệ thống vì mock chỉ cài một phần hành vi của dependency, và giữ mock tốn công. Integration test dùng service không sửa nên sát code production hơn.

## Thay đổi chính
Facebook xây hạ tầng integration test rồi thêm phần autonomous (2021), mượn ý từ fuzz testing:
1. Môi trường test dùng lại containerization và routing của production nhưng tạo thực thể tạm riêng cho mỗi test, nên không nhận request production và vẫn có thể được phép nối tới production khi cần. Request đi tới service cùng môi trường trước; nếu không có thì tới mock, replica in-memory, bị chặn, hoặc forward lên production (request read-only).
2. Input do test harness (chương trình chạy cạnh service) hoặc mock tạo; test oracle kiểm hành vi nhìn thấy từ ngoài (RPC response, tham số gọi mock, dữ liệu ghi vào database test) cùng crash, sanitizer và health monitoring.
3. Phần autonomous tự dựng môi trường từ định nghĩa production của service trên Twine, rồi isolation theo bốn bước: cho phép traffic read-only đã biết, cho owner đặt allowlist đích an toàn, chuyển mọi RPC chuẩn sang một universal mock giả lập được mọi service, chặn phần còn lại. Cách này cho phép chạy khoảng một phần ba số service trong môi trường test an toàn mà không cần người can thiệp.
4. Isolation kết hợp mức ứng dụng (chặn theo API, theo cả code gọi bằng stack trace) và mức network (IP:port). Họ chọn LD_PRELOAD (chặn `connect`, `sendto`, `sendmsg`, `sendmmsg` của libc) thay vì BPF vì linh hoạt hơn.
5. Input: Thrift cho biết API contract tường minh và reflection, nên tự sinh giá trị ngẫu nhiên đúng kiểu cho request và cho mock dependency, tức tự dựng fuzz harness. Với input cần ràng buộc phức tạp như checksum, họ ghi lại một phần nhỏ request production đã sanitize rồi mutate nhiều mức, hoặc replay nguyên vẹn để kiểm phiên bản mới xử lý được traffic của bản trước như canary test.
6. Oracle thêm các exception báo hiệu lỗ hổng: MySQL ProgrammingError gợi ý SQL injection, Python SyntaxError ở chuỗi qua `eval` gợi ý chạy code tuỳ ý.

Kết quả: fuzz an toàn khoảng một phần ba service Thrift của Facebook và tìm được hơn 1.000 bug, mỗi bug được báo cho owner; hai phần ba còn lại có setup khác chuẩn, quyền hạn chặt hoặc fail do isolation nghiêm.

## Vì sao
- Isolation quan trọng riêng với autonomous testing vì hạ tầng chọn input; một lần dữ liệu lỗi API từ test lọt vào monitoring, bị tưởng là lỗi production và gây alarm giả.
- Fuzz thường cần cắt đoạn code, viết harness và tôn trọng ràng buộc ngầm của API. Khi test ở mức service qua network, service không nên mong đợi gì về input, nên mọi crash đều là bug thật chứ không phải sai lệch giữa caller và callee.

## Cái giá
Fuzz ngẫu nhiên khó giải thích bug và khó tìm root cause hơn; lỗi vi phạm API contract dễ debug hơn crash. Debug integration test khó hơn unit test. Bài không nêu tỉ lệ false positive. Deploy theo hai bước: chạy nền cho càng nhiều service càng tốt không cần owner, rồi cho owner chọn bật trước khi deploy (opt-in vì test fail chặn pipeline deploy). Facebook mới bắt đầu đo coverage toàn service, trước đó chỉ đếm số bug.

## Bài học cho SWE
- Khi cần chạy test tự động trên service thật thì cô lập bằng allowlist, universal mock và chặn phần còn lại (vì test do hạ tầng chọn input có thể gây side effect, kể cả alarm giả).
- Khi có API contract máy đọc được (Thrift) thì sinh fuzz harness tự động từ đó, kết hợp request ghi lại để vượt validation (vì input ngẫu nhiên thuần không đi qua checksum hay ràng buộc phức tạp).

## Liên quan
- [[kiem-thu-do-tin-cay]] · [[ci-va-build-quy-mo-lon]]
- [[meta-2017-finding-inter-procedural-bugs-at-scale-w]] · [[meta-2019-zoncolan]] · [[meta-2020-probabilistic-flakiness]]
