---
type: "source"
company: "Meta"
year: 2025
year_note: "Ngày đăng 2025-12-15 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 81, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "5. Bảo mật & quyền riêng tư"
url: "https://engineering.fb.com/2025/12/15/android/how-ai-transforming-secure-by-default-mobile-frameworks-adoption/"
tags: "Secure-by-default, SecureLinkLauncher, Android intent, Llama, Code migration, AutoPatchBench"
concepts: ["bao-mat-ha-tang-va-secret", "quan-ly-fleet-va-migrate-code"]
fulltext: true
---
# Secure-by-default framework trên mobile và migrate bằng AI (Meta, 2025)

**[[meta]] · 2025 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2025/12/15/android/how-ai-transforming-secure-by-default-mobile-frameworks-adoption/)

> Theo Meta, 2025. Bài không nêu tỉ lệ patch được chấp nhận.

## Bối cảnh
Một số hàm của OS hoặc bên thứ ba dễ bị dùng sai gây lỗ hổng. Meta bọc hoặc thay chúng bằng secure-by-default framework để security thành mặc định mà không làm chậm developer. Theo bài, Meta có khoảng 15 framework cho Android và iOS qua hơn 10 năm. Framework khó dùng hoặc tốn CPU, RAM thì developer tìm cách né, mất tác dụng.

## Thay đổi chính
Ba nguyên tắc thiết kế rút từ kinh nghiệm đó:
1. API của framework giống API gốc, để giảm gánh nặng nhận thức và cho phép chuyển code tự động.
2. Framework chỉ xây trên API public và ổn định; API không public đổi liên tục, gây fire drill hoặc ngõ cụt khi OS lên bản mới.
3. Phủ nhiều user của app thay vì nhiều use case bảo mật; nhiều library nhỏ dễ build, deploy và giải thích hơn một framework cho mọi thứ.

Ví dụ SecureLinkLauncher (SLL) chống intent hijacking trên Android: bọc `startActivity()` và các hàm liên quan, kiểm scope trước khi gọi API gốc. Intent không chỉ định package có thể bị app độc hại khai báo intent-filter nhận mất; SLL ép intent đi đúng scope. Vì hệ Meta có nhiều app (Facebook, Instagram, Messenger, WhatsApp), SLL có bốn scope: family, same-key (cùng khoá ký), internal, third-party.

## Vì sao
Khó nhất khi áp vào codebase lớn là chọn đúng scope, vì thông tin đó không có sẵn tại call site; phân tích dataflow xác định thì tốn công và có đánh đổi precision-scalability. Meta dùng GenAI đoán scope từ tên biến và comment quanh call site; không cần luôn đúng, chỉ cần đủ tốt để code owner one-click chấp nhận patch. Pipeline:
1. Lấy call site, trích 10–20 dòng quanh nó vào prompt giống onboarding guide.
2. Llama (llama4-maverick) trả đoạn code đã migrate, kèm action tuỳ chọn như thêm import.
3. Validate lint, compile cùng test của file đích, format; chạy có và không có thay đổi AI, chỉ báo phần chênh.
4. Lỗi thì đưa error message vào prompt, retry tối đa năm lần; thành công thì gửi patch cho người duyệt.

## Cái giá
AI vẫn chọn sai scope hoặc sai syntax; vòng feedback tự xử lý lỗi dễ và người duyệt xử lý phần còn lại.

## Bài học cho SWE
- Khi thiết kế framework bảo mật thì giữ API giống API gốc (vì cả adoption bởi developer lẫn migrate tự động đều dựa vào đó).
- Khi migrate cần ngữ cảnh mà phân tích tĩnh khó suy ra thì dùng LLM đề xuất, người duyệt, và validate bằng lint/compile (vì chỉ cần patch đúng đủ nhiều để duyệt nhanh).

## Liên quan
- [[bao-mat-ha-tang-va-secret]] · [[quan-ly-fleet-va-migrate-code]]
- [[meta-2023-short-lived-certificates]]
