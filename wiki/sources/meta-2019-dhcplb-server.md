---
type: "source"
company: "Meta"
year: 2019
year_note: "Ngày đăng 2019-05-28 (trong URL); bài kể lại ISC-DHCP, chuyển sang Kea năm 2014, rồi DHCPLB. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 64)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2019/05/28/data-infrastructure/dhcplb-server/"
tags: "DHCP, DHCPLB, ISC Kea, ISC-DHCP, Go, Recv-Q, Anycast, ExaBGP, ECMP, Load balancer, A/B test, FBender, Bare metal provisioning"
concepts: ["deploy-va-release-an-toan", "nen-tang-noi-bo-cho-service"]
fulltext: true
---
# Extending DHCPLB: The path from load balancer to server (2019)

**[[meta]] · 2019 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2019/05/28/data-infrastructure/dhcplb-server/)

> Số liệu là "theo Facebook", năm 2019.

## Bối cảnh
DHCP dùng để cài OS cho server bare metal và cấp IP cho interface out-of-band. Ba đời trước đó:
1. **ISC-DHCP** với file config sinh từ inventory, đẩy bằng git/rsync và restart server để nhận thay đổi. Server đổi liên tục nên DHCP server restart nhiều hơn phục vụ.
2. **ISC Kea (2014)**: hook lấy dữ liệu động từ inventory; mỗi Kea công bố một Anycast IP qua ExaBGP, relay trên rack switch gửi mọi traffic tới IP đó. Nhưng BGP/ECMP chỉ xét topology và số hop, không xét số request, và Kea đặt không đều trong topology nên tải lệch.
3. **DHCPLB** làm relay chia request đều cho các Kea, có hai pool stable và release candidate với tỉ lệ traffic chỉnh được để A/B test thay đổi.

## Thay đổi chính
- Kea vẫn là bottleneck: single-thread, nên khi gọi backend thì request mới chờ trong kernel Recv-Q, đầy thì bị drop. Backend mất 100 ms thì một instance tối đa 10 QPS; thêm server Kea mãi không scale.
- Một engineer viết DHCP library bằng Go sau một hackathon RIPE NCC. DHCPLB cũng viết bằng Go, multi-threaded, nên Facebook thêm một mode không forward mà tự sinh response.
- Rollout: chạy Kea song song, so error log tới khi tin server mới ít nhất bằng Kea, rồi bỏ Kea DHCPv6. Load test bằng FBender.

## Vì sao
- Mô hình multi-threaded không chặn khi gọi backend, nên packet không dồn vào Recv-Q; latency của Kea tăng theo QPS tới khi timeout, còn DHCPLB giữ phẳng.
- Kết quả: cùng lượng traffic với số server ít hơn 10 lần.

## Bài học cho SWE
- Khi một server single-thread phải gọi backend, throughput bị chặn ở 1/latency của backend, nên đổi sang mô hình không chặn thay vì thêm instance.
- Khi thay một server hạ tầng, đặt load balancer có pool stable/candidate phía trước trước khi thay, vì nó cho A/B test và rollback rẻ.

## Liên quan
- [[deploy-va-release-an-toan]] · [[nen-tang-noi-bo-cho-service]]
- [[meta-2018-backbone-zero-touch-provisioning]] · [[meta-2018-katran-l4-load-balancer]]
