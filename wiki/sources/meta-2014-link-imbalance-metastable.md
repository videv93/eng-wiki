---
type: "source"
company: "Meta"
year: 2014
year_note: "Ngày đăng 2014-11-14 (trong URL). Bài ngoài sheet. Bài nói bug tồn tại hơn hai năm trước khi tìm ra nguyên nhân."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2014/11/14/production-engineering/solving-the-mystery-of-link-imbalance-a-metastable-failure-state-at-scale/"
tags: "Metastable failure, Link imbalance, Aggregated link, ECMP hash, TAO, MySQL connection pool, MRU vs LRU, Cross-layer debugging"
concepts: ["su-co-va-postmortem", "hot-partition-va-thundering-herd"]
fulltext: true
---
# Solving the mystery of link imbalance: a metastable failure state at scale (2014)

**[[meta]] · 2014 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2014/11/14/production-engineering/solving-the-mystery-of-link-imbalance-a-metastable-failure-state-at-scale/)

> Nhận định ghi "theo Facebook". Thuật ngữ "metastable failure": trạng thái lỗi tự duy trì, kể cả khi nguyên nhân khởi phát đã hết.

## Bối cảnh
- Giữa các switch có aggregated link (nhiều cáp). Mỗi TCP stream được hash theo (IP/port nguồn, IP/port đích) để đi trên đúng một cáp, nên với nhiều stream tải lẽ ra chia đều.
- Thực tế đôi khi hầu hết connection dồn vào **một link**, link đó quá tải và drop packet trong khi các link khác nhàn rỗi. Trạng thái này không tự hết cho tới khi drain traffic hoặc đổi hash.
- Hai năm đầu họ chữa ở tầng switch: cùng vendor phát hiện lệch rồi xoay hash seed. Hệ thống lớn dần thì cách này kém đi; drain link này, lỗi chuyển sang link khác.

## Thay đổi chính
- **Manh mối duy nhất:** link lệch luôn chở traffic giữa MySQL database và cache server của TAO; nhưng mỗi tầng đều có vẻ đúng (hash không đổi, TAO chọn cổng ngẫu nhiên).
- **Điều tra liên tầng:** lập nhóm chung network, TAO và MySQL, rồi coi các thành phần như "kẻ thông đồng qua kênh ngầm". Kênh ngầm hoá ra là **latency**: link nghẽn tạo queue delay, tức là query đi qua link đó chậm hơn vài ms, và query MySQL vốn rất nhanh nên chênh lệch này thấy rõ.
- **Thủ phạm là connection pool của TAO:** reuse theo MRU kèm idle timeout 10 giây (pool tự co giãn). Khi một user lâu mới đăng nhập, 50–100 query chạy song song vào cùng database và "chạy đua"; query qua link nghẽn thua, nên được trả về pool cuối cùng, tức là nằm đầu "chồng bài" MRU. Hàng trăm cache server cùng làm vậy, nên pool liên tục dò link và dồn thêm tải vào link nghẽn.
- **Sửa:** chuyển sang LRU có giới hạn tuổi connection (dùng nhiều connection hơn một chút). Họ kiểm chứng bằng cờ chuyển MRU/LRU lúc runtime, tự gây nghẽn và thấy lệch biến mất trong vài giây.

## Vì sao
- Theo Facebook, lỗi không tạo ra nghẽn mà làm nghẽn trở nên metastable: sau khi trigger (bulk transfer, hỏng phần cứng, đỉnh query) biến mất, pool vẫn giữ tải trên link đó. Fabric mới cũng dùng hash chọn đường nên lỗi sẽ thành "path imbalance" nếu không sửa.

## Bài học cho SWE
- Đừng dùng MRU cho connection đi qua aggregated link; chính sách reuse connection có thể khuếch đại incident về network.
- Khi hành vi nổi lên không giải thích được, tìm kênh phản hồi giữa các tầng (ở đây là latency) thay vì tìm lỗi trong từng tầng.
- Cho phép bật/tắt chính sách mới lúc runtime để chứng minh nguyên nhân bằng thí nghiệm.

## Liên quan
- [[su-co-va-postmortem]] · [[hot-partition-va-thundering-herd]]
- [[meta-2013-tao]] · [[meta-2014-data-center-fabric]] · [[meta-2021-outage-4-thang-10]]
