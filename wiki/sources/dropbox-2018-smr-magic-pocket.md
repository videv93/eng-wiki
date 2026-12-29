---
type: "source"
company: "Dropbox"
year: 2018
year_note: "Năm lấy từ danh sách nguồn; thân bài không ghi ngày."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://dropbox.tech/infrastructure/extending-magic-pocket-innovation-with-the-first-petabyte-scale-smr-drive-deployment"
tags: "SMR, Magic Pocket, Sequential write, Write cache, Hardware"
concepts: ["object-storage-va-file-system", "chi-phi-ha-tang"]
fulltext: true
---
# Đĩa SMR rẻ hơn nếu phần mềm chịu ghi tuần tự (Dropbox, 2018)

**[[dropbox]] · 2018 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://dropbox.tech/infrastructure/extending-magic-pocket-innovation-with-the-first-petabyte-scale-smr-drive-deployment)

> Số liệu là theo Dropbox.

## Bối cảnh
Đĩa SMR chồng các track lên nhau để chứa nhiều hơn với giá mỗi GB thấp hơn. Đổi lại, ghi vào một track sẽ xoá track kế bên, nên phần lớn đĩa chỉ nhận **ghi tuần tự**. Dropbox thêm hàng trăm petabyte bằng loại đĩa này, trong khi vẫn phải giữ latency ghi cho người dùng.

## Chọn loại SMR
- **Drive managed:** đĩa giả làm đĩa thường, tự gom rồi viết lại phía sau. Dễ dùng nhưng khó đoán hiệu năng.
- **Host aware:** host điều khiển được, đĩa vẫn chữa cháy khi host ghi sai.
- **Host managed:** host tự mở, ghi đầy và đóng từng vùng. Dropbox chọn loại này vì được kiểm soát nhiều nhất.

## Thay đổi chính
1. **Bỏ filesystem.** Mỗi đĩa có một daemon riêng, nói thẳng với đĩa, tự xếp dữ liệu và ưu tiên I/O.
2. **Chia theo kiểu ghi.** Metadata hay đổi nằm ở vùng nhỏ cho ghi ngẫu nhiên; block bất biến nằm ở vùng tuần tự. Metadata chỉ bằng 0,03% dữ liệu nên vừa chỗ.
3. **SSD nhận ghi của người dùng** rồi đẩy xuống SMR ở nền. Đẩy ngay từng ít một thì kém, nên họ đổi sang ghi từng batch 4–5 MB, tiện căn đúng biên 4 KB.
4. **Việc nền gom trong RAM** thay vì SSD, để SSD đỡ mòn, và luôn nhường I/O cho request của người dùng.
5. **Viết lại từ Go sang Rust** để tự quản bộ nhớ, phục vụ nhiều đĩa hơn mà không tốn thêm CPU và RAM.

## Phần cứng đổi theo
Khoảng 100 đĩa 14 TB cho 1,4 PB mỗi máy.
- Index của block nằm trong RAM; số block mỗi máy tăng 2,29 lần nên cần 96 GB.
- Bỏ RAID controller vì chỉ để lộ từng đĩa mà lại kéo theo firmware lỗi. Thời gian dựng máy từ 2 giờ còn 30 phút, nhưng mất write cache, nên mới cần SSD ở trên.
- Card network lên 50 Gbps. Máy chứa càng nhiều thì khi hỏng phải chép càng nhiều; Dropbox chỉ nhận failure domain lớn hơn nếu thời gian phục hồi còn trong SLA.

## Cái giá
Đường SATA của SSD đã bão hoà ngay ở thế hệ này. Một linh kiện nối đĩa không tương thích SMR, phải cùng nhà cung cấp viết firmware.

## Bài học cho SWE
- Khi phần cứng rẻ hơn kèm một ràng buộc thì xem dữ liệu có sẵn dạng hợp không (vì block bất biến vốn đã ghi được tuần tự).
- Khi tăng dung lượng mỗi máy thì tính lại network trước (vì bandwidth quyết định thời gian phục hồi).

## Liên quan
- [[object-storage-va-file-system]] · [[chi-phi-ha-tang]]
- [[dropbox-2022-magic-pocket-bo-ssd-cache]] (bốn năm sau bỏ chính SSD này) · [[dropbox-2023-smr-storage]] (nhìn lại sau bốn năm)
