---
type: "source"
company: "Meta"
year: 2024
year_note: "Ngày đăng 2024-12-10 (trong URL); unify ranking Reels và Watch ship tháng 8/2024. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 67)."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.fb.com/2024/12/10/video-engineering/inside-facebooks-video-delivery-system/"
tags: "Video delivery, Reels, Watch, Video unification, GraphQL, TAO, Prefetch, Head load, Tail load, Dynamic pagination, Real-time ranking"
concepts: ["realtime-va-fan-out", "kien-truc-frontend", "migration-khong-downtime"]
fulltext: true
---
# Inside Facebook’s video delivery system (2024)

**[[meta]] · 2024 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2024/12/10/video-engineering/inside-facebooks-video-delivery-system/)

> Số liệu là theo Meta, năm 2024. "Facebook" ở đây là tên app.

## Bối cảnh
- Video trên app Facebook đi qua ba system: ranking (RecSys), server (WWW, chứa business logic: phân trang, dedupe, thu signal, cache, throttle) và mobile (FB4A, FBiOS).
- Watch và Reels từng có UI, client layer, server layer và ranking riêng. Cải tiến không dùng chung được, creator phải làm hai loại nội dung, advertiser làm hai loại quảng cáo.
- Một lần thử trước đó chỉ hiện đại hoá UI của Watch mà chưa gộp hạ tầng nên chậm, và nhận ra quá muộn rằng ranking là phần quyết định.

## Thay đổi chính
**Gộp theo thứ tự, mỗi bước khoảng một năm:**
1. **Server, iOS, Android** gộp hai data model và hai kiến trúc thành một, UI giữ nguyên. Phải audit hàng trăm feature, giữ hàng trăm tham số logging, và chọn thời điểm chuyển khoảng 50 product engineer sang stack mới.
2. **UI**: trải nghiệm VOD chuyển sang UI immersive của Reels sau hàng trăm test.
3. **Ranking** (ship tháng 8/2024): một content pool chung cho video ngắn và dài, model bỏ bias theo độ dài video.
4. **Video tab** mới dùng UI Reels và ranking chung cho Reels, VOD dài và live.

**Vòng đời một request feed:**
1. **Client** gửi prefetch ngay sau khi app khởi động, head load khi vào màn hình, tail load khi cuộn nhưng chỉ khi pool trong memory còn từ ba video lấy từ network trở xuống; tail load mang theo signal của user.
2. **Server** đi qua GraphQL, video delivery stack (đọc từ feed, TAO, cache), rồi Feed stack chung; ở đây có throttle khi capacity căng hoặc lúc disaster recovery, cache kết quả ranking và gom input cho model.
3. **Ranking** là service thực thi theo graph: retrieval, filter, xếp point-wise rồi list-wise, kiểm soát độ đa dạng; elastic ranking chọn biến thể query theo load.
4. **Server** load entity từ TAO, chạy privacy check (logic nằm ở server, ranking không chạy được) rồi để GraphQL materialize field.
5. **Client** xếp pool theo sort key do ranking cấp, rồi prefetch media khi thêm video vào pool.

**Dynamic pagination**: ranking quyết định page size theo từng người (tin chắc thì trả nhiều, người mới thì trả ít), còn hợp đồng server–client là page size cố định nhỏ nhất.

## Vì sao
- Ranking dựa vào signal từ UI. Nút Like nằm ở vị trí khác nhau trên Reels và Watch nên cùng một signal mang context khác nhau; vì vậy phải gộp UI trước rồi mới gộp ranking.
- Client chỉ sắp theo sort key của ranking, vì ranking có cơ chế đề xuất phức tạp hơn nhiều so với client, và cách này giữ ưu tiên cho nội dung mới.
- Prefetch và head load chạy song song, cái nào về trước thì hiện cái đó, chậm cả hai thì hiện cache: chờ lâu thì người dùng bỏ đi, hiện cache ngay thì nội dung đầu tiên có thể đã cũ.
- Signal real time chỉ giúp nếu snapshot signal giữa hai request khác nhau; signal được gửi qua pipeline async hoặc đính vào tail load kế tiếp.
- Cái giá theo bài: fetch thường xuyên làm tăng chi phí capacity, fetch ít thì phục vụ nội dung cũ; privacy check và materialization chiếm phần đáng kể CPU toàn cầu của data center.

## Bài học cho SWE
- Khi gộp hai sản phẩm có ranking riêng, gộp data model và UI trước rồi mới gộp ranking, vì cùng một signal ở hai UI khác nhau mang nghĩa khác nhau với model.
- Khi một tầng phía sau biết rõ nhu cầu hơn, để nó quyết định kích thước trang nhưng giữ hợp đồng cố định với client, vì client giữ được hành vi fetch ổn định trong khi capacity vẫn chỉnh được.
- Khi gộp stack trong lúc team cũ vẫn ra tính năng, chọn sớm một mốc chuyển người, vì chuyển muộn thì phải port thêm tính năng, chuyển sớm thì team không đạt mục tiêu và core infra bị xáo trộn.

## Liên quan
- [[realtime-va-fan-out]] · [[kien-truc-frontend]] · [[migration-khong-downtime]]
- [[meta-2013-tao]] · [[meta-2023-facebook-ios-architecture]] · [[meta-2023-instagram-explore]]
