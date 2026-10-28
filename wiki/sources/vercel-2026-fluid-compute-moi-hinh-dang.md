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
- Theo Vercel, mỗi loại workload (build, function, sandbox) trước đây cần một primitive riêng; họ gộp thành **một hệ thống** tên Fluid. Quy mô theo bài: hơn 15 triệu build mỗi ngày, 25 triệu sandbox mỗi tuần, một nghìn tỉ request mỗi tháng.

## Thay đổi chính
- **Ba lớp:** **Hive** cấp VM cô lập (thường đã warm, multi-tenant) với một control-plane API cho mọi sản phẩm; **Fluid images** chuyển image sang định dạng snapshot để *resume* thay vì boot, nên máy tuỳ biến sẵn sàng trong mili giây; **Vercel Drives** là lưu trữ bền đi theo workload (private beta cho sandbox).
- **Hình dạng workload:** build cần máy lớn, function là I/O nên dùng VM nhỏ nạp code khi request đến; nhiều request dùng chung một instance, tính tiền theo CPU đang chạy chứ không theo lúc chờ DB hay model.
- Chỉ một lớp compute nên cải thiện boot, cô lập, lập lịch hay cache lan ra mọi sản phẩm.

## Bài học cho SWE
- Một lớp hạ tầng chung tránh tối ưu lặp ba lần, nhưng cần control plane đủ tổng quát.
- State sống lâu hơn compute là điều kiện để dựng và huỷ máy liên tục như agent đòi hỏi.

## Liên quan
- [[vercel-2026-sandbox-network-boundary]] · [[neon-2026-restore-theo-branch]] · [[flyio-2023-fly-kubernetes]]
- [[tach-compute-va-storage]] · [[multi-tenancy-va-co-lap-tenant]] · [[chi-phi-ha-tang]]
