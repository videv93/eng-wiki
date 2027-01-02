---
type: "source"
company: "Stripe"
year: 2019
year_note: "Ngày đăng 2019-05-21 (`datePublished`)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "4. Hạ tầng & vận hành"
url: "https://stripe.com/en-sg/blog/secret-life-of-dns"
tags: "DNS, Unbound, AWS VPC, tcpdump, iptables"
concepts: ["dns-va-network", "su-co-va-postmortem", "observability-va-monitoring", "timeout-va-tail-latency"]
fulltext: true
---
# Mỗi giờ DNS lỗi vài phút vì một giới hạn không có metric (Stripe, 2019)

**[[stripe]] · 2019 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://stripe.com/en-sg/blog/secret-life-of-dns)

> Theo Stripe, 2019.

## Bối cảnh
Stripe chạy một cluster DNS server bằng Unbound, cộng một bản Unbound trên mỗi host. Query về service discovery đi tới Consul, còn lại đi tới **VPC resolver** của AWS.

Cứ mỗi giờ, trong vài phút, một phần nhỏ query nội bộ nhận `SERVFAIL`. Số query không tăng rõ, CPU và bộ nhớ vẫn bình thường.

## Lần ra nguyên nhân
1. Danh sách request đang chờ của Unbound dài ra, phần lớn là tra ngược IP và đều chờ VPC resolver.
2. `tcpdump` cắt theo từng 60 giây cho thấy lúc cao điểm, 90% query tới VPC resolver là tra ngược một dải IP công khai.
3. Nguồn là một job Hadoop chạy mỗi giờ, tra tên cho IP trong log network.
4. Trong 60 giây, server gửi 257.430 packet mà chỉ nhận về 61.385, tức **1.023 packet mỗi giây**. AWS giới hạn 1.024 packet mỗi giây cho **mỗi network interface**.
5. Họ thêm một rule iptables chỉ để đếm packet tới VPC resolver. Đường đếm khớp với các đợt lỗi.

## Vì sao tải tăng mạnh
Query tra ngược chậm hoặc bị rơi, nên Unbound trên host hết giờ và hỏi lại: mỗi lần tra hỏng thành năm request. DNS server trung tâm cũng retry. Cộng lại, tải bị nhân lên trung bình **7 lần**.

## Cách sửa
Giới hạn tính theo interface, nên họ cho **mỗi host Hadoop hỏi thẳng VPC resolver**, không dồn qua cluster chung nữa.

IP nội bộ và IP công khai có hai luật riêng. Unbound tính timeout theo từng luật, nên IP công khai chậm không kéo timeout của IP nội bộ theo. Đợt lỗi mỗi giờ biến mất, và số packet tới VPC resolver trở thành một metric có alert.

## Bài học cho SWE
- Khi dựa vào dịch vụ của cloud thì tìm giới hạn của nó và tự đếm mức đang dùng (vì ở đây phía nhận chỉ im lặng bỏ packet).
- Khi cả client lẫn tầng giữa đều retry thì tính tích của chúng (vì lỗi nhỏ sẽ tự nuôi lớn).
- Khi một batch job dùng chung DNS với request của khách thì cho nó đường riêng (vì nó có thể ăn hết giới hạn chung).

## Liên quan
- [[dns-va-network]]
- [[timeout-va-tail-latency]]
- [[su-co-va-postmortem]] · [[observability-va-monitoring]]
- [[linkedin-2025-dns-caching-layer]] (timeout tự điều chỉnh) · [[janestreet-2026-network-maintenance-6-bugs]] (DNS và retry)
