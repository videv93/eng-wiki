---
type: "source"
company: "Meta"
year: 2026
year_note: "Ngày đăng 2026-04-16 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 81, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "5. Bảo mật & quyền riêng tư"
url: "https://engineering.fb.com/2026/04/16/security/post-quantum-cryptography-migration-at-meta-framework-lessons-and-takeaways/"
tags: "Post-quantum cryptography, PQC Migration Levels, ML-KEM, ML-DSA, Hybrid, Crypto inventory, Store now decrypt later, Guardrails"
concepts: ["bao-mat-ha-tang-va-secret", "quan-ly-fleet-va-migrate-code"]
fulltext: true
---
# Migrate sang post-quantum cryptography: framework và bài học (Meta, 2026)

**[[meta]] · 2026 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2026/04/16/security/post-quantum-cryptography-migration-at-meta-framework-lessons-and-takeaways/)

> Theo Meta, 2026. Bài là framework và khuyến nghị, không có số đo triển khai.

## Bối cảnh
Quantum computer về lâu dài sẽ phá public-key cryptography hiện nay; theo bài, chuyên gia ước tính 10–15 năm, nhưng kẻ tấn công có thể thu dữ liệu mã hoá từ bây giờ để giải sau ("store now, decrypt later", SNDL). NIST và NCSC nêu mốc khoảng 2030 để ưu tiên bảo vệ hệ thống quan trọng. Meta đã bắt đầu triển khai post-quantum encryption cho một phần đáng kể traffic nội bộ (2026) và chia sẻ khung làm việc của mình.

## Thay đổi chính
Meta đề xuất thang PQC Migration Levels đo bằng thời gian phản ứng với một sự kiện quantum: PQ-Unaware, PQ-Aware (đã đánh giá, chưa thiết kế), PQ-Ready (đã có giải pháp nhưng chưa bật vì chi phí hay ưu tiên), PQ-Hardened (đã dùng mọi bảo vệ có trong tài liệu nhưng còn thiếu primitive, ví dụ OPRF post-quantum hiệu quả), PQ-Enabled (mục tiêu cuối). Chiến lược gồm sáu bước, có thể chồng nhau:
1. Prioritization: ưu tiên cao cho ứng dụng dùng public-key encryption và key exchange dễ bị SNDL (tấn công offline từ bây giờ); trung bình cho chữ ký số (chỉ tấn công được khi có quantum computer), tách theo khả năng vá; thấp cho symmetric cryptography tham số yếu (Grover).
2. Crypto inventory: Crypto Visibility service tự map primitive đang dùng trong production, bổ sung developer reporting cho ca monitoring không bắt được.
3. Dependency ngoài: chuẩn được cộng đồng kiểm chứng, hỗ trợ phần cứng (HSM, CPU), implementation production (LibOQS, Meta sửa bug cho library này).
4. Chọn thuật toán theo chuẩn NIST: ML-KEM768 cho key exchange (ngoại lệ ML-KEM512 nếu performance không chịu nổi), ML-DSA65 cho chữ ký (ngoại lệ ML-DSA44); HQC dự phòng vì dựa trên toán khác lattice.
5. Guardrail: cập nhật guideline, cảnh báo khi tạo key dễ bị quantum phá, chặn API bị ảnh hưởng (RSA, ECDH) ở build system trung tâm như Buck.
6. Tích hợp: ưu tiên hybrid (lớp PQC xếp trên thuật toán cổ điển).

## Vì sao
Hybrid buộc kẻ tấn công phải phá cả hai lớp; replacement tiết kiệm bandwidth và độ phức tạp nhưng dựa hoàn toàn vào chuẩn còn non, và việc SIKE (ứng viên vòng cuối của NIST) bị phá cho thấy cần thuật toán đã qua thời gian kiểm chứng. Không đi lệch khỏi khuyến nghị của các tổ chức chuẩn vì lĩnh vực còn mới.

## Cái giá
Phần lớn sản phẩm Meta dựa vào TLS, mà chuẩn cho các lớp cao hơn (X.509, PKI post-quantum) chưa xong; do đó một số use case chỉ đạt Ready hoặc Hardened.

## Bài học cho SWE
- Khi bắt đầu migrate crypto thì lập inventory bằng monitoring cộng reporting (vì không thể thay thứ chưa biết nằm ở đâu).
- Khi chuẩn mới còn non thì chạy hybrid với thuật toán đã kiểm chứng (vì kẻ tấn công phải phá cả hai lớp).

## Liên quan
- [[bao-mat-ha-tang-va-secret]] · [[quan-ly-fleet-va-migrate-code]]
- [[meta-2024-post-quantum-readiness-tls-pqr-meta]] · [[meta-2024-how-meta-built-large-scale-cryptographic]]
