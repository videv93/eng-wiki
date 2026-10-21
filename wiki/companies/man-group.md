---
type: "company"
name: "Man Group"
years: "2025–2026"
sources: 2
---
# Man Group

## Mạch tiến hoá
Quỹ đầu tư giao dịch hệ thống hơn 35 năm; Python là nền tảng phát triển chính, đội Python Platform phục vụ hàng trăm người dùng mỗi ngày. Năm 2025 đội này profile pip và gửi loạt PR upstream làm `pip install` nhanh gấp đôi và download nhanh gấp 7 [[mangroup-2025-pip-install-nhanh-gap-doi]]; năm 2026 tiếp tục xuống CPython, đưa zlib-ng vào Python 3.14 và sửa mức nén mặc định của `gzip` tồn tại từ 1997 [[mangroup-2026-faster-python-3-14]].

## Timeline
Năm = năm sự kiện theo bài (có thể sớm hơn năm đăng bài).

| Năm | Giai đoạn | Thay đổi | Nguồn |
|---|---|---|---|
| 2025 | 3. Quy mô lớn | Profile pip: lỗi bậc hai khi in tóm tắt, tạo thư mục từng file, chunk tải 10 KB, thanh tiến trình 30% thời gian, cache requirement nhỏ; install ×2, download ×7, CPU /3. | [[mangroup-2025-pip-install-nhanh-gap-doi]] |
| 2025 | 4. Điều chỉnh | Python 3.14 (Windows, cuối 2025) chuyển zlib → zlib-ng: giải nén khoảng ×2, nén khoảng ×3, CRC ×10–100; sửa mức nén mặc định 9 của gzip/tarfile cho 3.15 (bài 5/2026). | [[mangroup-2026-faster-python-3-14]] |

## Concept liên quan
- [[chi-phi-ha-tang]]
- [[ci-va-build-quy-mo-lon]]
- [[doi-ngon-ngu-va-runtime]]
