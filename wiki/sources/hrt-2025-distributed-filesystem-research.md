---
type: "source"
company: "Hudson River Trading"
year: 2025
year_note: "Ngày đăng 2025-08-19 (metadata trang). Ngoài sheet; lấy toàn văn qua Wayback 2026."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://www.hudsonrivertrading.com/hrtbeat/distributed-filesystem-for-scalable-research/"
tags: "Blobby, distributed filesystem, Lustre, NFS, Ceph, Tectonic, append-only, erasure coding 6+3, copysets, chunk server, XFS, FoundationDB metadata, proxy, shepherd, repair, prober, multi-tenancy, NVMe, HDD"
concepts: ["nghien-cuu-dinh-luong-va-backtest", "tach-compute-va-storage", "multi-tenancy-va-co-lap-tenant", "chi-phi-ha-tang", "object-storage-va-file-system"]
fulltext: true
---
# Building a Distributed Filesystem for Scalable Research

**[[hudson-river-trading]] · 2025 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://www.hudsonrivertrading.com/hrtbeat/distributed-filesystem-for-scalable-research/)

## Bối cảnh
- HRT nạp lượng dữ liệu lớn; researcher dùng nó để phát triển và kiểm ý tưởng, ý tưởng tốt thành chiến lược giao dịch. Phần lớn hạ tầng on-premises, trước đây trộn Lustre, NFS filer và vài hệ open source tự vận hành.
- Giới hạn chạm phải (theo HRT): **chi phí** mua appliance cho hàng trăm petabyte; **quy mô** (HRT sẽ thành một trong những người dùng lớn nhất Ceph hay Lustre); **khó scale** (có hệ không scale nổi); **multi-tenancy**: chống noisy neighbor bằng cách giới hạn concurrency hoặc cấp hẳn hệ lưu trữ riêng, để lại dung lượng và bandwidth bị bỏ không; **kiểm soát**: sửa lỗi nhanh thay vì chờ vòng debug của vendor.

## Thay đổi chính
- Tự xây **Blobby**, dựa nhiều vào prior art (Tectonic của Meta; DeepSeek 3FS, Google Colossus cũng đi đường này). Đội nhỏ nên chỉ nhắm vài yêu cầu: **throughput tổng hợp cao** cho nhiều client cùng lúc (không phải hiệu năng một client); **bền** (chạy chaos test liên tục); **đơn giản**: append-only vì phần lớn workload ghi file lớn một lượt.
- **Bố cục dữ liệu:** file chia block, block chia chunk; mặc định **erasure coding 6 data + 3 parity** (mất 3 chunk bất kỳ vẫn không mất dữ liệu), chunk 8 MB vì mỗi lần đọc chunk là một lần đọc ngẫu nhiên trên HDD.
- **Client** là thư viện C++ nhúng vào ứng dụng; dữ liệu chỉ chảy giữa client và chunk server để scale tuyến tính.
- **Đặt dữ liệu theo copyset** thay vì chọn ngẫu nhiên, giảm xác suất mất dữ liệu khi nhiều đĩa hỏng cùng lúc; chunk của một block nằm ở rack khác nhau.
- **Metadata trên FoundationDB:** scale ngang, chịu lỗi, giao dịch ACID và strict serializability nên xoá file nhiều dòng là chuyện nhỏ, không cần "garbage collector" sửa metadata lệch như Tectonic.
- **Proxy** đứng giữa client và DB metadata: chống client lỗi làm hỏng metadata, làm access control, rate limit, cho phép thay DB sau này; chọn đĩa để ghi theo sức khoẻ cluster.
- **Dịch vụ nền:** *shepherd* kiểm sức khoẻ (một instance mỗi cluster, không nằm trên read/write path), *repair* ưu tiên khôi phục block còn ít dư địa nhất, *prober* là client chuyên đọc/ghi trong môi trường kiểm soát để đo latency thật, vì một tiến trình nạp dữ liệu bị nghẽn sẽ làm nghẽn cả lần training phân tán.

## Vì sao
- 2025: một cluster "soft-production", đang dựng thêm vài cluster. Cluster NVMe là hệ lưu trữ bền có throughput cao nhất ở HRT; cluster HDD cho chi phí/GB thấp nhất. Theo HRT, researcher không còn phải để ý quota.

## Bài học cho SWE
- Ở quy mô hàng trăm PB, tự xây có thể rẻ hơn mua, nhưng chỉ khả thi khi bám prior art và cắt yêu cầu xuống tối thiểu (append-only).
- Cô lập bằng cách chia hệ riêng cho từng tenant để lại tài nguyên chết; một hệ lớn dùng chung cần cơ chế cô lập bên trong.
- Đặt một proxy layer trước kho metadata để giữ quyền thay đổi về sau.
- Đo latency phía client bằng prober riêng, vì metric từ client thật bị nhiễu bởi host ồn.

## Liên quan
- [[object-storage-va-file-system]]
- [[janestreet-2026-fuse-storage-backend]] (Jane Street tự làm Depot) · [[hrt-2026-research-bandwidth]] · [[dropbox-2019-magic-pocket-cold-storage]]
- [[nghien-cuu-dinh-luong-va-backtest]] · [[tach-compute-va-storage]] · [[multi-tenancy-va-co-lap-tenant]] · [[chi-phi-ha-tang]]
