---
type: "source"
company: "Go"
year: 2022
year_note: "Ngày đăng 2022-03-31 theo mục lục The Go Blog."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://go.dev/blog/supply-chain"
tags: "Go modules, Checksum database, Minimal version selection, Lockfile, Supply chain"
concepts: ["supply-chain-va-lo-hong", "ci-va-build-quy-mo-lon"]
fulltext: true
---
# Go thiết kế toolchain để dependency độc hại khó lan (Go, 2022)

**[[go]] · 2022 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://go.dev/blog/supply-chain)

> Theo nhóm Go, 2022, nói về thiết kế của chính họ. Bài không đo số vụ tấn công đã chặn được.

## Bối cảnh
Mỗi dependency là một quan hệ tin cậy. Khi tài khoản của một tác giả bị chiếm, câu hỏi là bản độc hại đi tới máy người dùng nhanh tới đâu, và ai kịp thấy.

## Năm lựa chọn
- **Build không tự đổi version.** `go.mod` quyết định mọi version. File thiếu thì build lỗi, không tự sửa; mọi thay đổi đi qua code review.
- **Lấy version thấp nhất đủ dùng.** Khi thêm một thư viện, dependency của nó được lấy theo version nó khai, không phải bản mới nhất. Bản độc hại vừa đăng vì thế không tự lan.
- **Nội dung một version không đổi.** `go.sum` giữ hash. Checksum Database là một danh sách chỉ ghi thêm, kiểm chứng được bằng mật mã, nên cả thế giới thấy cùng một nội dung cho cùng một version.
- **Không có tài khoản registry.** Module lấy thẳng từ version control; mirror chỉ là proxy. Bớt được một tài khoản để chiếm.
- **Tải và build không chạy code của dependency.** Không có hook kiểu `postinstall`.

## Vì sao
Mỗi lựa chọn kéo dài khoảng cách giữa lúc bản độc hại ra đời và lúc nó chạy trên máy bạn. Checksum Database còn chặn việc chỉ đưa bản độc hại cho một nạn nhân, kể cả khi hạ tầng do Google vận hành bị chiếm.

## Cái giá
- Thiếu `postinstall` chỉ làm kẻ tấn công chậm lại. Code vẫn chạy khi test hoặc khi binary được bật, và trong một build không có ranh giới bảo mật giữa các package.
- Nhóm Go coi cây dependency nhỏ là cách giảm rủi ro mạnh nhất.

## Bài học cho SWE
- Khi CI cài dependency thì bắt nó lỗi nếu lockfile thiếu hoặc lệch (vì tự sửa là cách bản mới lọt vào mà không ai duyệt).
- Khi định thêm một thư viện thì xem cả cây dependency của nó (vì mỗi nhánh là thêm người phải tin).

## Liên quan
- [[supply-chain-va-lo-hong]] · [[ci-va-build-quy-mo-lon]]
- [[meta-2016-yarn]] (lockfile và checksum ở phía JavaScript)
