---
type: "source"
company: "Rubrik"
year: 2026
year_note: "Tháng 6/2026 (trong URL; không lấy được ngày trên trang)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://www.rubrik.com/blog/architecture/26/6/when-a-cpu-instruction-lies-debugging-silent-data-corruption-in-the-cloud"
tags: "Silent data corruption, AES-GCM, PCLMULQDQ, Assertion, Kubernetes"
concepts: ["hardware-failure-va-data-corruption", "bao-mat-ha-tang-va-secret"]
fulltext: true
---
# Dữ liệu không giải mã được vì một lệnh CPU tính sai (Rubrik, 2026)

**[[rubrik]] · 2026 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://www.rubrik.com/blog/architecture/26/6/when-a-cpu-instruction-lies-debugging-silent-data-corruption-in-the-cloud)

> Theo Rubrik, 2026. Azure không xác định được root cause.

## Bối cảnh
Từ khoảng tháng 4/2024, storage engine của Rubrik thỉnh thoảng không giải mã được dữ liệu vừa ghi, luôn cùng một lỗi xác thực của AES-GCM. Hai đường code độc lập đều bị, và chỉ ở vài môi trường.

Đọc lại code, chạy race detector và fuzz test tìm ra vài bug thật, nhưng không bug nào giải thích được.

## Bước ngoặt: assertion trong production
Rubrik thêm hai phép kiểm ngay trên hot path:
1. Mã hoá xong thì giải mã lại liền.
2. Ghi xuống storage, đọc lên, giải mã lần nữa.

Hai tháng sau cả hai cùng báo lỗi. Hỏng ngay ở bước 1 nghĩa là storage vô can: chính phép mã hoá ra kết quả sai.

## Từ node tới một lệnh CPU
- Ghép log với tên máy: trong mỗi đợt, mọi lỗi đến từ **cùng một node** Kubernetes.
- Hai lần đầu, node bị cloud thu hồi trước khi kịp xem. Lần sau họ cordon ngay.
- Tắt tăng tốc phần cứng thì hết lỗi; đổi sang Python với OpenSSL vẫn lỗi. Vậy không phải do library.
- Một chương trình C gọi thẳng lệnh `PCLMULQDQ` cho thấy kết quả sai đúng **một bit**, sau khoảng 20 triệu lần chạy.

Máy khác cùng model CPU không bị.

## Vì sao không ai thấy sớm hơn
Lệnh này chỉ dùng cho vài việc như tính authentication tag. Máy không crash, và các bài stress test thông thường không chạy tới nó. Nếu không có tag thì dữ liệu hỏng sẽ đi qua im lặng.

## Cứu dữ liệu
Phần mã hoá vẫn đúng, chỉ tag sai. Rubrik giải mã bỏ qua tag, rồi kiểm lại bằng hash SHA-256 lưu riêng. Không có hash độc lập thì cách này là lỗ hổng bảo mật.

## Cái giá
Hơn một năm điều tra. Assertion cũng thêm một lần giải mã và một lần đọc cho mỗi khoá được ghi; Rubrik coi là rẻ.

## Bài học cho SWE
- Khi không tái hiện được lỗi thì đặt assertion chia đôi đường đi trong production (vì nó loại được nửa hệ thống trong một lần xảy ra).
- Khi ghi lỗi hiếm thì luôn kèm tên máy vật lý (vì lỗi phần cứng chỉ lộ ra khi nhóm theo máy).

## Liên quan
- [[hardware-failure-va-data-corruption]] · [[bao-mat-ha-tang-va-secret]]
- [[meta-2021-silent-data-corruption]] · [[meta-2022-silent-errors]] (tìm máy lỗi trên cả fleet)
