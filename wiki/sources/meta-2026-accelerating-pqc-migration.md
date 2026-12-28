---
type: "source"
company: "Meta"
year: 2026
year_note: "Ngày đăng 2026-12-21 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 82, bài mới sau khi dựng queue)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "5. Bảo mật & quyền riêng tư"
url: "https://engineering.fb.com/2026/12/21/security/accelerating-metas-migration-to-post-quantum-cryptography/"
tags: "Post-quantum cryptography, Hybrid, Crypto agility, ML-KEM, ML-DSA, Key rotation, Guardrails"
concepts: ["bao-mat-ha-tang-va-secret", "quan-ly-fleet-va-migrate-code"]
fulltext: true
---
# Tăng tốc migrate sang post-quantum cryptography (Meta, 2026)

**[[meta]] · 2026 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2026/12/21/security/accelerating-metas-migration-to-post-quantum-cryptography/)

> Theo Meta, 2026. Bài nêu hướng đi và công cụ, không có số đo.

## Bối cảnh
Theo Meta, AI-assisted cryptanalysis gần đây làm giảm security margin ước tính của các chuẩn đang dùng, chưa phá được chúng. Meta đặt mốc hoàn tất mitigation đã lên kế hoạch vào cuối 2027, ưu tiên hệ thống trọng yếu trước.

## Thay đổi chính
- Authentication (certificate, credential, chữ ký software) được kéo lên làm song song với encryption.
- PQC inventory quét codebase hằng ngày, tạo task cho team sở hữu khi có RSA hay elliptic-curve mới.
- Key asymmetric mới trong key store nội bộ mặc định là hybrid.
- Đổi thuật toán đi theo workflow key rotation, thử trên một số caller trước.
- Coding agent có hướng dẫn PQC, code review gắn cờ crypto chỉ dùng thuật toán cổ điển.
- Hệ chưa đổi được (browser, hardware module, partner) chuyển tạm từ P-256 lên P-384.

## Vì sao
Trước đây encryption đi trước vì traffic bị thu hôm nay có thể bị giải sau (SNDL). Nhưng kết nối hybrid vẫn có thể dựa vào certificate cổ điển, nên danh tính đầu kia chưa được bảo vệ. Trust anchor nằm trong thiết bị sống lâu lại khó thay hơn library của service. Hybrid giữ an toàn khi còn một thành phần đứng vững; crypto agility cho phép thay thành phần yếu mà không build lại ứng dụng.

## Cái giá
P-384 chỉ làm tấn công cổ điển tốn compute hơn, không phải giải pháp dài hạn.

## Bài học cho SWE
- Khi mã hoá đã có lộ trình thì lên lịch cả chữ ký và trust anchor (vì bảo vệ key exchange không bảo vệ danh tính).
- Khi tin cậy vào một thuật toán có thể đổi nhanh thì gắn việc đổi vào key rotation (vì khỏi phải làm rollout riêng).

## Liên quan
- [[bao-mat-ha-tang-va-secret]] · [[quan-ly-fleet-va-migrate-code]]
- [[meta-2026-post-quantum-cryptography-migration-at-meta-framework-lesson]] · [[meta-2024-how-meta-built-large-scale-cryptographic]]
