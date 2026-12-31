---
type: "source"
company: "Meta"
year: 2015
year_note: "Ngày đăng 2015-05-04 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 60)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.fb.com/2015/05/04/core-infra/under-the-hood-facebook-s-cold-storage-system/"
tags: "Cold storage, Erasure coding, Reed-Solomon, Bit rot, Anti-entropy scan, Rebalancer, Open Vault, Power"
concepts: ["chi-phi-ha-tang", "failover-va-replica", "object-storage-va-file-system"]
fulltext: true
---
# Under the hood: Facebook's cold storage system (2015)

**[[meta]] · 2015 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2015/05/04/core-infra/under-the-hood-facebook-s-cold-storage-system/)

> Số liệu là "theo Facebook", năm 2015.

## Bối cảnh
- Mỗi ngày có 2 tỉ ảnh được chia sẻ. Ảnh cũ ít người xem có thể giảm replication factor, nhưng chỉ khi có thêm một bản rất bền ở nơi khác. Thay vì dùng tape, Facebook làm lại cả tòa data center, phần cứng và phần mềm cho cold storage.

## Thay đổi chính
- **Tòa nhà:** điện chưa tới 1/6 data center thường, bỏ UPS và máy phát vì không phục vụ dữ liệu live.
- **Phần cứng:** mỗi khay chỉ một ổ được cấp điện cùng lúc, ép bằng firmware để bug phần mềm không bật hết ổ. Rack 2 PB chạy với khoảng 1/4 điện của storage server thường (rack nặng hơn 1.100 kg, bánh xe bị nghiền).
- **Erasure coding** Reed-Solomon thay nhiều bản sao: ví dụ 10 khối dữ liệu + 4 khối parity, tốn 1,4 GB cho 1 GB. Có service re-encode để đổi tham số khi loại ổ thay đổi.
- **Chống bit rot:** checksum đặt cạnh dữ liệu, quét toàn bộ ổ khoảng 30 ngày một lần; tách việc phát hiện khỏi việc dựng lại, nên dựng lại phân tán từ vài giờ xuống vài phút.
- **Lớn hơn thì tốt hơn:** thêm capacity thì rebalancer dời dữ liệu cũ sang phần cứng mới, nên migration có sẵn từ đầu. Dữ liệu tự mô tả để khôi phục được cả khi metadata service mất.
- Sau khi chạy production: file system không chịu được mount/unmount liên tục, nên chuyển hết sang raw disk.

## Vì sao
- Tách nội dung ít truy cập khỏi nội dung nóng để tiết kiệm điện và dung lượng, đổi latency lấy hiệu quả.

## Bài học cho SWE
- Ràng buộc nguy hiểm (bật mọi ổ, cháy cầu chì) nên được ép ở tầng thấp nhất.

## Liên quan
- [[object-storage-va-file-system]]
- [[chi-phi-ha-tang]] · [[failover-va-replica]]
- [[meta-2009-haystack-luu-tru-anh]] · [[meta-2014-data-warehouse-300-pb]]
