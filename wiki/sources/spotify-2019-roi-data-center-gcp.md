---
type: "source"
company: "Spotify"
year: 2019
year_note: "Năm và tháng theo URL (2019/12); việc dời diễn ra 2015–2018. Phần 1 của loạt 2 bài."
stage: "3. Quy mô lớn"
difficulty: "Cơ bản"
assessed_by: wiki
roadmap: "3. Hệ phân tán & độ tin cậy"
url: "https://engineering.atspotify.com/2019/12/views-from-the-cloud-a-history-of-spotifys-journey-to-the-cloud-part-1-2"
tags: "GCP, Cloud migration, Lift and shift, Migration sprint"
concepts: ["cloud-migration", "migration-khong-downtime"]
fulltext: true
---
# Spotify đưa 100 team rời bốn data center trong ba năm (Spotify, 2019)

**[[spotify]] · 2019 · 3. Quy mô lớn · Độ khó: Cơ bản** — [bài gốc](https://engineering.atspotify.com/2019/12/views-from-the-cloud-a-history-of-spotifys-journey-to-the-cloud-part-1-2)

> Theo Spotify, 2019, lời kể của kiến trúc sư trưởng. Bài không nêu chi phí và không kể chỗ nào trục trặc.

## Bối cảnh
Đầu 2015, Spotify chạy khoảng 2.000 service, 20.000 lượt chạy data pipeline mỗi ngày và hơn 100 PB dữ liệu ở bốn vùng. Quy mô đã tới mức phải đầu tư lớn vào data center, việc không đem lại gì cho người nghe.

## Ba lựa chọn
- **Nhiều cloud:** ít bị khoá vào một nhà cung cấp, nhưng phải tự xây abstraction layer.
- **Hybrid:** hợp khi luật buộc giữ dữ liệu, hoặc có hệ thống không dời được. Spotify không có cả hai.
- **Một cloud, dời hết:** được chọn, với GCP.

## Cách dời
1. Google bổ sung tính năng Spotify thấy còn thiếu, như Shared VPC.
2. Hệ cấp máy làm region GCP trông giống data center, nên team deploy được cả hai nơi.
3. Service phục vụ người dùng đi trước, **lift and shift** toàn bộ. Data pipeline đi sau, team nào có thời gian thì viết lại.
4. Mỗi team dành trọn một **sprint hai tuần** chỉ để dời.

Khoảng sáu kỹ sư điều phối, có một bản đồ màu theo thời gian thực cho thấy phần nào đã xong. Tháng 5/2017 toàn bộ traffic đã sang GCP; data center đầu tiên đóng tháng 12/2017, ba cái còn lại trong 2018.

## Vì sao
Trong lúc dời, Spotify phải chạy hybrid, thứ họ coi là phức tạp và rủi ro. Lift and shift rút ngắn giai đoạn đó.

## Bài học cho SWE
- Khi giai đoạn chạy hai nơi là phần rủi ro nhất thì dời nguyên trạng trước, cải tiến sau (vì viết lại kéo dài đúng giai đoạn đó).

## Liên quan
- [[cloud-migration]] · [[migration-khong-downtime]]
- [[spotify-2023-fleet-management-phan-1]] (thay đổi hàng loạt service sau khi đã lên cloud)
