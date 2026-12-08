---
type: "source"
company: "Meta"
year: 2020
year_note: "Ngày đăng 2020-11-11 (trong URL); bài research-in-brief tóm paper Twine ở OSDI 2020. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 65)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.fb.com/2020/11/11/data-center-engineering/twine-2/"
tags: "Twine, twshared, Cluster management, Control plane, TaskControl, Host profile, Shared infrastructure, Small machine, Total cost of ownership"
concepts: ["nen-tang-noi-bo-cho-service", "chi-phi-ha-tang"]
fulltext: true
---
# Building a ubiquitous shared infrastructure using Twine (2020)

**[[meta]] · 2020 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2020/11/11/data-center-engineering/twine-2/)

> Số liệu là "theo Facebook", năm 2020. Bài tóm ngắn paper OSDI 2020; chi tiết thiết kế nằm trong paper.

## Bối cảnh
- Mục tiêu năm 2020 của Twine ([[meta-2019-twine]]) là một shared infrastructure (twshared) nơi máy nào cũng chạy được workload nào, thay các pool máy riêng cho từng workload.

## Thay đổi chính
1. **Một control plane mỗi region** quản lý tới một triệu máy, không có khái niệm cluster; mọi component được shard và scale out độc lập, không cần federation layer.
2. **TaskControl API** cho ứng dụng quyết định thứ tự và thời điểm restart container, ví dụ ZooKeeper cập nhật follower trước, leader sau.
3. **Host profile** gói tuning phần cứng và OS (HugePages, CPU scheduling); hệ thống tự đổi profile khi chuyển máy giữa workload.
4. **Một loại máy compute nhỏ** (một CPU, 64 GB RAM) cho cả fleet.

## Vì sao
- Cluster gán tĩnh làm capacity bị kẹt; cluster manager không hỏi ứng dụng có thể restart đúng lúc replica đang được dựng.
- Kết quả: web tier tăng 11% throughput nhờ tune kernel; máy nhỏ tiết kiệm 18% điện và 17% total cost of ownership. Bài không nêu cái giá của mô hình này.

## Bài học cho SWE
- Khi hạ tầng chung phục vụ workload cần tuning riêng, đóng tuning thành profile hệ thống tự áp, vì máy vẫn dùng lại được cho workload khác.

## Liên quan
- [[nen-tang-noi-bo-cho-service]] · [[chi-phi-ha-tang]]
- [[meta-2019-twine]] · [[meta-2020-zookeeper-twine]] · [[meta-2020-shard-manager]]
