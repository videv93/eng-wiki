---
type: "source"
company: "GitHub"
year: 2017
year_note: "Năm theo queue; ví dụ trong bài ghi ngày 2017-08-20."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://github.blog/engineering/infrastructure/mitigating-replication-lag-and-reducing-read-load-with-freno/"
tags: "freno, Replication lag, Throttling, MySQL, gh-ost, Batch job"
concepts: ["failover-va-replica", "load-shedding-va-backpressure"]
fulltext: true
---
# freno: một nơi duy nhất trả lời database còn chịu thêm lệnh ghi không (GitHub, 2017)

**[[github]] · 2017 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://github.blog/engineering/infrastructure/mitigating-replication-lag-and-reducing-read-load-with-freno/)

> Số liệu là theo GitHub, 2017.

## Bối cảnh
GitHub ghi vào master MySQL và đọc từ replica, kỳ vọng replication lag dưới một giây. Các job lớn như xoá dữ liệu cũ hay đổi schema dễ đẩy lag lên. Họ đã chia nhỏ thành từng đoạn 50–100 dòng, và giữa hai đoạn thì dừng lại hỏi replica có đang trễ không.

## Vì sao cách cũ hỏng
Mỗi công cụ tự hỏi lấy: Rails có throttler bằng Ruby, `pt-archiver` bằng Perl, `gh-ost` bằng Go. Khi lớn lên thì:
- Mỗi bên có một danh sách replica riêng, bên thì cập nhật ngay, bên phải khởi động lại mới biết.
- Bên này lấn lượt bên kia. Team database chỉ có thể chặn tất cả hoặc không chặn ai.
- Hàng chục tới hàng trăm connection chỉ để hỏi lag, và mỗi lần hỏi lại làm chậm chính job.

## freno
1. freno tự đo lag của các replica liên tục, không đợi ai hỏi.
2. Nó lấy danh sách replica đang phục vụ từ load balancer, máy thêm hay bớt được nhận ra trong 10 giây.
3. Ứng dụng gửi một request `HEAD` với tên của mình và tên cluster; `200` là ghi tiếp, mã khác là chờ.
4. Kỹ sư chỉnh được qua chat, ví dụ chặn một nửa số request của `gh-ost` trong một khoảng thời gian.

Nhiều node freno hợp thành một nhóm Raft, leader trả lời. freno chỉ **khuyên**: nó không đứng giữa ứng dụng và MySQL.

## Dùng thêm để giảm đọc từ master
Trước đó, sau khi ghi 5 giây ứng dụng mới dám đọc replica. Giờ nó hỏi lag thật, và nếu lag nhỏ hơn thời gian từ lần ghi cuối thì đọc replica. Khoảng **30%** request từng vào master chuyển sang replica.

Job đánh index tìm kiếm chiếm 11% lượng đọc của master. Nó ghi thời điểm ghi vào payload rồi đợi tới khi replica kịp, dưới 600 ms trong 95% trường hợp.

Hai việc này tạo 800 request mỗi giây tới freno. Lag không thể tăng nhanh hơn đồng hồ, nên cache kết quả 20 ms là an toàn, và còn 50 request mỗi giây.

## Cái giá
Ứng dụng phải tự nguyện hỏi, nên kỹ sư vẫn phải nhớ thêm throttle vào code. GitHub đang tìm cách để proxy tự nhận ra.

## Bài học cho SWE
- Khi nhiều job cùng ghi vào một database thì để một dịch vụ trả lời câu "ghi tiếp được không" (vì mỗi job tự đo thì không ai ưu tiên được job nào).
- Khi dùng một khoảng chờ cố định để tránh đọc dữ liệu cũ thì thay bằng lag đo được (vì phần lớn thời gian lag thật nhỏ hơn nhiều).

## Liên quan
- [[failover-va-replica]] · [[load-shedding-va-backpressure]]
- [[github-2018-mysql-ha]] (cùng bộ công cụ, phần chọn primary mới)
