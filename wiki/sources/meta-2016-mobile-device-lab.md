---
type: "source"
company: "Meta"
year: 2016
year_note: "Ngày đăng 2016-07-13 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 74, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "4. Hạ tầng & vận hành"
url: "https://engineering.fb.com/2016/07/13/android/the-mobile-device-lab-at-the-prineville-data-center/"
tags: "Mobile device lab, CT-Scan, On-device testing, Prineville, EMI, Wi-Fi, Chef, Package management, Performance regression"
concepts: ["ci-va-build-quy-mo-lon", "tu-dong-hoa-van-hanh"]
fulltext: true
---
# The mobile device lab at the Prineville data center (2016)

**[[meta]] · 2016 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2016/07/13/android/the-mobile-device-lab-at-the-prineville-data-center/)

> Theo Facebook, 2016. Số liệu là theo Facebook. Dịch vụ chạy test là CT-Scan: [[meta-2015-ct-scan-mobile-performance]].

## Bối cảnh
- App Facebook nhận hàng nghìn thay đổi mỗi tuần, dễ vô tình tăng data, memory hay battery. CT-Scan (2015) build mỗi commit rồi chạy test hiệu năng; ban đầu mỗi kỹ sư chạy CT-Scan trên một thiết bị đặt ở bàn làm việc, trong khi phủ các tổ hợp phần cứng, OS và network cần hơn 2.000 thiết bị.
- Team nhỏ trong Production Engineering chọn test trên máy thật thay vì simulator, vì simulator kiểm được hành vi đúng nhưng không bắt được regression hiệu năng 1%.

## Thay đổi chính
1. **Ba bản thử ở Menlo Park:** "sled" kim loại làm mất hết Wi-Fi; "gondola" bằng nhựa chạy 100 máy nhưng rối cáp USB; "slatwall" chiếm cả phòng cho 240 máy. Đủ 2.000 máy thì trong một năm cần chín phòng như vậy, nên lab dời vào data center Prineville.
2. **Rack tự thiết kế làm EMI chamber:** mỗi rack có 8 Mac Mini (mỗi máy 4 iPhone) hoặc 4 server OCP Leopard (mỗi máy 8 Android), tổng 32 điện thoại, một wireless access point (WAP) riêng và camera quay màn hình để kỹ sư xem từ xa.
3. **Cách ly giữa các rack:** lý thuyết cần suy hao 100 dB để máy không bắt Wi-Fi rack bên cạnh; vỏ EMI đầu tiên lọt sóng. Team nối đất vỏ, dán băng đồng, thêm foam và bộ lọc 100 dBm cho điện, USB, ethernet, đạt 122 dB giữa hai rack.
4. **Package management và Chef** thay host cấu hình tay, giữ cùng phiên bản tool và trạng thái trên mọi host. Chef cũng thay phần Python tự viết quản lý trạng thái điện thoại: sửa được thì tự sửa; không thì Chef run fail, log tập trung, alarm lên dashboard và tạo ticket cho team tech tại chỗ.

Cái giá: mật độ bị giới hạn. Một WAP chạy được tới 64 máy với 500 kbps mỗi máy, nhưng điện thoại phải cách WAP 4 foot và một Mac Mini khó kéo quá 4 iPhone, nên rack dừng ở 32 máy. iOS vẫn cần quy trình tay 20 bước để đưa máy về đúng trạng thái.

## Vì sao
- Rack cách ly cho môi trường ổn định, nên test tin cậy và lặp lại được. Host cấu hình tay lệch nhau làm lỗi xuất hiện trên host này mà không trên host khác; cấu hình đồng nhất loại host khỏi diện nghi vấn, nên dễ tin lỗi nằm ở thiết bị. Chef được chọn cho điện thoại vì phía server đã dùng và đa số kỹ sư quen.
- Đến 2016 lab có khoảng 60 rack; team nhắm 64 máy mỗi rack, giảm thủ tục iOS còn một bước (chấp nhận trust dialog) và hỗ trợ WebDriver cho team không hợp mô hình CT-Scan.

## Bài học cho SWE
- Khi cần bắt regression hiệu năng nhỏ (cỡ 1%) thì test trên thiết bị thật trong môi trường được cách ly (vì simulator chỉ kiểm hành vi, và nhiễu Wi-Fi giữa rack làm kết quả không lặp lại được).
- Khi một fleet test cho kết quả lúc được lúc không thì đưa host về cấu hình đồng nhất bằng package management và config management trước (vì host cấu hình tay làm lỗi xuất hiện trên host này mà không trên host khác).

## Liên quan
- [[ci-va-build-quy-mo-lon]] · [[tu-dong-hoa-van-hanh]]
- [[meta-2015-ct-scan-mobile-performance]] · [[meta-2014-configuration-management-chef]] · [[meta-2011-data-center-prineville]]
