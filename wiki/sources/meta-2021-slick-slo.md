---
type: "source"
company: "Meta"
year: 2021
year_note: "Ngày đăng 2021-12-13 (trong URL), sau khi đổi tên Meta; SLICK được dựng năm 2019. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 65)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2021/12/13/production-engineering/slick/"
tags: "SLICK, SLO, SLI, SLO store, Reliability review, Sharded MySQL, Data pipeline, DSL, Incident criteria, Data quality check"
concepts: ["observability-va-monitoring", "xu-ly-su-co-va-on-call"]
fulltext: true
---
# SLICK: Adopting SLOs for improved reliability (2021)

**[[meta]] · 2021 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2021/12/13/production-engineering/slick/)

> Số liệu là "theo Meta", năm 2021. Biểu đồ ví dụ trong bài dùng dữ liệu giả lập để giữ bí mật.

## Bối cảnh
- Trước SLICK, SLO của mỗi team nằm rải rác trong dashboard, tài liệu hay tool riêng; tìm SLO của một team có thể mất một giờ hỏi han.
- Hệ thống metric cũ chỉ giữ dữ liệu đủ độ chi tiết vài tuần, nên gần như không phân tích được một SLO trong thời gian dài, trong khi nhiều regression là các thay đổi nhỏ tích luỹ dần chứ không phải một lần deploy hỏng.

## Thay đổi chính
SLICK (dựng năm 2019) là SLO store riêng:
1. **Service owner** khai báo service, query lấy SLI time series và SLO trong một file config theo DSL (hoặc qua UI) rồi commit vào config store.
2. **SLICK Syncer** sync config vào metadata storage; **SLICK UI** sinh dashboard chuẩn và index cho mọi service, tra theo tên.
3. **Data pipeline** chạy mỗi giờ: đọc metadata để biết query của mọi SLI, chạy query trên dữ liệu monitoring lấy time series độ chi tiết một phút, tra shard map rồi bulk insert vào MySQL đã shard. Dữ liệu giữ tới hai năm.
4. **SLICK Service** là API trả lời "tính SLO cho visualization này thế nào", che chi tiết về placement và sharding cho bên gọi.
5. **Data quality check** cho một bộ time series deterministic đi qua đúng pipeline như SLI thật, rồi so các dòng trong DB với giá trị mong đợi.
6. **Báo cáo định kỳ** về SLO được đăng vào group nội bộ; tool on-call hiển thị SLO bên cạnh incident, và SLO được dùng làm tiêu chí tuyên bố incident lớn.

## Vì sao
- Một mô hình chung cho SLI/SLO giúp mọi team nói cùng ngôn ngữ, và service mới nghĩ về kỳ vọng ngay từ khi thiết kế.
- Lưu trữ dài và đủ chi tiết mới thấy được xu hướng xấu dần mà dashboard ngắn hạn bỏ sót. Ví dụ trong bài: team LogDevice phát hiện regression về read availability và xác nhận bản sửa bằng SLICK; một service ML back end trượt SLO liên tục năm 2020 và nhờ đó mở reliability review.
- Kết quả: hơn 1.000 service dùng SLICK vào năm 2021. Bài không nêu cái giá vận hành SLICK; việc còn dở là nối SLO của service với SLO của dependency để thấy kỳ vọng lệch nhau trước khi gây cascading failure.

## Bài học cho SWE
- Khi đưa SLO vào một tổ chức nhiều team, lưu định nghĩa và dữ liệu SLI ở một store chung có retention dài, vì SLO nằm rải rác thì không ai tìm được và regression tích luỹ chậm không hiện trên dashboard ngắn hạn.
- Khi một pipeline tính metric cho cả công ty, cho một bộ dữ liệu deterministic chạy qua pipeline như dữ liệu thật rồi so kết quả, vì lỗi đúng/sai trong pipeline metric khó thấy bằng mắt.

## Liên quan
- [[observability-va-monitoring]] · [[xu-ly-su-co-va-on-call]]
- [[meta-2017-logdevice]] · [[meta-2020-health-compass-incident-tracker]]
