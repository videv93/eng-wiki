---
type: "source"
company: "Meta"
year: 2024
year_note: "Ngày đăng 2024-05-22 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 79, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "5. Bảo mật & quyền riêng tư"
url: "https://engineering.fb.com/2024/05/22/security/post-quantum-readiness-tls-pqr-meta/"
tags: "Post-quantum, Kyber, X25519, Hybrid key exchange, TLS, Fizz, liboqs, Store now decrypt later, TCP Fast Open"
concepts: ["ma-hoa-dau-cuoi-va-quyen-rieng-tu", "bao-mat-ha-tang-va-secret"]
fulltext: true
---
# Post-quantum readiness cho TLS ở Meta (2024)

**[[meta]] · 2024 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2024/05/22/security/post-quantum-readiness-tls-pqr-meta/)

> Theo Meta, 2024. Bài viết khi NIST chưa công bố chuẩn PQC; số CPU là từ đợt rollout đầu.

## Bối cảnh
Quantum computer đủ lớn sẽ phá RSA, DH và ECC bằng thuật toán Shor. Mối đe doạ trước mắt là "store now, decrypt later" (SNDL): kẻ tấn công ghi lại traffic mã hoá hôm nay để giải mã sau. Meta lập workgroup chuyển sang post-quantum cryptography (PQC) và chọn ưu tiên đầu tiên là thành phần dễ bị SNDL mà Meta kiểm soát cả hai đầu, tức traffic nội bộ giữa các service (2024).

## Thay đổi chính
1. Dùng hybrid key exchange trong TLS, ghép thuật toán cổ điển với PQC, vì PQC còn mới, chưa được thử lâu ngoài thực tế.
2. Chọn X25519 cộng Kyber (KEM duy nhất NIST chọn cho tới lúc đó), mặc định Kyber768, dùng Kyber512 ở chỗ Kyber768 làm performance quá tệ.
3. Mở rộng Fizz (thư viện TLS của Meta) để hỗ trợ hybrid key exchange, dùng liboqs cho Kyber.
4. Rollout theo quyết định của client, từ traffic giữa các data center rồi vào trong data center; hiện phần lớn traffic nội bộ giữa service đã dùng hybrid.

## Ba vấn đề gặp khi rollout
- **Packet lớn:** public key share của Kyber768 là 1184 byte, gần MSS 1440 byte. Khi resume, PSK 200–300 byte cộng các field khác khiến ClientHello vượt một packet; TCP Fast Open không còn đưa cả ClientHello theo SYN nên client phải chờ TCP handshake xong. Meta chọn Kyber512 (public key 800 byte) cho các luồng này, và nói MTU lớn hơn hoặc QUIC sẽ giải về sau.
- **Race condition trong liboqs:** sau rollout, một team gặp segfault ngắt quãng do `Keccak_Dispatch` đặt `Keccak_Initialize_ptr` trước khi gán xong các function pointer khác, nên thread khác gọi vào địa chỉ 0. Meta sửa bằng `pthread_once`, đã merge upstream; bài cho rằng Meta gặp đầu tiên nhờ quy mô.
- **Handshake thrash khi resume giữa domain:** Fizz làm Ephemeral DH khi resume và client chỉ gửi keyshare của named group đã thương lượng trước đó, nên resume từ server cổ điển sang server hybrid (hoặc ngược lại) bị thương lượng lại. Meta tách mỗi service thành hai TLS session scope (cổ điển và hybrid), đổi lấy thêm session ticket vài trăm byte.

## Chi phí và kết quả
X25519_kyber768 làm tăng khoảng 40% CPU cycle ở rollout đầu; bài nói Kyber768 đứng riêng nhanh hơn X25519, phần tăng đến từ chạy cả hai.

## Cái giá
Traffic công khai ra internet chưa chuyển vì phụ thuộc browser và thư viện crypto, cộng thêm payload lớn.

## Bài học cho SWE
- Khi chuyển sang thuật toán mật mã mới thì chạy hybrid với thuật toán đã kiểm chứng và bắt đầu ở traffic nội bộ do mình kiểm soát hai đầu (vì giảm rủi ro interoperability và lỗ hổng của thuật toán chưa thử lâu).
- Khi key share lớn làm handshake vượt một packet thì đo trên đường resume trước (vì TCP Fast Open mất tác dụng ngay ở đó), rồi chọn tham số nhỏ hơn.

## Liên quan
- [[ma-hoa-dau-cuoi-va-quyen-rieng-tu]] · [[bao-mat-ha-tang-va-secret]]
- [[meta-2018-fizz-tls13]] · [[meta-2019-service-encryption]] · [[meta-2019-delegated-credentials]]
