---
type: "source"
company: "Vercel"
year: 2026
year_note: "datePublished 2026-09-01 (JSON-LD trang vercel.com). Ngoài Roadmap đọc (sheet 'Tất cả bài'). Số liệu quy mô là của Vercel, tại thời điểm đăng."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "1. Bức tranh tổng thể"
url: "https://vercel.com/blog/fluid-compute-takes-any-shape"
tags: "Vercel, Fluid compute, Hive, Fluid images, VHS snapshot, Vercel Drives, microVM, sandbox, build, function, Active CPU pricing, compute và storage tách rời"
concepts: ["tach-compute-va-storage", "multi-tenancy-va-co-lap-tenant", "chi-phi-ha-tang"]
fulltext: true
---
# Compute that takes any shape

**[[vercel]] · 2026 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://vercel.com/blog/fluid-compute-takes-any-shape)

> Vercel vừa làm framework Next.js vừa bán nền tảng chạy nó; nhận định về sản phẩm của họ trong trang này đều là "theo Vercel". Bài giới thiệu kiến trúc mang tính quảng bá, ít số liệu kỹ thuật; mọi nhận định là của Vercel.

## Bối cảnh
- Theo Vercel, tốc độ lặp sản phẩm giờ bị chặn bởi tốc độ có máy phù hợp cho app hay agent; mỗi loại workload (build, function, sandbox) trước đây cần một primitive riêng. Họ gộp thành **một hệ thống** tên Fluid: builds chạy trước, rồi sandbox, rồi functions. Quy mô theo bài: hơn 15 triệu build mỗi ngày, 25 triệu sandbox mỗi tuần, một nghìn tỉ request mỗi tháng.

## Thay đổi chính
- **Ghép máy theo hình dạng workload:** build cần máy lớn (CPU/RAM), function là I/O nên dùng VM nhỏ nạp code khi request đến, sandbox cần cấu hình linh hoạt kèm Drive.
- **Ba lớp:** **Hive** (cấp VM cô lập, thường đã warm, multi-tenant, một control-plane API cho mọi sản phẩm); **Fluid images** (image tự chọn được chuyển sang định dạng snapshot VHS để *resume* thay vì boot, máy tuỳ biến sẵn sàng trong mili giây); **Vercel Drives** (lưu trữ bền đi theo workload, không kẹt trên đĩa một máy; private beta cho sandbox).
- **Fluid compute:** nhiều request dùng chung một instance; Active CPU pricing chỉ tính CPU lúc code chạy, không tính lúc chờ DB hay model.
- Chỉ có một lớp compute nên cải thiện boot, cô lập, lập lịch hay cache lan ra mọi sản phẩm.

## Bài học cho SWE
- Một lớp hạ tầng chung cho nhiều workload tránh tối ưu lặp ba lần, nhưng cần control plane đủ tổng quát.
- State sống lâu hơn compute (storage tách khỏi máy) là điều kiện để dựng và huỷ máy liên tục như agent đòi hỏi.

## Liên quan
- [[vercel-2026-sandbox-network-boundary]] · [[neon-2026-restore-theo-branch]] · [[flyio-2023-fly-kubernetes]]
- [[tach-compute-va-storage]] · [[multi-tenancy-va-co-lap-tenant]] · [[chi-phi-ha-tang]]
