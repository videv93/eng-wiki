---
type: "source"
company: "SoundCloud"
year: 2021
year_note: "Bài không hiện ngày ở bản hiện tại; bản Wayback 2021-08-20 ghi ngày đăng August 20th, 2021. Mốc trong bài: Tracks VAS 2019, refactor Public API 2020."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki   # sheet "Roadmap đọc" không có stage/difficulty
roadmap: "1. Bức tranh tổng thể"
url: "https://developers.soundcloud.com/blog/service-architecture-2"
tags: "Microservices, DDD, Aggregate, Phân quyền"
concepts: ["monolith-va-microservices", "nen-tang-noi-bo-cho-service", "migration-khong-downtime", "xac-thuc-va-phan-quyen", "api-gateway-va-bff"]
fulltext: true
---
# Service Architecture at SoundCloud — Part 2: Value-Added Services

**[[soundcloud]] · 2021 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://developers.soundcloud.com/blog/service-architecture-2)

> Phần 2 của series 3 phần. Phần 1: [[soundcloud-2021-bff]]; phần 3: [[soundcloud-2021-domain-gateway]].

## Bối cảnh
- Sau nhiều năm dùng BFF, logic nghiệp vụ và **phân quyền** bị nhân bản ở từng BFF và lệch nhau ([[soundcloud-2021-bff]]). Với SoundCloud, lộ track riêng tư hoặc chưa phát hành là kịch bản tệ nhất.
- Kiến trúc có ba tầng:
  - **Edge**: các BFF;
  - **Value Added**: ghép dữ liệu từ service khác thành trải nghiệm;
  - **Foundation**: khối xây dựng mức thấp cho một domain.

## Thay đổi chính
- **Value-Added Service (VAS)**: service nghiệp vụ trả về một **aggregate** (entity + value object, theo DDD), ví dụ track kèm metadata, transcoding, chính sách hiển thị. VAS không tự ghép metadata của entity khác: track chỉ giữ user ID của chủ sở hữu.
- BFF chỉ còn việc ánh xạ aggregate nội bộ sang representation cho client.
- **2019:** Tracks VAS là bản đầu tiên, dùng để kiểm chứng mô hình.
- **2020:** refactor Public API. Endpoint nằm rải giữa **Mothership** (monolith gốc, cửa chính vào DB) và Public API BFF. Track thì dễ vì đã có Tracks VAS. Playlist thì phải chọn: chép logic phân quyền sang thêm một BFF, hay dựng **Playlists VAS**. Họ chọn dựng VAS.
- **Các bước:**
  1. gom và ghi lại mọi biến thể logic playlist đang có ở các BFF, xin góp ý rồi mới viết service;
  2. unit test cho mọi kịch bản fetch/phân quyền, integration test cho format response;
  3. **chuyển hơn 50 endpoint playlist** của các BFF chính sang VAS, từng endpoint một, **so sánh response giữa hai bản cài đặt**. Bước này mất thời gian hơn cả viết service.
- VAS gọi VAS được (thêm track vào playlist thì Playlists VAS hỏi Tracks VAS xem track có được thấy không), nhưng phải tách để không có circular dependency.

## Vì sao (theo SoundCloud)
- Hết code trùng lặp ở các BFF; tối ưu và refactor ở một chỗ.
- Logic phân quyền nằm trong một codebase nên audit được.
- **Đánh đổi:**
  - thêm một service thì thêm chi phí node, monitoring, on-call;
  - thêm một network round-trip.
- Họ cân nhắc làm VAS thành **thư viện link vào lúc build** (như JVMKit trước đây) nhưng bỏ, vì mỗi service có thể dùng một phiên bản khác nhau và dẫn tới diamond dependency.
- Contract bằng IDL qua Twinagle (Twirp trên Finagle) giúp đổi VAS an toàn hơn.

## Bài học cho SWE
- Khi entity lõi bị tách thành nhiều microservice, cần **một điểm vào chuẩn cho mỗi aggregate**, nhất là cho phân quyền. Nếu không, mỗi client sẽ tự ghép và tự phân quyền.
- Service dùng chung thay vì thư viện dùng chung: đổi version skew lấy một network hop.
- Migrate endpoint từng cái, so response cũ/mới: cùng tinh thần shadow/parallel run như [[grab-2016-rails-sang-go]] và [[zalando-2021-parallel-run]].
- Phần 3 kể chuyện VAS phình to và tách thành gateway theo domain: [[soundcloud-2021-domain-gateway]].

## Liên quan
- [[monolith-va-microservices]]
- [[nen-tang-noi-bo-cho-service]]
- [[migration-khong-downtime]]
- [[xac-thuc-va-phan-quyen]]
- [[api-gateway-va-bff]]
