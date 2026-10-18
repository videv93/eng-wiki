---
type: concept
name: Monolith và microservices — đi và quay lại
sources: [instagram-2011-what-powers-instagram, twitter-2013-tweets-per-second, uber-2015-soa, stackoverflow-2016-architecture, netflix-2016-cloud-migration, grab-2017-aws, grab-2018-grab-kit, segment-2018-goodbye-microservices, shopify-2019-modular-monolith, shopify-2020-monolith-state, uber-2020-doma, allegro-2015-tien-hoa-kien-truc, uber-2016-bai-hoc-2000-ky-su, linkedin-2017-multi-cluster-monolith, airbnb-2020-test-pipeline-soa, zalando-2021-parallel-run, soundcloud-2021-domain-gateway, airbnb-2025-du-lieu-da-san-pham, soundcloud-2021-bff, soundcloud-2021-value-added-services, linkedin-2018-search-federation, zalando-2025-event-driven-sang-api, eleme-2020-tien-hoa-he-thong-giao-dich, eleme-2020-giao-dich-phan-6, mercari-2019-giao-dich-thanh-toan, trivago-2018-tach-monitoring-monolith, google-2021-microservice-dependency, monzo-2022-deploy-100-lan-ngay, tinder-2022-api-gateway, medium-2018-microservice-architecture, dream11-2021-graphql-at-scale, linkedin-2014-galene, salesforce-2019-monitoring-microservices, netflix-2020-hexagonal]
---
# Monolith và microservices: đi và quay lại

## Bài toán
Lúc nào nên tách hệ thống thành nhiều service, và cái giá của việc đó là gì? Các nguồn hiện có cho thấy đây không phải đường một chiều.

