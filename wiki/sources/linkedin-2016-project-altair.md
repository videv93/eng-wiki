---
type: "source"
company: "LinkedIn"
year: 2016
year_note: "Ngày đăng 2016-03-21 (trên trang)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "4. Hạ tầng & vận hành"
url: "https://www.linkedin.com/blog/engineering/data-management/project-altair-the-evolution-of-linkedins-data-center-network"
tags: "Data center, Clos, BGP, ECMP, Anycast"
concepts: ["dns-va-network", "do-tin-cay-va-multi-region"]
fulltext: true
---
# Network data center từ toàn switch nhỏ giống nhau (LinkedIn, 2016)

**[[linkedin]] · 2016 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://www.linkedin.com/blog/engineering/data-management/project-altair-the-evolution-of-linkedins-data-center-network)

> Theo LinkedIn, 2016. Nhiều con số là yêu cầu thiết kế, chưa phải số đo.

## Bối cảnh
Hạ tầng LinkedIn tăng 34% mỗi năm. Network cũ dựng quanh vài switch chassis rất lớn; muốn thêm capacity phải thay cả thiết bị.

## Thay đổi chính
Altair thay chassis bằng nhiều switch nhỏ một chip (3,2 Tbps), cùng một mẫu ở cả ba tầng. Mục tiêu là 100.000–200.000 server mà không phải thêm tầng.

- **Bốn fabric chạy song song**, gọi theo màu. Một flow đã vào màu nào thì đi hết đường ở màu đó, nên không bao giờ qua quá năm switch.
- **BGP** chạy trên mọi switch, với phần mềm Falco tự viết.
- **Không có load balancer.** Server tự quảng bá địa chỉ anycast bằng BGP.
- **Mỗi tủ chỉ có một switch**, không có cái dự phòng.

## Vì sao
Chassis là nhiều chip chung một phần mềm điều khiển: nâng cấp lâu, khởi động chậm và khó đoán thứ tự. Switch một chip thì đơn giản và dễ tìm lỗi hơn.

LinkedIn bỏ được nhiều thứ vì tự viết ứng dụng. Họ không cần VM, overlay hay tunnel. Khả năng chịu hỏng cũng chuyển từ network sang code.

**Cái giá:** switch của một tủ hỏng thì cả tủ mất kết nối, và ứng dụng phải tự chịu được. Bài không nói họ kiểm tra điều đó ra sao.

## Bài học cho SWE
- Khi bỏ switch dự phòng của tủ thì code phải chịu được mất cả tủ (vì network không còn che lỗi đó nữa).
- Khi scale thì ưu tiên thêm khối nhỏ giống nhau (vì mở rộng không phải đụng vào phần đang chạy).

## Liên quan
- [[dns-va-network]]
- [[do-tin-cay-va-multi-region]]
- [[meta-2014-data-center-fabric]] (cùng ý tưởng, trước hai năm) · [[dropbox-2019-data-center-fabric]] · [[linkedin-2026-hdfs-block-placement]]
