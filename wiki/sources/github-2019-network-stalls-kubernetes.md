---
type: "source"
company: "GitHub"
year: 2019
year_note: "Ngày đăng 2019-11-22 (`datePublished`)."
stage: "3. Quy mô lớn"
difficulty: "Nâng cao"
assessed_by: wiki
roadmap: "4. Hạ tầng & vận hành"
url: "https://github.blog/engineering/infrastructure/debugging-network-stalls-on-kubernetes/"
tags: "Kubernetes, Linux kernel, softirq, eBPF, cgroup, cAdvisor"
concepts: ["dns-va-network", "su-co-va-postmortem", "observability-va-monitoring", "timeout-va-tail-latency"]
fulltext: true
---
# Network chậm 100 ms, thủ phạm là công cụ đo bộ nhớ (GitHub, 2019)

**[[github]] · 2019 · 3. Quy mô lớn · Độ khó: Nâng cao** — [bài gốc](https://github.blog/engineering/infrastructure/debugging-network-stalls-on-kubernetes/)

> Theo GitHub, 2019.

## Bối cảnh
Service trên Kubernetes thỉnh thoảng bị trễ hơn 100 ms ngay lúc mở kết nối. Query MySQL cũng vậy: MySQL báo chạy vài ms, ứng dụng thì chờ trên 100 ms.

## Lần ra nguyên nhân
Mỗi bước bỏ bớt một lớp rồi đo lại:

1. Thay benchmark HTTP bằng `hping3` chỉ gửi SYN: vẫn chậm.
2. Gọi thẳng IP của pod, bỏ iptables và NAT: vẫn chậm.
3. Ping ICMP giữa hai node, bỏ cả TCP lẫn overlay: vẫn chậm. Vậy lỗi nằm ở phía **nhận** của một số node.
4. Dùng `bcc` bám vào hàm xử lý ping trong kernel. Ngay trước mỗi lần kẹt, core đó luôn đang chạy **cAdvisor**.
5. `perf` và `strace` chỉ ra cAdvisor đọc `memory.stat`, mỗi lần mất hơn 100 ms trong kernel.

## Vì sao
Kernel thường xử lý packet ở cuối mỗi syscall. Syscall chạy quá lâu thì packet của core đó nằm chờ trong queue của NIC.

`memory.stat` chậm vì **cgroup "zombie"**. Container đã tắt, nhưng file cache của nó còn trong bộ nhớ nên cgroup chưa được xoá, và mỗi lần đọc vẫn phải đếm. Server nhiều RAM thì hiếm khi dọn cache, zombie cứ dồn lại. Có node kẹt hơn một giây.

Trước đó đã có người thấy cAdvisor tốn CPU, nhưng bỏ qua vì CPU còn dư.

## Cách sửa
- **Kiểm chứng:** xoá cache dentry và inode, latency hết ngay.
- **Tạm thời:** tự phát hiện node bị nặng, drain rồi reboot.
- **Lâu dài:** lên kernel 4.19 trở đi, nơi lần đọc này đã nhanh hơn.

## Bài học cho SWE
- Khi latency không rõ từ đâu thì bỏ từng lớp và đo lại bằng công cụ đơn giản nhất (vì mỗi lần như vậy loại được hẳn một nhóm nghi phạm).
- Khi một process nền tốn CPU lạ thì điều tra, dù CPU còn dư (vì nó có thể chặn việc khác trên cùng core).
- Khi một workaround làm hết lỗi thì coi đó là bằng chứng về nguyên nhân, chưa phải bản sửa (vì zombie sẽ dồn lại).

## Liên quan
- [[dns-va-network]]
- [[timeout-va-tail-latency]]
- [[su-co-va-postmortem]] · [[observability-va-monitoring]]
- [[booking-2017-troubleshooting-dlb]] (health check làm đầy dentry cache) · [[openai-2024-su-co-12-12]] (telemetry làm sập cluster)
