---
type: "source"
company: "Meta"
year: 2021
year_note: "Ngày đăng 2021-07-12 (trong URL), trước khi đổi tên Meta. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 65)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2021/07/12/security/enforcing-encryption/"
tags: "SSLWall, Transit encryption, TLS, eBPF, tc-bpf, kprobe, cgroup/connect6, Transparent TLS, Proxy, Passive mode, Configerator, Scribe"
concepts: ["bao-mat-ha-tang-va-secret", "deploy-va-release-an-toan"]
fulltext: true
---
# Enforcing encryption at scale (2021)

**[[meta]] · 2021 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://engineering.fb.com/2021/07/12/security/enforcing-encryption/)

> Bài tiếp theo [[meta-2019-service-encryption]]; không có số đo trước và sau.

## Bối cảnh
- Facebook đã có mutual TLS giữa các service. Việc còn lại là *bắt buộc* encryption: phát hiện nhanh connection plaintext mới và chặn nó, mà site không sập và các team không bị bất ngờ.
- Cách hiển nhiên là chặn ở choke point phần cứng, ví dụ firewall layer 7 có deep packet inspection. Facebook loại cách này: rollout từng phần rất khó trên network phức tạp, và một lỗi config ở firewall có blast radius lớn, có thể cắt cả traffic không liên quan.

## Thay đổi chính
1. **Thông báo trước** qua Workplace: tác động ở application layer, dashboard cho mỗi team xem traffic của mình có bị ảnh hưởng không, kế hoạch rollout.
2. **SSLWall** là daemon trên mỗi host, có phần userspace và phần kernel. **Filter tc-bpf** xét từng packet ra vào; **eBPF trên kprobe** `tcp_connect` và `tcp_v6_destroy_sock` theo dõi connection mở và đóng; kết quả ghi qua perf event và **daemon** đẩy log lên Scribe.
3. **Daemon** đóng gói chung các eBPF program, đọc config từ Configerator, có chế độ passive (chỉ log) trước khi bật chặn, và danh sách bypass (BGP, SSH, tool chẩn đoán network). Các protocol mở đầu bằng plaintext rồi mới TLS (HTTP CONNECT, STARTTLS cho MySQL, SMTP) phải không bị chặn.
4. **Transparent TLS** cho phần đuôi không dùng library chung (torrent client, message queue open source, vài app Java): **eBPF trên hook cgroup/connect6** chặn lời gọi `connect(2)` và chuyển connection sang một proxy cục bộ lo encryption; connection đã là TLS thì đi thẳng để khỏi encrypt hai lần.

## Vì sao
- Làm ở host và trong kernel thì ứng dụng không phải build lại hay thêm dependency.
- Gói eBPF chung với daemon thì chỉ có một đơn vị release và đổi schema BPF map không lo lệch bản.
- tc-bpf và kprobe được chọn vì chạy được trên các kernel cũ trong fleet.
- Cái giá theo bài: TCP Fast Open lộ lỗi thứ tự giữa kprobe và TC filter, BPF program bị giới hạn kích thước, và phải tối ưu nhiều (thoát sớm, BPF array thay LRU) để CPU không tăng trên service QPS cao. Proxy chấp nhận hiệu năng kém hơn cho phần đuôi.

## Bài học cho SWE
- Khi bắt buộc một chính sách network trên cả fleet, chạy chế độ chỉ log trước rồi mới bật chặn, kèm dashboard theo team và danh sách bypass, vì cách đó cho thấy ai bị chặn trước khi traffic thật bị cắt.
- Khi còn phần đuôi ứng dụng không dùng library chung, chuyển connection của chúng qua proxy cục bộ bằng hook trong kernel, vì sửa từng ứng dụng quá tốn công.

## Liên quan
- [[bao-mat-ha-tang-va-secret]] · [[deploy-va-release-an-toan]]
- [[meta-2019-service-encryption]] · [[meta-2018-fizz-tls13]] · [[meta-2018-katran-l4-load-balancer]]
