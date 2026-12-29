---
type: "source"
company: "Netflix"
year: 2020
year_note: "Năm 2020 theo danh sách nguồn; bài kể migrate storage trong 2019."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://netflixtechblog.com/building-netflixs-distributed-tracing-infrastructure-bb856c319304"
tags: "Zipkin, Mantis, Cassandra, Tail sampling, EBS, Zstd"
concepts: ["tracing-phan-tan", "chi-phi-ha-tang"]
fulltext: true
---
# Edgar: giữ 100% trace của đường streaming, rồi tìm cách trả nổi tiền lưu (Netflix, 2020)

**[[netflix]] · 2020 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://netflixtechblog.com/building-netflixs-distributed-tracing-infrastructure-bb856c319304)

> Số liệu là theo Netflix, 2020.

## Bối cảnh
Kỹ sư trực phải trả lời vì sao một thành viên cụ thể không xem được phim. Trace bị lấy mẫu mạnh thì vô dụng ở đây, vì không chắc request cần tìm có nằm trong mẫu.

## Đường đi của một trace
1. **Thư viện Zipkin** trong service truyền context qua HTTP header, và gắn sẵn tag hạ tầng để nối với log.
2. **Sampling lai** quyết định ở đầu vào: ghi 100% cho nhóm request được cấu hình, còn lại lấy ngẫu nhiên.
3. **Mantis job thứ nhất** giữ span một lúc cho đủ trace.
4. **Mantis job thứ hai** đọc cả trace rồi lọc và ghi xuống kho. Tách hai job để scale riêng.
5. **Cassandra** lưu trace, Edgar đọc lên cho người dùng.

## Kho lưu trữ là chỗ đau
Elasticsearch được chọn trước vì query linh hoạt. Traffic tăng thì việc dựng index ăn hết tài nguyên tính toán, rồi cả đọc lẫn ghi đều chậm. Cassandra với index tra cứu đơn giản chịu được tốc độ ghi.

Chi phí vẫn tăng theo dữ liệu, nên có thêm ba bước:
- **EBS thay SSD gắn máy:** hết chỗ thì tăng volume, không phải thêm node.
- **Chỉnh compaction và nén Zstd:** ít ghi đĩa hơn, file nhỏ đi một nửa.
- **Tail sampling:** người dùng xem chưa tới 1% số trace. Với các đường gọi hiếm khi được xem, job chỉ giữ trace có warning, error hoặc retry, bớt 20% dữ liệu.

Hai bước đầu giúp cluster rẻ hơn 71% và chứa được gấp 35 lần dữ liệu.

## Cái giá
Ghi đủ 100% làm service tốn thêm tài nguyên, nên các team phải chỉnh lại hiệu năng. Bài không nêu mức overhead đó hay tổng chi phí tracing.

## Bài học cho SWE
- Khi trace dùng để trả lời khiếu nại của từng khách thì ghi đủ ở đường quan trọng, và lấy mẫu ở phần còn lại (vì mẫu ngẫu nhiên hiếm khi chứa đúng request đó).
- Khi chọn kho cho trace thì xét tốc độ ghi trước (vì phần lớn trace không ai đọc).

## Liên quan
- [[tracing-phan-tan]] · [[chi-phi-ha-tang]]
- [[netflix-2018-bai-hoc-cong-cu-observability]] (hai năm trước: gắn trace vào playback session) · [[honeycomb-2026-adaptive-tail-sampling]]
