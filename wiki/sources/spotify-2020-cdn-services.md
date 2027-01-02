---
type: "source"
company: "Spotify"
year: 2020
year_note: "Ngày đăng 2020-02-24 (trong URL)."
stage: "3. Quy mô lớn"
difficulty: "Dễ"
assessed_by: wiki
roadmap: "4. Hạ tầng & vận hành"
url: "https://labs.spotify.com/2020/02/24/how-spotify-aligned-cdn-services-for-a-lightning-fast-streaming-experience/"
tags: "CDN, Fastly, VCL, Self-service"
concepts: ["cdn-va-edge", "nen-tang-noi-bo-cho-service"]
fulltext: true
---
# Gom CDN về một mối mà không bắt team nào phải theo (Spotify, 2020)

**[[spotify]] · 2020 · 3. Quy mô lớn · Độ khó: Dễ** — [bài gốc](https://labs.spotify.com/2020/02/24/how-spotify-aligned-cdn-services-for-a-lightning-fast-streaming-experience/)

> Theo Spotify, 2020. Bài khen nhiều về Fastly, nhà cung cấp mà Spotify chọn.

## Bối cảnh
CDN cho audio chạy tốt. Phần còn lại, như ảnh và bản cập nhật client, thì mỗi squad tự lo: người mở bucket cho đọc công khai rồi gắn link vào code, người mượn service resize ảnh cho việc khác, người thừa kế endpoint mà không biết nó cấu hình ra sao.

## Thay đổi chính
Một squad CDN mới chuẩn hoá trên Fastly, và làm đường chung đủ dễ để team khác tự muốn vào:

1. Squad khai domain, origin, bucket trong một đoạn YAML ngắn.
2. Công cụ SquadCDN mở pull request, squad CDN review.
3. API của Fastly tạo service, còn logic ở edge (lỗi, redirect, token) viết bằng VCL.
4. Smoke test lấy một file không được cache, để chắc rằng request đi tới tận origin. Lỗi thì tự rollback.

Team đã có CDN riêng thấy chuyển là thêm việc. Squad CDN đổi lại bằng số đo, log, giám sát 24/7, và tự sửa code giúp họ.

## Những chỗ dễ sai
- **Bucket cho ghi:** nếu credential ở CDN có quyền ghi, người ngoài có thể `PUT` đè file.
- **Secret lộ** trong log và cấu hình. Spotify để secret ở kho riêng của Fastly, VCL chỉ nhắc tên biến.
- **Hết hạn mức API:** gọi quá nhiều cùng lúc làm deploy fail.
- **Làm việc nhỏ trước:** sau vài service phụ, họ nhận ra phải chuyển phần quan trọng (audio, ảnh bìa) sớm, và nhờ đó tìm ra lỗi trong pipeline của chính mình.

## Kết quả
Hơn 60 squad (trên 20% khối R&D) và hơn 80 service dùng đường chung. Bài không nêu chi phí hay số đo hiệu năng trước và sau.

## Bài học cho SWE
- Khi chuẩn hoá trong công ty mà team tự quyết thì làm đường chung ít việc hơn đường riêng (vì không ai dùng thứ tốn công).
- Khi kiểm tra CDN sau deploy thì gọi một file không cache (vì cache hit có thể che một origin đang hỏng).

## Liên quan
- [[cdn-va-edge]]
- [[nen-tang-noi-bo-cho-service]]
- [[shopify-2022-mobius-unified-edge]] · [[stackoverflow-2017-https]] (cũng chọn Fastly vì VCL)
