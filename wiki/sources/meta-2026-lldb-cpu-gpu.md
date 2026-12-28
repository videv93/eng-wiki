---
type: "source"
company: "Meta"
year: 2026
year_note: "Ngày đăng 2026-11-09 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 82, bài mới sau khi dựng queue)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "3. Hạ tầng phát triển"
url: "https://engineering.fb.com/2026/11/09/developer-tools/extending-lldb-to-debug-applications-that-span-cpus-and-gpus/"
tags: "LLDB, lldb-server, Debugger, GPU, Plugin, Core dump"
concepts: ["observability-va-monitoring"]
fulltext: true
---
# Mở rộng LLDB để debug ứng dụng chạy cả CPU và GPU (Meta, 2026)

**[[meta]] · 2026 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2026/11/09/developer-tools/extending-lldb-to-debug-applications-that-span-cpus-and-gpus/)

> Theo Meta, 2026. Phần lớn framework đã upstream vào LLVM.

## Bối cảnh
Bug qua ranh giới CPU–GPU cần nhìn cả hai, nhưng hai bên khác instruction set, register, address space, mô hình thực thi. Debugger của từng hãng (ROCgdb, CUDA-GDB) phải tự làm lại phần chung.

## Thay đổi chính
- Interface plugin trong lldb-server: backend của hãng dịch debugging API sang khái niệm LLDB.
- CPU và accelerator là hai target riêng trong cùng một session.
- Plugin đặt breakpoint nội bộ trong host để biết lúc runtime sẵn sàng, rồi LLDB tạo target thứ hai.
- Mock plugin cho test suite chạy không cần hardware; có hỗ trợ GPU core dump.

## Vì sao
Nhét mọi thứ vào một process giả khiến mọi thao tác phải hỏi đang ở CPU hay GPU, và ép một memory map trong khi cùng địa chỉ 0x1000 có thể là hai chỗ khác nhau. Tách target giữ lớp chung ổn định; ứng dụng chỉ dùng CPU đi path cũ, không thêm overhead.

## Cái giá
Mỗi hãng vẫn phải tự viết và bảo trì phần đặc thù hardware.

## Bài học cho SWE
- Khi hai môi trường khác nhau về bản chất thì mô hình hoá thành hai đối tượng trong một UI (vì gộp lại đẩy điều kiện vào mọi thao tác).

## Liên quan
- [[observability-va-monitoring]]
- [[meta-2021-reverse-debugging]] · [[meta-2026-tlx-gpu-compiler]]