## Diễn tiến theo thời gian
- **1999→2015 · Allegro:** bốn giai đoạn: tự viết cache, connection pool, search bằng C → framework tự chế trong cùng repo (code mới vẫn gọi code cũ) → "new platform" SOA nhưng chung frontend/backend (vẫn phải release đồng bộ) → microservices theo DDD (xoá hoặc viết lại hơn 1 triệu dòng trong một năm). [[allegro-2015-tien-hoa-kien-truc]]
- **2008→2016 · Netflix:** sau sự cố DB năm 2008, mất 7 năm lên AWS. Họ chọn **cloud-native thay vì lift-and-shift**: monolith → hàng trăm microservice, denormalize dữ liệu sang NoSQL, kèm đổi cách vận hành (continuous delivery, DevOps tự phục vụ). [[netflix-2016-cloud-migration]]
- **2010→2013 · Twitter:** monolith Rails ~200 kỹ sư cùng sửa. Họ tách thành service JVM theo các "danh từ lõi" (Tweet, timeline, user) cùng Finagle, Zipkin, Decider. Kết quả: số máy giảm 5–12 lần, >50 lượt deploy/tuần. Theo Twitter, tổ chức engineering được dựng lại để phản chiếu kiến trúc. [[twitter-2013-tweets-per-second]]
- **2011 · Instagram:** monolith Django stateless + Postgres + Redis + Memcached; việc nặng đẩy sang hàng đợi Gearman. 3 kỹ sư, 14 triệu user. [[instagram-2011-what-powers-instagram]]
- **2012→2015 · Uber:** từ monolith một thành phố, một sản phẩm sang hơn 500 service (9/2015). Lý do chính là con người: deploy chung, kiến thức truyền miệng. Vấn đề mới là contract lỏng ("API monolith phân tán"), nên họ chọn Thrift. [[uber-2015-soa]]
- **2012→2017 · Grab:** Rails trên EC2 → microservices khi mở rộng nhiều nước và dịch vụ. [[grab-2017-aws]]
- **2012→2016 · Ele.me:** một ứng dụng Python (Zeus) gom đơn hàng, user, nhà hàng. Năm 2015, khi R&D lên hàng trăm kỹ sư, tách thành service đơn hàng, user, merchant, marketing, SMS. Phần khó nhất theo tác giả là các cuộc họp chia **ranh giới và chủ sở hữu**. [[eleme-2020-tien-hoa-he-thong-giao-dich]]
- **2012→2018 · Medium:** monolith Node.js từ 2012, chuyển có hệ thống sang microservice đầu 2018 vì hiệu năng (việc nặng CPU/I/O), deploy chung bị một commit xấu chặn, không scale riêng được loại việc. Ba nguyên tắc: một mục đích, ghép lỏng, **gắn kết cao** (thiếu thì thành distributed monolith); **không dùng chung persistent storage**; chỉ tạo service khi có giá trị rõ, "mười năm nữa vẫn còn monolith cũng được". Monolith đã module hoá tốt (tầng data và tầng service cho mỗi loại dữ liệu) nên bóc ra dễ. [[medium-2018-microservice-architecture]]
- **2013 · SoundCloud:** rời mô hình một Public API cho cả app chính thức lẫn bên thứ ba, tách monolith thành microservice và khai sinh **BFF**: mỗi loại client một API gateway riêng. Đến 2021 có vài chục BFF, hàng trăm triệu request/giờ. Mặt trái theo SoundCloud: microservice chỉ làm CRUD nên logic tích hợp và phân quyền bị nhân bản ở từng BFF. [[soundcloud-2021-bff]]
- **2013→2014 · LinkedIn:** search dựng trên Lucene được đắp thêm nhiều thành phần nhỏ mở mã nguồn (Sensei, Zoie, Search Content Store, Bobo, Cleo, Krati, Norbert), sở hữu phân mảnh qua nhiều tổ chức. **Galene gộp lại thành một framework** có plugin, bỏ hết các thành phần cũ và chủ ý không tách nhỏ để mở mã nguồn. [[linkedin-2014-galene]]
- **2015→2018 · LinkedIn (chiều gộp):** ba mid-tier search/typeahead viết theo các kiểu khác nhau làm mỗi tính năng phải sửa và deploy nhiều service. Họ **gộp về một** mid-tier với workflow theo vertical; QPS giảm từ 16K xuống 8K, coverage 87%. Mặt trái họ tự nhận: service gộp thành monolith, một vertical lỗi có thể chặn release của tất cả. [[linkedin-2018-search-federation]]
- **2016 · Stack Overflow (phản ví dụ):** vẫn monolith .NET multi-tenant, 209 triệu request/ngày, thực tế chỉ cần 1 web server. Họ chỉ tách tag engine sang tầng service riêng. [[stackoverflow-2016-architecture]]
- **2016 · Uber (qua HighScalability):** 2.000 kỹ sư (1,5 năm trước là 200), khoảng 1.000 service, hơn 8.000 repo. Theo Matt Ranney: microservices **thay giao tiếp giữa người bằng phối hợp qua API**; "đổi độ phức tạp lấy chính trị". [[uber-2016-bai-hoc-2000-ky-su]]
- **2016→2019 · Shopify:** loại microservices và chọn **modular monolith**. Bước 1: tổ chức lại ~6.000 class theo domain bằng một PR lớn. Bước 2: theo dõi vi phạm ranh giới bằng **Wedge** (call graph lúc chạy). [[shopify-2019-modular-monolith]]
- **2016→2025 · Zalando:** microservices CRUD phát event nhưng không có read API, nên mỗi team tự dựng bản sao dữ liệu sản phẩm. Năm 2022 họ gom về một **Product Read API** và tổ chức lại team theo CQRS (ingestion và serving). [[zalando-2025-event-driven-sang-api]]
- **2016 · Ele.me (tách theo domain):** tách **giao dịch thuận và nghịch** (nghịch chỉ khoảng 1% đơn nhưng logic phức tạp hơn nhiều) thành hai hệ và hai team; gộp lại mô hình ToB/ToD (cắt giao dịch theo tổ chức nội bộ) vào dữ liệu mở rộng của đơn hàng; gom kiến trúc chia theo tầng kỹ thuật về theo domain. [[eleme-2020-giao-dich-phan-6]]
- **2017 · LinkedIn:** không tách microservice; giữ một codebase nhưng **deploy thành nhiều cụm theo vertical** (multi-clustering). Theo LinkedIn, lỗi là đã áp nguyên tắc monolith lên cả kiến trúc deploy. [[linkedin-2017-multi-cluster-monolith]]
- **2017→2021 · Dream11:** khi số microservice tăng, frontend khó tự gom dữ liệu nên dựng **tầng GraphQL** đứng trước mọi service (gom request, biến đổi dữ liệu, cache theo X-TTL), giúp service phía sau nhỏ lại. Đổi lại tầng này phải chịu đỉnh của tất cả: IPL 2020 tới 13.000 instance sau 13 load balancer, thành service đắt nhất. [[dream11-2021-graphql-at-scale]]
- **2018 · Grab:** nhiều service Go thì cần **Grab-Kit** (sinh code từ proto, middleware, dashboard tự động). [[grab-2018-grab-kit]]
- **2018 · Segment (chiều ngược lại):** từng tách mỗi destination một service + queue để cô lập lỗi (đúng lúc đó), rồi mỗi cái một repo. Hậu quả: thư viện chung lệch phiên bản, auto-scaling khó, chi phí vận hành tăng tuyến tính, 3 kỹ sư chỉ giữ hệ thống sống. Họ gom 140+ service về một, monorepo, Traffic Recorder cho test. **Cái giá:** mất cô lập lỗi; lúc viết bài họ chỉ dựa vào test và đang tìm cơ chế khác. [[segment-2018-goodbye-microservices]]
- **2018 · trivago:** ví dụ nhỏ: ứng dụng PHP nguyên khối kéo metric CDN được tách thành các exporter Go, mỗi exporter một API ngoài, chuyển sang Prometheus. Ranh giới cắt rẻ vì các module vốn độc lập; lợi chính theo trivago là giảm độ phức tạp. [[trivago-2018-tach-monitoring-monolith]]
- **2019→2021 · SoundCloud:** thêm tầng giữa **Value-Added Service** (một service trả aggregate + phân quyền cho mỗi entity lõi). Tracks VAS 2019, Playlists VAS 2020 khi viết lại Public API khỏi Mothership. Họ chọn service dùng chung thay vì thư viện dùng chung để tránh lệch version. [[soundcloud-2021-value-added-services]]
- **2019 · Mercari (Merpay):** tách thanh toán thành nhiều service (điểm, thẻ, merchant) đẩy bài toán nhất quán lên tầng ứng dụng: state machine, idempotency key, bù trừ, đối soát. Xem [[giao-dich-phan-tan]]. [[mercari-2019-giao-dich-thanh-toan]]
- **2019 · Salesforce:** cái giá ít được nhắc của microservice là **phối hợp**: khả dụng là thuộc tính của cả sản phẩm, nên metric của mọi team phải theo chuẩn chung để ghép được, và tracing chỉ chạy khi mọi service trong chuỗi chuyển tiếp trace ID. [[salesforce-2019-monitoring-microservices]]
- **2020 · Shopify:** 2,8 triệu dòng, 37 component. Bỏ Wedge (chậm, nhiễu), chuyển sang **Packwerk** (phân tích tĩnh trong PR, áp dụng ~1/3 component), dùng Rails Engines + Sorbet. Bài học lớn nhất của họ: **đây là bài toán con người**. Chỉ tách service khi có lý do rõ (storefront đọc nhiều; vault thẻ tín dụng). [[shopify-2020-monolith-state]]
- **2020 · Uber:** ~2.200 service. Điều tra sự cố phải qua ~50 service của 12 team. **DOMA**: 70 domain, 5 layer, gateway, extension. "Chu kỳ bán rã" của một microservice là 1,5 năm. [[uber-2020-doma]]
- **2020 · Airbnb:** chuyển từ Rails khổng lồ sang SOA lộ ra chi phí test: deep integration test cho mọi service không scale theo số service. [[airbnb-2020-test-pipeline-soa]]
- **2020 · Netflix (Studio):** monolith quản lý sản xuất (hơn 30 developer, hơn 300 bảng) được tách **vì ranh giới miền, không vì hiệu năng**; app mới dùng kiến trúc lục giác để đổi nguồn dữ liệu từ monolith sang service mới chỉ bằng đổi adapter. [[netflix-2020-hexagonal]]
- **2021 · Zalando:** "microservice hôm qua thành monolith hôm nay": tách logic trả hàng khỏi monolith bằng parallel run. [[zalando-2021-parallel-run]]
- **2021 · SoundCloud:** BFF → Value-Added Services (điểm vào chuẩn cho aggregate, phân quyền) → **Domain Gateway** riêng cho từng domain (Consumer, Creator), chấp nhận nhân bản có chủ đích để đổi lấy tự chủ. [[soundcloud-2021-domain-gateway]]
- **2021 · Google (InfoQ):** theo một SRE của Google, microservice chỉ cô lập lỗi khi kiến trúc chủ động cắt miền lỗi: DB toàn cục dùng chung và một thành phần ăn hết CPU làm hỏng cả hai vùng; SLO bên ngoài phải tính từ SLO mọi backend và mọi hành trình, kể cả trường hợp xấu. [[google-2021-microservice-dependency]]
- **2022 · Monzo:** một lý do ít được nói của microservices: **giảm tranh chấp deploy** khi số engineer tăng; hơn 2.000 service deploy độc lập nên hiếm khi hai người cùng sửa một service. [[monzo-2022-deploy-100-lan-ngay]]
- **2022 · Tinder:** hơn 500 microservice; phân mảnh ở rìa (mỗi team một gateway khác nhau, session không thống nhất) được gom lại bằng một framework gateway chung. [[tinder-2022-api-gateway]]
- **2025 · Airbnb:** câu hỏi "tách hay gộp" ở tầng dữ liệu: tuỳ domain, cấm lai. [[airbnb-2025-du-lieu-da-san-pham]]

