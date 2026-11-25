---
type: "source"
company: "Meta"
year: 2014
year_note: "Ngày đăng 2014-10-01 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 72, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2014/10/01/core-infra/facebook-configuration-management-community-and-open-source/"
tags: "Chef, Configuration management, Cookbook, Data-driven API, Idempotent, Grocery Delivery, Taste Tester"
concepts: ["tu-dong-hoa-van-hanh"]
fulltext: true
---
# Facebook, configuration management, community, and open source (2014)

**[[meta]] · 2014 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2014/10/01/core-infra/facebook-configuration-management-community-and-open-source/)

> Theo Facebook, 2014. Bài vừa giải thích cách viết cookbook Chef của Facebook vừa thông báo open source cookbook mẫu và hai tool; phần thông báo chỉ tóm một dòng.

## Bối cảnh
- Facebook quản lý hàng trăm nghìn server và đã vượt khỏi hệ configuration management cũ. Yêu cầu: mọi engineer đổi được mọi thứ trên hệ mình sở hữu qua API dạng dữ liệu đơn giản, scale theo hạ tầng, và team sở hữu hệ thống càng nhỏ càng tốt. Lõi của framework mới là Chef, nhưng dùng theo cách riêng.
- Theo bài, cookbook cộng đồng thường rơi vào một trong hai cực: mỗi tham số một biến riêng nên hoặc thiếu quyền kiểm soát, hoặc có hàng trăm biến, phức tạp hơn chính file config.

## Thay đổi chính
- **Config file thành một cấu trúc dữ liệu.** Template không liệt kê từng key mà duyệt một hash (`node[...]['config_file']`) và in ra mọi cặp key/value. Bản mới của phần mềm thêm tham số thì cookbook không phải đổi; user đặt được bất kỳ dòng nào file config chấp nhận. Cùng cách áp cho file INI (`my.cnf`, có section và key không value), file JSON, VirtualHost của Apache có section con.
- **Validation tách khỏi template.** Kiểm key bắt buộc và điền default không biết trước (ví dụ `ServerAdmin` suy từ `ServerName`) chạy trong `whyrun_safe_ruby_block` trước template, vì template báo lỗi kém và khó debug. Chef không có nhiệm vụ kiểm config hợp lệ đầy đủ (không viết lại configtest của Apache).
- **Quản lý cả file như một hệ idempotent**, không sửa từng dòng, nên config thừa tự bị dọn.
- **Tool:** Grocery Delivery giữ Chef server sync với repo source (git/svn), nhờ vậy Chef server là máy ephemeral, mất hay thay lúc nào cũng được. Taste Tester (viết lại chef_test trên Chef Zero) để test thay đổi. Cả hai và hai cookbook mẫu được open source.

## Vì sao
- API là chính định dạng file config: thứ gì ghi được vào file thì ghi được vào hash, nên dễ hiểu, dễ viết tài liệu và gần như không phải bảo trì khi phần mềm đổi tham số. Bài không nêu số liệu về quy mô team, tốc độ thay đổi hay incident trước và sau khi đổi.

## Bài học cho SWE
- Khi viết lớp tự động hoá cho config của phần mềm bên thứ ba, nhận cả cấu trúc config dưới dạng dữ liệu thay vì mỗi tham số một biến, vì danh sách tham số của phần mềm đổi theo phiên bản còn định dạng file thì hiếm khi đổi.
- Khi một server điều phối config có thể chết, lấy repo làm source of truth và sync server từ đó, vì server khi ấy thay được như máy ephemeral.

## Liên quan
- [[tu-dong-hoa-van-hanh]]
- [[meta-2013-windex-provisioning]] · [[meta-2011-fbar-tu-sua-loi]]
