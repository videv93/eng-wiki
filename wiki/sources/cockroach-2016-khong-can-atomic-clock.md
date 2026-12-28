---
type: "source"
company: "Cockroach Labs"
year: 2016
year_note: "Bản Wayback sớm nhất 2016-02-20; bản đã đọc là bản cập nhật ghi ngày 2022-01-27."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://www.cockroachlabs.com/blog/living-without-atomic-clocks/"
tags: "TrueTime, Clock skew, Serializability, Uncertainty interval, Spanner"
concepts: ["dong-ho-va-thoi-gian", "giao-dich-phan-tan"]
fulltext: true
---
# CockroachDB thay atomic clock bằng việc đọc lại (Cockroach Labs, 2016)

**[[cockroach-labs]] · 2016 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://www.cockroachlabs.com/blog/living-without-atomic-clocks/)

> Theo Cockroach Labs, bài của nhà cung cấp nói về thiết kế của chính họ. Bài không có số đo từ hệ production.

## Bối cảnh
Spanner của Google dùng atomic clock và GPS để biết chắc hai node lệch nhau tối đa khoảng **7 ms**. CockroachDB phải chạy trên máy thường ở bất kỳ cloud nào, nơi NTP chỉ giữ được mức 100–250 ms.

## Lệch giờ thì hỏng gì
Giao dịch T1 commit ở node đúng giờ, sau đó T2 commit ở node chậm 100 ms. T2 nhận timestamp nhỏ hơn, nên ai đọc theo thời gian sẽ thấy T2 xảy ra trước. Nặng hơn, một giao dịch đọc có thể bỏ sót dữ liệu **đã commit** ở node chạy nhanh.

## Hai cách xử lý
- **Spanner chờ khi ghi:** giữ kết quả lại 7 ms trước khi báo đã commit. Với NTP thì mỗi lệnh ghi sẽ phải chờ tới 250 ms, không dùng được.
- **CockroachDB đôi khi đọc lại:** chỉ trả giá khi thật sự gặp dữ liệu đáng ngờ.

## Một lần đọc
1. Node lấy giờ của mình làm timestamp tạm, cộng độ lệch tối đa để có khoảng không chắc chắn.
2. Giá trị cũ hơn timestamp tạm thì đọc bình thường.
3. Giá trị nằm trong khoảng đó thì không biết nó commit trước hay sau, nên giao dịch chạy lại với timestamp nhích lên ngay trên giá trị này.
4. Cận trên giữ nguyên, nên khoảng không chắc chắn hẹp dần. Mỗi node chỉ gây chạy lại nhiều nhất một lần.

Các node còn tự so giờ với nhau; node lệch quá giới hạn sẽ **tự tắt**.

## Vì sao
Đa số giao dịch không đọc đúng dòng vừa được ghi, nên phần lớn không phải trả gì.

## Cái giá
- CockroachDB chỉ hứa serializable, không hứa linearizable như Spanner: hai giao dịch không chung key có thể hiện ra ngược thứ tự. Ứng dụng cần đúng thứ tự thì phải chuyền tay một causality token.
- Dòng được đọc và ghi cùng lúc thì đọc chậm hơn, tệ nhất thêm khoảng 250 ms.

## Bài học cho SWE
- Khi so timestamp giữa hai máy thì coi mỗi timestamp là một khoảng, không phải một điểm (vì độ lệch luôn có).
- Khi thiết kế dựa vào giới hạn lệch giờ thì phải có node tự kiểm và tự rút (vì vượt giới hạn là đọc sai mà không báo lỗi).

## Liên quan
- [[dong-ho-va-thoi-gian]] · [[giao-dich-phan-tan]]
- [[meta-2022-ptp-deployment]] (đi hướng ngược lại: làm đồng hồ chính xác hơn)
