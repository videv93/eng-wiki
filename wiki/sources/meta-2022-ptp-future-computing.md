---
type: "source"
company: "Meta"
year: 2022
year_note: "Ngày đăng 2022-11-21 (trong URL). Bài tổng quan, đăng cùng ngày với bài kỹ thuật meta-2022-ptp-deployment. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 66)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2022/11/21/production-engineering/future-computing-ptp/"
tags: "PTP, NTP, Clock synchronization, Hardware timestamping, Transparent clock, Boundary clock, Time Appliance, Time Card, GNSS, Atomic clock, OCP"
concepts: ["do-tin-cay-va-multi-region"]
fulltext: true
---
# PTP: Timing accuracy and precision for the future of computing (2022)

**[[meta]] · 2022 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2022/11/21/production-engineering/future-computing-ptp/)

> Theo Meta, năm 2022. Bài là phần giới thiệu, chi tiết kỹ thuật ở bài cùng ngày [[meta-2022-ptp-deployment]].

## Bối cảnh
- Meta đã dùng NTP cho fleet (chrony, xem [[meta-2020-ntp-time-service]]) với độ chính xác cỡ millisecond. Bài cho rằng NTP đang chạm giới hạn và sau một pilot thành công, Meta bắt đầu đưa PTP vào mọi data center.
- Sync đồng hồ qua network phải bù latency giữa nguồn thời gian và client. Không có đồng hồ toàn cục nên chỉ đo được offset khi giả định latency **ổn định** và **đối xứng** hai chiều; mọi sai lệch của hai giả định đó làm giảm precision.

## Thay đổi chính
1. **PTP** dùng hardware timestamping để latency ổn định hơn và transparent clock để bù latency qua từng switch, nhằm giữ tính đối xứng; precision đạt cỡ nanosecond.
2. **Meta bỏ hẳn boundary clock**: mỗi máy nói chuyện trực tiếp với Server Clock thay vì qua tầng trung gian chỉ giữ thời gian đã lệch sẵn.
3. **Time Appliance** tự làm gồm bộ thu GNSS và miniaturized atomic clock, giữ giờ đúng cả khi mất GNSS. **Time Card** là card PCIe biến server thường thành time appliance. Cả hai được mở qua Open Compute Project.

## Vì sao
- Linh kiện bán sẵn không được thiết kế cho PTP ở quy mô của Meta, nên Meta tự làm phần cứng nguồn thời gian.
- GPS chỉ cho thấy hai data center đúng giờ về lý thuyết; Meta muốn có nguồn để tự kiểm chứng.
- Cái giá theo bài: chuyển từ NTP sang PTP tốn nhiều năm vì PTP đòi hỏi nhiều hơn ở phần cứng network. Bài không nêu số đo trước và sau.

## Bài học cho SWE
- Khi sync đồng hồ cần precision dưới millisecond, đầu tư vào timestamp ở phần cứng và bù latency qua từng switch, vì sai số chủ yếu đến từ latency không ổn định và không đối xứng chứ không phải từ giao thức.

## Liên quan
- [[do-tin-cay-va-multi-region]]
- [[meta-2022-ptp-deployment]] · [[meta-2020-ntp-time-service]]
