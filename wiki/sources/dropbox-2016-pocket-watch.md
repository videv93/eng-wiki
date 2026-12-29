---
type: "source"
company: "Dropbox"
year: 2016
year_note: "Ngày đăng 2016-07-06 (trên trang)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://dropbox.tech/infrastructure/pocket-watch"
tags: "Magic Pocket, Data verification, Disk scrubbing, Durability, Fault injection"
concepts: ["hardware-failure-va-data-corruption", "kiem-thu-do-tin-cay"]
fulltext: true
---
# Magic Pocket: hơn nửa tải đĩa là để tự kiểm tra (Dropbox, 2016)

**[[dropbox]] · 2016 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://dropbox.tech/infrastructure/pocket-watch)

> Theo Dropbox, 2016.

## Bối cảnh
Tính theo tỉ lệ hỏng đĩa, Magic Pocket bền tới **27 số 9**. Dropbox không tin con số đó, vì mô hình chỉ biết đĩa hỏng ngẫu nhiên. Thứ làm mất dữ liệu thật là bug, thao tác nhầm và config sai.

Vì vậy họ chạy một chồng verifier liên tục, chiếm **hơn 50%** tải trên đĩa và database.

## Mỗi verifier tìm một kiểu sai
- **Disk Scrubber:** đọc lại toàn bộ đĩa mỗi 1–2 tuần và so checksum. Hỏng thì tự replicate lại.
- **Metadata Scanner:** đi hết index trong khoảng một tuần, một triệu block mỗi giây, hỏi storage node xem block có thật ở đó không.
- **Trash Inspector:** dữ liệu bị xoá chỉ được chuyển vào thùng rác; phải chứng minh từng block đã dời đi hoặc đáng xoá, rồi chờ thêm một ngày.
- **Extent Referee:** canh mọi lệnh xoá trên filesystem, báo động nếu nó không qua bước trên.
- **Storage Watcher:** lấy mẫu 1% block mới, đọc lại sau một phút, giờ, ngày, tuần, tháng.
- **Cross-zone Verifier:** đi từ danh sách file của người dùng, xem kho có đủ không.

## Vì sao quét liên tục
Đĩa hỏng được phát hiện thì sửa trong chưa tới một giờ. Đĩa hỏng âm thầm có thể nằm đó nhiều tháng, và trong thời gian ấy chỉ cần thêm đĩa khác hỏng là mất dữ liệu.

## Ai kiểm verifier
- Storage Watcher do người **không** xây kho viết, để không lặp lại cùng một hiểu lầm.
- Biểu đồ lỗi luôn là đường 0, nên không biết verifier có chạy đúng không. Một kỹ sư được phép lén làm hỏng dữ liệu ở staging. Mọi lỗi đều được tìm ra, trừ hai lỗi hệ thống đã tự sửa trước.

## Dùng cho release
Code mới phải chạy ít nhất một tuần ở staging, cỡ hàng chục petabyte, dưới cùng các verifier, rồi mới lên từng zone.

## Cái giá
Nửa năng lực đĩa và rất nhiều công viết verifier. Dropbox coi đó là thứ giúp họ đổi code nhanh hơn.

## Bài học cho SWE
- Khi hứa về độ bền thì đo thời gian phát hiện hỏng (vì replica chỉ cứu được khi biết để sửa).
- Khi một phép kiểm luôn xanh thì cố ý gây lỗi (vì không có cách nào khác phân biệt nó với phép kiểm đã chết).

## Liên quan
- [[hardware-failure-va-data-corruption]] · [[kiem-thu-do-tin-cay]]
- [[dropbox-2016-magic-pocket]] (kiến trúc của kho này) · [[meta-2014-hdfs-raid]]
