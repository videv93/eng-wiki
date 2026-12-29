---
type: "source"
company: "Cloudflare"
year: 2018
year_note: "Ngày đăng 2018-01-18 (trên trang)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://blog.cloudflare.com/however-improbable-the-story-of-a-processor-bug/"
tags: "CPU erratum, Core dump, Microcode, Fleet, Debugging"
concepts: ["hardware-failure-va-data-corruption", "su-co-va-postmortem"]
fulltext: true
---
# Mỗi ngày một core dump vô lý: lỗi nằm ở CPU (Cloudflare, 2018)

**[[cloudflare]] · 2018 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://blog.cloudflare.com/however-improbable-the-story-of-a-processor-bug/)

> Theo Cloudflare, 2018, kể chuyện năm 2017.

## Bối cảnh
Sau vụ lộ dữ liệu Cloudbleed, Cloudflare đặt luật: **mọi crash đều phải điều tra**. Sửa vài bug thì số core dump giảm mạnh, nhưng vẫn còn khoảng một cái mỗi ngày trên cả fleet.

Các core dump này có điểm chung là không thể xảy ra: trạng thái ghi lại mâu thuẫn với chính mã máy đang chạy.

## Vì sao khó tìm
Tính trên một server, lỗi chỉ xảy ra khoảng mười năm một lần. Không máy nào bị hai lần, nên không thể thử đổi từng yếu tố rồi chờ xem. Chỉ vì fleet lớn mà ngày nào cũng gặp.

## Loại dần
1. **Bộ nhớ:** server dùng ECC, và log lỗi bộ nhớ không khớp với các core dump.
2. **Kernel ghi sai core dump:** log segfault của kernel khớp với core dump.
3. **Bug quản lý bộ nhớ trong kernel:** đọc code và tìm báo cáo, không thấy.
4. **Dòng máy:** mọi core dump lạ đều đến từ server dùng Xeon E5-2650 v4.

Dòng này chiếm khoảng **một phần ba** fleet và có ở nhiều data center, nên nhìn qua thì lỗi có vẻ rải đều.

Tài liệu lỗi của Intel cho dòng đó liệt kê 85 mục. Mục BDF76, liên quan Hyper-Threading, mô tả hành vi không đoán trước được và đã có microcode sửa.

## Kiểm chứng
Cloudflare cập nhật BIOS cho cả nhóm máy. Vì lỗi quá hiếm, phải cập nhật xong phần lớn rồi chờ vài tuần mới biết. Core dump lạ hết hẳn.

## Cái giá
Nhiều tuần điều tra cho một lỗi gần như không ảnh hưởng khách. Đổi lại, crash còn lại giờ chắc chắn là bug của mình, không ai còn cớ bỏ qua.

## Bài học cho SWE
- Khi lỗi rải đều trên fleet thì nhóm theo mọi thuộc tính phần cứng, gồm cả model CPU (vì nhóm lớn trông giống ngẫu nhiên).
- Khi nghi phần cứng thì đọc danh sách erratum của nhà sản xuất (vì lỗi có thể đã được biết và đã có bản vá).

## Liên quan
- [[hardware-failure-va-data-corruption]] · [[su-co-va-postmortem]]
- [[meta-2021-silent-data-corruption]] (CPU tính sai mà không crash)
