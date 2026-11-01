---
type: "source"
company: "Alibaba"
year: 2023
year_note: "Ngày đăng 2023-01-16 (trong URL); kể kết quả tới Double 11 năm 2022."
stage: "4. Điều chỉnh"
difficulty: "Dễ"
assessed_by: wiki
roadmap: "4. Hành trình tiến hoá"
url: "https://dubbo.apache.org/en/blog/2023/01/16/alibaba-upgrades-dubbo3-to-fully-replace-hsf2/"
tags: "Dubbo3, HSF, RPC framework, Application-level service discovery, Triple protocol, Service mesh, Proxyless, Open source, Registry"
concepts: ["nen-tang-noi-bo-cho-service", "migration-khong-downtime"]
fulltext: true
---
# Alibaba Upgrades Dubbo3 to Fully Replace HSF2

**[[alibaba]] · 2023 · 4. Điều chỉnh · Độ khó: Dễ** — [bài gốc](https://dubbo.apache.org/en/blog/2023/01/16/alibaba-upgrades-dubbo3-to-fully-replace-hsf2/)

> Bài trên blog của dự án Apache Dubbo, giọng tổng kết/quảng bá, chủ yếu là danh sách kết quả; không có chi tiết cách chuyển. Mọi số liệu theo Alibaba.

## Bối cảnh
- Sau khi đưa toàn bộ lên cloud, Alibaba muốn stack microservice nội bộ chạy trên middleware open source thay cho framework RPC nội bộ **HSF** (và Dubbo2 ở Alibaba Cloud).

## Thay đổi chính
- Ứng dụng lõi của thương mại điện tử (giao dịch, gợi ý...) lên Dubbo3, thay HSF; dịp 618 và Double 11 năm 2022: **hơn 2.000 ứng dụng, 400.000 node** chạy Dubbo3.
- **Service discovery theo ứng dụng** (thay vì theo từng interface) chữa việc đẩy địa chỉ bị suy giảm lúc khuyến mãi đỉnh; mức dùng tài nguyên ở các chặng quan trọng tăng 40%.
- **Giao thức Triple** cho giao tiếp xuyên gateway, một số mảng chuyển sang streaming; giao tiếp giữa Alibaba và Ant qua Triple có latency (RT) giảm 50% so với HSF.
- **Ele.me** (đầu 2022) thay hệ microservice tự xây bằng Dubbo3: 2.000 ứng dụng, 150.000 instance; dữ liệu đăng ký/subscribe giảm 90%, lưu trữ của registry giảm 90%, bộ nhớ framework phía consumer giảm 50%; nối được với hệ thương mại điện tử và kiến trúc theo unit mà không cần proxy.
- DingTalk lên năm 2021 (Triple cho môi trường hybrid cloud); Alibaba Cloud đang chuyển từ Dubbo2; Cainiao bắt đầu nửa sau 2022.
- Hướng tiếp: luật điều phối traffic thống nhất, service mesh dạng thin SDK + proxyless, thử cân tải và rate limit thích ứng.

## Vì sao
- Đăng ký theo interface làm lượng dữ liệu registry tăng theo số interface × số instance; đổi đơn vị đăng ký sang ứng dụng là cách giảm tải registry ở quy mô hàng trăm nghìn node ([[nen-tang-noi-bo-cho-service]]).
- Dùng chung một framework open source thay cho nhiều hệ tự xây (HSF, hệ của Ele.me) giúp các công ty con nói chuyện được với nhau ([[migration-khong-downtime]]).

## Bài học cho SWE
- Ở quy mô lớn, chi phí của service discovery (đẩy địa chỉ) có thể thành bottleneck lúc đỉnh; xem lại đơn vị đăng ký.
- Hội tụ framework nội bộ về một chuẩn chung là dự án nhiều năm, đi qua từng công ty con.

## Liên quan
- [[eleme-2020-tien-hoa-he-thong-giao-dich]] · [[bytedance-2022-cloudwego-middleware]] · [[alibaba-2019-thap-ky-tien-hoa-database]]
- [[nen-tang-noi-bo-cho-service]] · [[migration-khong-downtime]]