## Các lựa chọn và đánh đổi
| Lựa chọn | Hợp khi | Cái giá |
|---|---|---|
| Monolith | Đội nhỏ, workload hiểu rõ | Nhiều team giẫm chân nhau; một lỗi sập tất cả; cần nhiều ngữ cảnh mới sửa được |
| Modular monolith | Codebase lớn, muốn giữ một deploy | Phải có công cụ ép ranh giới và thay đổi hành vi của developer |
| Microservices | Nhiều team, cần deploy độc lập, scale từng phần, cô lập lỗi | Chi phí vận hành, debug xuyên service, contract, lệch thư viện |
| Microservices + domain / đường ray chung | Hàng trăm đến hàng nghìn service | Thêm một tầng tổ chức phải duy trì ([[nen-tang-noi-bo-cho-service]]) |

## Quy tắc rút ra
1. **Lý do tách thường là tổ chức, không phải traffic** (Uber 2015, Twitter 2013). Stack Overflow chịu traffic lớn mà không cần tách.
2. **Microservices là đánh đổi vận hành lấy hiệu năng** (Uber 2020): "thư viện có thêm chi phí mạng". Không đáng với đội nhỏ.
3. **Ranh giới code quan trọng hơn ranh giới mạng** (Shopify). Tách service mà contract lỏng thì chỉ thu được monolith phân tán (Uber 2015).
4. **Lợi ích tách có thể là ảo.** Segment tách repo để cô lập test, nhưng kết quả là không ai sửa test hỏng nữa.
5. Tách xong không phải đích đến: khi số service bùng nổ thì cần "đường ray" (Grab-Kit, Finagle) hoặc gom theo domain (DOMA). Xem [[nen-tang-noi-bo-cho-service]].
6. Migration loại này mất nhiều năm (Netflix 7 năm, Twitter ~3 năm, Shopify 3+ năm và vẫn đang làm).
7. **Thay đổi kiến trúc lớn dừng ở trạng thái dở dang lâu.** Hãy chọn cách tiếp cận theo trạng thái trung gian hữu ích nhất (Shopify 2020).
8. **Monolith về code ≠ monolith về deploy**: có thể chạy một codebase thành nhiều cụm theo vùng tính năng để cô lập lỗi (LinkedIn multi-clustering).
9. **Ranh giới thật cần rào cứng**: framework mới trong cùng codebase không ngăn code mới dùng code cũ (Allegro); chỉ Anti-Corruption Layer hoặc tách app mới ngăn được.
10. **Gateway theo domain** lặp lại ở nhiều nơi khi số service tăng (Uber DOMA, SoundCloud Domain Gateway).
11. **Hỏi "vì sao bây giờ" và chỉ tách khi có giá trị rõ**; database dùng chung là đường nhanh nhất tới distributed monolith; monolith module hoá theo loại dữ liệu (tầng data + tầng service) là tiền đề rẻ nhất cho việc tách (Medium 2018).
12. **Nhiều thành phần nhỏ đắp dần có thể gộp lại thành một framework có plugin** khi không ai sở hữu trọn và không dựng lại được (LinkedIn Galene 2014); tầng aggregation (GraphQL) trước microservice là điểm tập trung chi phí (Dream11 2021). [[linkedin-2014-galene]] [[dream11-2021-graphql-at-scale]]

## Câu hỏi mở
- Mốc chuyển hợp lý là bao nhiêu kỹ sư/team? Các nguồn chỉ nói định tính: Uber tách khi "từ hàng chục lên hàng trăm kỹ sư" và bùng nổ ở 2.000 kỹ sư ([[uber-2016-bai-hoc-2000-ky-su]]); Twitter khi ~200 kỹ sư cùng sửa một codebase; Shopify và LinkedIn vẫn giữ monolith với hơn 1.000 và hơn 400 developer. Chưa có ngưỡng chung, và hai ví dụ cuối cho thấy số người không tự động buộc phải tách.
- Segment bù cho việc mất cô lập lỗi bằng gì? Bài 2018 chỉ nói "đang làm". Cần nguồn mới hơn về Centrifuge.
