---
type: "source"
company: "Netflix"
year: 2017
year_note: "Năm theo bản Wayback sớm nhất (2017-07-16)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://netflixtechblog.com/content-popularity-for-open-connect-b86d56f613b"
tags: "CDN, Open Connect, Popularity, Consistent hashing, Replication"
concepts: ["data-placement-va-locality", "cache-va-invalidation", "cdn-va-edge"]
fulltext: true
---
# Netflix đặt phim trên CDN theo độ phổ biến của từng file (Netflix, 2017)

**[[netflix]] · 2017 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://netflixtechblog.com/content-popularity-for-open-connect-b86d56f613b)

> Theo Netflix, 2017.

## Bối cảnh
CDN của Netflix có server đặt trong data center của nhà mạng, gần người xem. Đĩa ở đó không chứa hết catalog, nên phải chọn file nào được ở gần. Một tập phim cũng không phải một file: một tập The Crown có khoảng **1.200 file** cho các định dạng, bitrate và ngôn ngữ.

## Độ phổ biến quyết định ba việc
- **Ở gần hay ở xa:** cluster gần người xem chỉ giữ phần được xem nhiều nhất.
- **Loại server:** file hot vào server có throughput cao, phần còn lại vào server có đĩa lớn.
- **Số bản copy trong cluster:** gần tỉ lệ với độ phổ biến.

## Vì sao cần nhiều bản copy
File hot được giữ trong RAM nên đĩa không phải bottleneck. Lý do là **chênh lệch tải**: consistent hashing rải file khá đều, nhưng vài file rất lớn về traffic vẫn làm lệch. Chia một file thành nhiều bản giống như đập đá tảng thành sỏi, dễ rải đều hơn. Các server cùng đầy một lúc thì cả cluster phục vụ được nhiều nhất. Nhiều bản cũng giữ traffic ở lại cluster khi một server hỏng.

## Xếp hạng theo phim hay theo file
Xếp theo phim thì mọi file của một lượt xem nằm chung một server, nhưng phải giữ cả bitrate ít ai dùng. Năm 2016 Netflix chuyển phần lớn cluster sang xếp theo **file**, đạt cùng hiệu quả cache với **50% dung lượng**.

## Dự đoán
Dữ liệu được đẩy xuống trước, vào giờ thấp điểm, nên phải đoán ngày mai xem gì. Netflix làm mượt lịch sử nhiều ngày; chạy theo riêng hôm qua sẽ khiến nội dung bị thay liên tục. Phim mới chưa có lịch sử thì dùng dự báo bên ngoài, mức quảng bá, đôi khi người ghim tay.

## Cái giá
Xếp theo file bỏ bảo đảm một lượt xem chỉ cần một server. Phim hạng giữa được copy dư để phòng khi bỗng nổi tiếng. Bài không nêu sai số của dự đoán.

## Bài học cho SWE
- Khi vài object chiếm phần lớn traffic thì tăng số bản của chúng (vì hash đều theo số object không có nghĩa là đều theo tải).
- Khi cache theo độ phổ biến thì xếp hạng ở đơn vị nhỏ nhất được đọc (vì gộp nhóm kéo theo phần ít dùng).

## Liên quan
- [[cdn-va-edge]]
- [[data-placement-va-locality]] · [[cache-va-invalidation]]
- [[meta-2018-akkio]] (đặt theo nơi truy cập thay vì độ phổ biến)
