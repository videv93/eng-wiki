---
type: "source"
company: "Allegro"
year: 2023
year_note: "Bài đăng 12/2023 theo URL; thời điểm incident không nêu."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://blog.allegro.tech/2023/12/lmdb-postmortem.html"
tags: "nginx, ModSecurity, LMDB, Lock contention, eBPF"
concepts: ["su-co-va-postmortem", "observability-va-monitoring"]
fulltext: true
---
# Metric đổ lỗi cho network, thủ phạm là lock trong chính proxy (Allegro, 2023)

**[[allegro]] · 2023 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://blog.allegro.tech/2023/12/lmdb-postmortem.html)

> Số liệu là theo Allegro, 2023, đo trong môi trường tái hiện.

## Bối cảnh
Allegro đặt nginx với ModSecurity làm proxy lọc request đáng ngờ. Dữ liệu ngữ cảnh nằm trong **LMDB** trên từng máy để mọi worker nginx dùng chung, và một service riêng sync dữ liệu vào đó.

## Triệu chứng đánh lừa
Vài lần mỗi tuần, latency tăng vọt. Metric cho thấy thời gian kết nối tới upstream tăng, còn thời gian trong proxy thì không. Team tin là lỗi network. Thật ra nginx tính một phần xử lý của ModSecurity vào **thời gian upstream**, nên phép trừ "tổng trừ upstream" cho kết quả sai.

## Truy tìm
1. Ghi timestamp độ phân giải cao vào access log. Nhiều dòng của cùng một worker xuất hiện đúng một thời điểm, với cùng một thời gian kết nối. Vậy worker bị treo theo đợt.
2. `strace` lúc có incident cho thấy rất nhiều lệnh `futex`, tức là đang chờ lock.
3. Đọc mã nguồn không thấy gì, vì họ đọc nhánh master, nơi lỗi đã được sửa một phần.
4. Tái hiện bằng cách tăng số lần tra LMDB mỗi request thay vì tăng traffic, rồi dùng eBPF đo từng hàm.

## Nguyên nhân
LMDB cho đọc song song nhưng chỉ một người ghi. ModSecurity lại mở **transaction ghi độc quyền để đọc**, nên các worker xếp hàng chờ nhau. Mỗi worker nginx phục vụ nhiều request, một lần chờ là treo cả loạt. Allegro còn dùng một hành vi không có trong tài liệu để đọc nhiều giá trị một lúc, làm lock bị giữ lâu hơn.

Trong bản thử, tổng thời gian chờ của 4.064 lần gọi giảm từ khoảng 106 giây xuống 1,8 giây sau khi sửa.

## Cái giá
Bản vá có sẵn trên master không chạy với plugin nginx, nên họ phải sửa tiếp và đưa vào ModSecurity 3.0.7.

## Bài học cho SWE
- Khi metric chỉ sang nơi khác thì kiểm tra nó được tính thế nào trước khi tin (vì ở đây thời gian của proxy bị ghi vào upstream).
- Khi đọc mã nguồn để tìm lỗi thì mở đúng phiên bản đang chạy (vì master có thể đã sửa rồi).

## Liên quan
- [[su-co-va-postmortem]] · [[observability-va-monitoring]]
- [[allegro-2024-kafka-tail-latency-ebpf]] · [[mistral-2026-ro-ri-bo-nho-vllm]] (cùng cách đi từng tầng)
