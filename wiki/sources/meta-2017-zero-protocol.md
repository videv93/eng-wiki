---
type: "source"
company: "Meta"
year: 2017
year_note: "Ngày đăng 2017-01-27 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 75, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.fb.com/2017/01/27/android/building-zero-protocol-for-fast-secure-mobile-connections/"
tags: "Zero protocol, 0-RTT, QUIC crypto, TLS 1.2, TLS 1.3, TCP, Mobile Proxygen, Server config, Replay attack, Diversification nonce, Clock skew, Retry safety, Idempotency, Replay cache, Bloom filter, MSG_PEEK"
concepts: ["batching-va-round-trip", "bao-mat-ha-tang-va-secret", "transport-protocol"]
fulltext: true
---
# Building Zero protocol for fast, secure mobile connections (2017)

**[[meta]] · 2017 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2017/01/27/android/building-zero-protocol-for-fast-secure-mobile-connections/)

> Theo Facebook, 2017. Bài sau: TLS 1.3 với Fizz thay Zero protocol [[meta-2018-fizz-tls13]]; QUIC trên app [[meta-2020-quic]].

## Bối cảnh
- Mobile app của Facebook dùng Mobile Proxygen, một HTTP client C++14 cross-platform xây trên thư viện [[meta-2014-proxygen]], nên server và client chung code. TLS 1.2 chạy bằng Folly và OpenSSL.
- Nhờ terminate TLS ở edge, session resumption, TLS false start và vài kỹ thuật khác, phần lớn connection chỉ thêm 1-RTT. Dù vậy, số liệu khoảng một năm trước bài cho thấy ở Ấn Độ, dựng TLS connection mất 600ms (p75).
- TLS 1.3 lúc đó còn non, chưa có 0-RTT. QUIC có 0-RTT nhưng chạy trên UDP, còn TCP gắn sâu vào hạ tầng và Facebook muốn thử từng bước thay vì đại tu một lần. Vì vậy Facebook viết Zero protocol: crypto của QUIC chạy trên TCP.

## Thay đổi chính
**Sửa crypto của QUIC:**
1. **Thêm nonce để vá lỗi key reuse.** Trong QUIC gốc, key và nonce mã hoá Server Hello (SHLO) lấy hoàn toàn từ Client Hello (CHLO). Attacker replay CHLO thì server mã hoá các SHLO khác nhau bằng cùng key và nonce, phá tính an toàn của AEAD. Zero gửi thêm một nonce plaintext và mã hoá SHLO bằng key mới; Facebook báo cho Google, QUIC thêm "diversification nonce".
2. **Xoay server config (SCFG) in-band.** Server giữ ba config (trước, hiện tại, kế tiếp). Client dùng config cũ thì vẫn hoàn tất connection, rồi nhận SCFG mới trong SHLO đã mã hoá. Trong QUIC, client phải bị reject mới lấy được config mới, và data 0-RTT đã gửi phải bỏ đi gửi lại. Khi buộc phải reject, server Zero gửi kèm một nonce để client gửi ngay data 1-RTT.
3. **Giới hạn thời gian sống của data 0-RTT.** Client gửi thời điểm bắt đầu connection, data quá hạn bị từ chối. Hạ ngưỡng thì nhiều client có clock skew lớn bị từ chối nhầm; server gửi giá trị chỉnh clock skew sau mỗi lần connect thành công, và vì độ dao động của skew không lớn nên giữ được ngưỡng chặt.
4. **Chạy trên TCP:** bỏ sequence number tường minh, thêm field độ dài cho packet.

**Deploy trên Mobile Proxygen và load balancer:**
- **Chung port 443 với TLS:** server dùng `MSG_PEEK` đọc vài byte đầu để chọn TLS hay Zero.
- **Giữ API `connect()`/`write()`, thêm `enableZeroRTT()`:** `connect()` trả về ngay để client bắt đầu ghi data 0-RTT. Phương án `connectWithData()` bị loại vì bắt HTTP lo một phần logic connection, và không stream được: RTT dao động lớn nên khó biết phải buffer bao nhiêu data trước khi gọi.
- **App tự đánh dấu request được đi 0-RTT** bằng `setRequestIdempotency(RETRY_SAFE)`, vì chỉ code của app biết. Request idempotent cũng có thể không an toàn: replay một GET số dư ngân hàng rồi nhìn độ dài response là thấy số dư đổi. Browser thì dự định gửi mọi data qua 0-RTT.
- **Request scheduler riêng cho retry-safe:** request không retry-safe bị giữ trong queue tới khi transport xong 1-RTT, rồi được thả ra.

## Vì sao
- Data 0-RTT có thể bị replay vô hạn (một POST replay có thể chạy hai lần), nên Zero chặn nhiều lớp: thời gian sống ngắn, chỉ gửi request app đánh dấu, và thử replay cache dùng bloom filter (đổi lấy tỉ lệ false positive nhỏ, chưa bật hẳn).
- Zero trả connection cho stack sau một TCP round-trip, TLS sau hai. Stack mở nhiều connection lúc dựng, nên round-trip chờ thêm của TLS giống retry thêm, và error rate của TLS thấp hơn chút. Facebook thêm retry khi request lỗi trước lúc nhận response để cân lại.
- Kết quả: thời gian dựng connection giảm 41% ở p75 và tổng thời gian request giảm 2% so với TLS 1.2; cold start của app giảm rõ vì request lúc khởi động không dùng lại được connection. Phần lớn traffic từ app Android và iOS chạy Zero.
- Cái giá: chọn API streaming thì độ phức tạp dồn vào phần hiện thực Zero, nơi phải tự quản các state của 0-RTT.

## Bài học cho SWE
- Khi thêm 0-RTT vào network stack sẵn có thì giữ API connect/write và cho stream data sớm (vì `connectWithData()` buộc HTTP lo logic connection và phải đoán trước lượng data cần buffer).
- Khi gửi request qua 0-RTT thì để code app đánh dấu request retry-safe và giữ request còn lại tới khi xong 1-RTT (vì data 0-RTT có thể bị replay, kể cả GET idempotent cũng lộ thông tin).

## Liên quan
- [[transport-protocol]]
- [[batching-va-round-trip]] · [[bao-mat-ha-tang-va-secret]]
- [[meta-2018-fizz-tls13]] · [[meta-2020-quic]] · [[meta-2014-proxygen]]
- Đóng góp cho TLS 1.3: ticket lifetime lấy ý từ Zero; Facebook đề xuất stream early data tại TRON 2.
