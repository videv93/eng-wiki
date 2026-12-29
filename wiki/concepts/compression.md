---
type: concept
name: Compression
sources: [linkedin-2015-sdch, uber-2016-nen-json-schemaless, meta-2016-zstandard, meta-2018-zstandard-5-ways, dropbox-2020-broccoli, gocardless-2020-nen-pubsub, meta-2021-superpack, discord-2024-giam-websocket-40, indeed-2018-mph-key-value-bat-bien, doordash-2020-feature-store-redis]
---
# Compression

## Bài toán
Nén là đổi CPU lấy byte. Đáng hay không tuỳ chỗ byte đắt vì điều gì: tiền lưu trữ, tiền truyền, thời gian của người dùng, hay I/O. Câu trả lời khác nhau ngay trong một công ty, và đổi theo thuật toán mới. Phần khó thường không phải tỉ lệ nén mà là state chung, phiên bản và điều gì xảy ra khi giải nén hỏng.

## Diễn tiến theo thời gian
- **2015 · LinkedIn:** từ điển chung cho HTTP (SDCH) giảm thêm 24% so với gzip, nhưng sinh từ điển mất 7 giờ. [[linkedin-2015-sdch]]
- **2016 · Uber:** thử 10 cách mã hoá với ba thuật toán, chọn MessagePack và zlib cho kho không có schema. [[uber-2016-nen-json-schemaless]]
- **2016 · Facebook:** Zstandard thiết kế lại nén đa dụng cho CPU và bộ nhớ hiện tại. [[meta-2016-zstandard]]
- **2018 · Facebook:** thay zlib bằng zstd ở nhiều hệ; dictionary được quản lý bởi một nền tảng chung. [[meta-2018-zstandard-5-ways]]
- **2018 · Indeed:** thay key bằng minimal perfect hash (khoảng 2,2 bit mỗi key) và mảng offset bằng bitmap; lợi nhất khi value nhỏ. [[indeed-2018-mph-key-value-bat-bien]]
- **2020 · Dropbox:** Brotli sửa để nén song song trước khi sync; hạ mức nén khi CPU thành bottleneck. [[dropbox-2020-broccoli]]
- **2020 · GoCardless:** nén tin Pub/Sub còn 12%, vì dịch vụ tính tiền theo byte. [[gocardless-2020-nen-pubsub]]
- **2020 · DoorDash:** nén Snappy cho danh sách số nguyên, không nén embedding vì nén không nhỏ đi. [[doordash-2020-feature-store-redis]]
- **2021 · Facebook:** Superpack hiểu cấu trúc của code nên nén app hơn Zip trên 20%. [[meta-2021-superpack]]
- **2024 · Discord:** zstd chỉ thắng zlib khi nén streaming; thử dictionary rồi bỏ. [[discord-2024-giam-websocket-40]]

## Các lựa chọn và đánh đổi
| Cách | Hợp khi | Cái giá | Nguồn |
|---|---|---|---|
| Nén từng tin | Tin đủ lớn, lặp nhiều như log JSON | Tin nhỏ nén kém | [[gocardless-2020-nen-pubsub]] |
| Nén streaming | Nhiều tin nhỏ trên một connection | Giữ ngữ cảnh trong RAM cho mỗi connection | [[discord-2024-giam-websocket-40]] |
| Dictionary chung | Payload nhỏ, giống nhau | Phân phối và đánh phiên bản từ điển | [[linkedin-2015-sdch]] [[meta-2018-zstandard-5-ways]] |
| Mã hoá nhị phân có schema | Muốn nhỏ nhất | Phải bắt buộc schema ở mọi nơi ghi | [[uber-2016-nen-json-schemaless]] |
| Nén hiểu cấu trúc | Một loại dữ liệu rất lớn | Tự viết và nuôi compressor | [[meta-2021-superpack]] |

## Quy tắc rút ra
1. **Đo trên dữ liệu và code của mình.** Cùng định dạng, library chênh nhau hàng chục lần. [[uber-2016-nen-json-schemaless]]
2. **Mức nén theo chỗ nghẽn.** Link nhanh thì hạ mức, lưu lâu dài thì tăng. [[dropbox-2020-broccoli]]
3. **Hash dữ liệu trước khi nén, và kiểm lại sau khi giải nén.** [[dropbox-2020-broccoli]]
4. **Luôn có đường trả về bản không nén,** tắt được từ server. [[dropbox-2020-broccoli]] [[linkedin-2015-sdch]]
5. **Dictionary là state phân tán.** Chỉ đáng khi có nơi lo train, phân phối và phiên bản. [[meta-2018-zstandard-5-ways]] [[discord-2024-giam-websocket-40]]

## Câu hỏi mở
- Dictionary: Facebook dùng cho hàng trăm trường hợp, Discord thử rồi bỏ. Chưa rõ ranh giới nằm ở cỡ payload hay ở nền tảng quản lý.
- Chưa có nguồn nêu CPU tốn thêm so với tiền tiết kiệm được.
- Liên hệ: [[chi-phi-ha-tang]], [[tach-compute-va-storage]], [[realtime-va-fan-out]].
- Liên hệ: [[storage-engine]] (nén và space amplification).
