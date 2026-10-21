---
type: "source"
company: "Zillow"
year: 2026
year_note: "Bài ghi 'Written by Zillow on March 11, 2026' (datePublished trên zillow.com/news/); một trong ba bài về SkyTour (3/2026). Blog zillow.com/tech/ đã chuyển sang zillow.com/news/, site chặn crawler (PerimeterX) và Wayback không có bản đọc được; đọc toàn văn qua trình duyệt 2026-10-21."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "4. Chuyên sâu & xu hướng mới"
url: "https://www.zillow.com/news/skytour-ai-engine-drone-footage-immersive-3d/"
tags: "SkyTour, drone footage, frame selection, Structure-from-Motion, COLMAP, loop closure, geometric verification, Manhattan world alignment, GPS scale, 3D Gaussian Splatting, densify/prune, view cone, Metaflow on Kubernetes, GPU"
concepts: ["nen-tang-ml"]
fulltext: false
read_via: browser
---
# Inside SkyTour's AI engine: From drone footage to immersive 3D

**[[zillow]] · 2026 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://www.zillow.com/news/skytour-ai-engine-drone-footage-immersive-3d/)

## Bối cảnh
- SkyTour (ra 2025 cho listing Zillow Showcase): xem ngoại thất nhà từ mọi góc, dựng từ video drone thành cảnh 3D tương tác chạy trong trình duyệt.

## Thay đổi chính
- "Train" một cảnh: từ **hàng chục nghìn frame** chọn **dưới 1.000** cho cân bằng, dựng lại hình học và đường bay camera, xoay trục, rồi tối ưu mô hình **3D Gaussian Splatting** khoảng **1 triệu splat**.
- **SfM**: trích keypoint, ghép tương ứng; không ghép mọi cặp (quá đắt) mà dùng cửa sổ frame lân cận theo thời gian + tìm theo độ giống toàn cục để **khép vòng** khi đường bay quay lại; kiểm tra hình học loại cặp ghép sai (cửa sổ giống nhau, hoạ tiết lặp). **COLMAP** dựng dần, bundle adjustment định kỳ.
- Xoay hệ toạ độ theo giả định **Manhattan world**; lấy tỉ lệ thật từ **GPS của drone**.
- Tối ưu 3DGS bằng gradient descent qua renderer khả vi so với ảnh thật; tách splat ở vùng lỗi cao, bỏ splat gần trong suốt, định kỳ reset opacity.
- Tự tính "view cone" cho từng nhà (tâm, footprint, mặt đất, mặt tiền) bằng CV để người xem không xuyên tường.
- Chạy thành workflow **Metaflow**, mỗi bước trên **Kubernetes** với CPU/GPU cấp theo yêu cầu bước; logic 3DGS tách khỏi lớp orchestration. Chạy lặp lại trên **hàng nghìn** bất động sản.

## Vì sao
- Biến một kỹ thuật nghiên cứu thành pipeline production chạy tin cậy trên dữ liệu rất đa dạng cần tách logic mô hình khỏi orchestration và cấp tài nguyên theo bước ([[nen-tang-ml]]).

## Bài học cho SWE
- Pipeline CV nặng: giảm dữ liệu sớm (chọn frame) quan trọng ngang thuật toán.
- Lớp orchestration (Metaflow) riêng giúp thử lại từng bước và cấp GPU chỉ cho bước cần.

## Liên quan
- [[zillow-2020-on-device-stitching]] · [[zillow-2022-ml-model-serving]]
- [[nen-tang-ml]]
