---
type: "source"
company: "Pinterest"
year: 2025
year_note: "Ngày đăng 2025-07-16 (`datePublished`)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "4. Hạ tầng & vận hành"
url: "https://medium.com/pinterest-engineering/debugging-the-one-in-a-million-failure-migrating-pinterests-search-infrastructure-to-kubernetes-bef9af9dabf4"
tags: "Manas, Kubernetes, cAdvisor, Page table, perf, mmap"
concepts: ["timeout-va-tail-latency", "ha-tang-tim-kiem", "observability-va-monitoring"]
fulltext: true
---
# Một phần triệu request search chậm gấp 100 lần, vì công cụ đo bộ nhớ (Pinterest, 2025)

**[[pinterest]] · 2025 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://medium.com/pinterest-engineering/debugging-the-one-in-a-million-failure-migrating-pinterests-search-infrastructure-to-kubernetes-bef9af9dabf4)

> Số liệu là theo Pinterest, 2025.

## Bối cảnh
Manas là hệ search của Pinterest, hơn 100 cluster. Năm 2024 họ dựng bản chạy trên Kubernetes, đầu 2025 bắt đầu test hiệu năng. Kết quả gần như ổn, trừ một điểm: latency lớn nhất lên tới **5 giây** thay vì dưới 60 ms, trong khi p99,99 vẫn bình thường.

Chỉ vài timeout mỗi phút, nhưng họ dừng migration để tìm cho ra, vì mọi hệ gợi ý đều dựa vào search.

## Cách truy
1. **Chia nhỏ request:** chậm ở hai bước đọc index, cứ vài phút một lần trên mỗi node.
2. **Loại nghi phạm:** đổi sang máy nhiều RAM, bỏ giới hạn cgroup, chạy ngoài container, dành riêng CPU. Không cái nào có tác dụng.
3. **Tắt dần:** dừng từng process phụ bằng `kill -STOP`. Dừng cAdvisor thì hết chậm ngay.
4. **Hỏi vì sao:** `perf` cho thấy cAdvisor tốn thời gian bất thường để đọc thông tin bộ nhớ.

## Vì sao
cAdvisor bật sẵn metric `container_referenced_bytes`, đếm số byte mà process vừa dùng. Để đếm, cứ 30 giây nó quét **cả page table** rồi xoá dấu đã dùng ở từng page.

Manas lại `mmap` cả index vào RAM. 100 GB bộ nhớ là khoảng 25 triệu dòng trong page table. Lúc quét, kernel giữ lock và xoá TLB, nên thread đang tìm kiếm phải chờ.

Họ ghi đây là nguyên nhân **nhiều khả năng nhất**, và dừng ở đó vì đã có cách sửa.

## Thay đổi chính
Tắt metric đó trên mọi node, sửa một dòng. Không tắt hẳn cAdvisor, vì monitoring và autoscaling cần nó.

## Bài học cho SWE
- Khi đã cô lập CPU mà vẫn chậm thì nghi tài nguyên khác (vì dành riêng CPU không tách được lock trong kernel).
- Khi profile không ra thì tắt dần từng process (vì cách thô này chia đôi được phạm vi nghi vấn).
- Khi đổi nền tảng thì giữ nguyên mọi thứ khác để so (vì cùng AMI nghĩa là lỗi nằm ở phần Kubernetes thêm vào).

## Liên quan
- [[timeout-va-tail-latency]]
- [[ha-tang-tim-kiem]] · [[observability-va-monitoring]]
- [[github-2019-network-stalls-kubernetes]] (cũng do cAdvisor) · [[linkedin-2013-numa-zone-reclaim]]
