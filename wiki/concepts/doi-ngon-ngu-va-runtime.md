---
type: concept
name: Đổi ngôn ngữ và runtime
sources: [whatsapp-2012-2-trieu-ket-noi, twitter-2013-tweets-per-second, grab-2016-rails-sang-go, slack-2016-php, discord-2017-elixir-5m-users, instagram-2017-tat-python-gc, discord-2020-go-sang-rust, discord-2023-trillions-messages, grab-2025-counter-service-rust, allegro-2015-tien-hoa-kien-truc, uber-2016-bai-hoc-2000-ky-su, pinterest-2018-kien-truc-feed, zerodha-2021-scale-bang-le-thuong, clickhouse-2026-wal-rus, bytedance-2022-cloudwego-middleware, bytedance-2024-kitex-performance, bytedance-2022-hertz-http-framework, triggerdev-2026-node-sang-bun, bytedance-2022-kitex-thong-nhat-open-source, instagram-2019-python-strict-modules, stripe-2022-migrate-typescript, yelp-2026-flow-sang-typescript, zerodha-2020-business-dsl, scylladb-2026-async-ffi-rust-csharp, scylladb-2026-csharp-driver-tren-rust, whatsapp-2014-kien-truc-erlang, etsy-2021-hanh-trinh-typescript, v8-2019-performance-cliff-react, v8-2021-sparkplug, zerodha-2022-native-react-native-flutter, dropbox-2025-feature-store-dash, uber-2026-stack-allocation-go, v8-2017-codestubassembler, go-2024-math-rand-v2]
---
# Đổi ngôn ngữ và runtime

## Bài toán
Ngôn ngữ ban đầu được chọn để làm nhanh. Khi lớn lên, nó có thể thành nút thắt về hiệu năng, latency, hoặc tổ chức code. Có ba hướng: tối ưu runtime đang dùng, cải tiến dần, hoặc viết lại có phạm vi.

## Diễn tiến theo thời gian
- **2010→2013 · Twitter:** Ruby → **JVM** (Scala/Java). Lý do:
  - mỗi process Rails xử lý một request, chỉ 200–300 request/giây/host;
  - đội đã có kinh nghiệm JVM (search, Flock).

  Sau khi viết lại: 10–20K request/giây/host. Họ viết lại **theo từng service** chứ không một lần. [[twitter-2013-tweets-per-second]]
- **2011→2014 · WhatsApp (qua HighScalability):** bắt đầu từ ejabberd (Erlang), viết lại phần lớn, đổi XMPP sang giao thức riêng và **vá chính máy ảo BEAM** (khoá, bộ cấp phát, tạm dừng GC khi hàng đợi dài). Theo đội WhatsApp, số server nhỏ là nhờ Erlang; HighScalability lưu ý lượng patch làm nhận định này bớt chắc. Facebook Chat từng dùng Erlang (2009) rồi bỏ vì khó tuyển người. [[whatsapp-2014-kien-truc-erlang]]
- **2012 · WhatsApp:** Erlang trên FreeBSD; một máy giữ hơn 2 triệu kết nối. Bài không giải thích lý do chọn. [[whatsapp-2012-2-trieu-ket-noi]]
- **2012→2024 · Go:** `math/rand` bị khoá bởi cam kết tương thích, kể cả chuỗi số theo seed (Go 1.2 đổi thử và làm hỏng test người dùng). Go 1.20 tự seed bộ sinh toàn cục và thay bằng bộ sinh theo thread, bỏ mutex; phần không sửa tương thích được (bộ sinh mới PCG/ChaCha8, interface, thuật toán Lemire) vào `math/rand/v2` (Go 1.22). [[go-2024-math-rand-v2]]
- **~2014–2015 · Allegro:** khi chia thành microservices theo DDD thì chuyển từ PHP sang JVM (chủ yếu Java). Cái giá họ nêu: chi phí học, phải tuyển thêm developer Java. [[allegro-2015-tien-hoa-kien-truc]]
- **2014→2021 · ByteDance:** Go được đưa vào cho push service giữ kết nối lâu rồi lan ra nhờ framework chung (Kite 2016, Kitex 2020, hơn 30.000 microservice năm 2021). [[bytedance-2022-cloudwego-middleware]] Tối ưu tiếp (2019–2023): codec sinh code và JIT hạ phần CPU cho codec từ 3,58% còn 0,78%; **gctuner** nâng GOGC khi bộ nhớ còn dưới ngưỡng (kẹp 50–500) vì GC mặc định chạy mỗi lần heap gấp đôi dù máy còn nhiều RAM; lưu ý cgroup giới hạn thời gian CPU chứ không phải số CPU. [[bytedance-2024-kitex-performance]]
- **2015→2018 · Pinterest:** backend chủ yếu Java; các hệ mới cần tail latency thấp, nặng CPU nên viết bằng C++11 + Folly + RocksDB. Đầu tư ban đầu chậm (thư viện nền, build/release) nhưng về sau đáng. [[pinterest-2018-kien-truc-feed]]
- **2015→2021 · Zerodha:** Kite v1 viết bằng Python (2015); ticker viết lại ít nhất 5 lần khi đội giỏi Go hơn; Console (báo cáo trên hàng trăm tỷ dòng) bỏ hẳn bản Python, viết lại bằng Go. Nguyên tắc: interface ổn định để thay được phần bên dưới, và "sửa thứ sắp hỏng". [[zerodha-2021-scale-bang-le-thuong]]
- **2016 · Grab:** Rails/Node → Go theo **từng endpoint**, với load test bằng log thật, shadow traffic có so sánh tự động, tăng dần theo RPS. Một hướng đi (proxy gRPC) bị bỏ sau 1 tháng. Lý do chính là tổ chức: một codebase Go chung. [[grab-2016-rails-sang-go]]
- **2016 · Slack:** giữ PHP vì *môi trường* (mỗi request trạng thái sạch, concurrency shared-nothing, vòng lặp "sửa, tải lại"); chuyển sang HHVM (latency giảm rõ) và bắt đầu Hack (gradual typing). [[slack-2016-php]]
- **2016 · Uber (qua HighScalability):** Node.js, Python, Go, Java cùng tồn tại. Theo Matt Ranney, nhiều ngôn ngữ làm văn hoá bị chia thành "phe", khó chia sẻ code, khó chuyển team, khó đo hiệu năng xuyên ngôn ngữ. [[uber-2016-bai-hoc-2000-ky-su]]
- **2017 · Discord:** giữ Elixir/BEAM, viết Manifold (fan-out), FastGlobal (dữ liệu chia sẻ không copy), Semaphore. Theo Discord, nếu làm lại vẫn chọn Elixir. [[discord-2017-elixir-5m-users]]
- **2017 · Instagram:** giữ Python, tắt GC: ~10% capacity. [[instagram-2017-tat-python-gc]]
- **2017→2019 · Zerodha:** đổi framework mobile hai lần (React Native, rồi Flutter/Dart) vì chi phí giữ hai codebase và hiệu năng trên Android tầm trung với tick giá liên tục; chọn Flutter khi còn alpha sau nhiều tháng thử ở dự án ngoài production và một prototype UI đầy đủ. Đổi lại phải tự viết plugin cho sinh trắc học, 90 Hz, HTTP/2. [[zerodha-2022-native-react-native-flutter]]
- **2017 · V8:** builtin từng viết bằng JavaScript tự host (chậm lúc đầu) hoặc **assembly viết tay cho từng kiến trúc** (hàng chục nghìn dòng mỗi nền tảng); CodeStubAssembler cho viết builtin bằng C++ sinh thẳng IR máy của backend TurboFan, có kiểm kiểu và tự cấp phát thanh ghi, dùng cả cho bytecode handler của Ignition. [[v8-2017-codestubassembler]]
- **2018→2019 · V8:** React gặp "vách hiệu năng": trường thời gian của `FiberNode` khởi tạo là số nguyên nhỏ rồi nhận số thực, cộng `Object.preventExtensions`, làm V8 không phát lại được chuỗi shape và tạo một shape mồ côi cho mỗi node (hàng chục nghìn shape). V8 7.4 sửa gốc; React giảm nhẹ bằng cách khởi tạo trường bằng `NaN`. Tối ưu ngầm của runtime có vách mà chỉ profile ứng dụng thật mới thấy. [[v8-2019-performance-cliff-react]]
- **2019–2020 · Discord:** viết lại **đúng một** service (Read States) từ Go sang Rust. Lý do: Go ép GC mỗi 2 phút và phải quét toàn bộ LRU cache, gây spike. Bản Rust tốt hơn ở mọi chỉ số và cho phép cache lớn hơn hẳn. Discord tự ghi chú: không nên viết lại mọi thứ bằng Rust. [[discord-2020-go-sang-rust]]
- **2019 · Instagram:** monolith Python vài triệu dòng khởi động hơn 20 giây vì import chạy code có side effect, không reload tăng dần được, trạng thái toàn cục khả biến gây test flaky; không viết lại được nên thêm **strict modules** (opt-in, abstract interpretation kiểm code mức module thuần, module bất biến, `__slots__` tự động). [[instagram-2019-python-strict-modules]]
- **2020 · Zerodha:** luật kiểm tra lệnh trong Veto (reverse proxy đứng trước OMS) bỏ DSL biểu thức `govaluate` (không biến, không rẽ nhánh, chỉ trả boolean, thêm hàm phải sửa engine) sang **Go thuần nạp bằng Go plugin**, chọn qua benchmark trên một luật production (plugin 503 ns/op, govaluate 907, Yaegi 11.091, Rego 13.796). Theo Zerodha, ngôn ngữ thật dễ học với người vận hành hơn DSL tự chế. [[zerodha-2020-business-dsl]]
- **2020→2021 · Etsy:** chuyển sang TypeScript theo từng team kèm đào tạo; trace hiệu năng của chính compiler tìm ra một kiểu vòng tròn làm kiểm toàn codebase mất gần 10 phút (sửa xong còn khoảng một phần ba). [[etsy-2021-hanh-trinh-typescript]]
- **2021 · ByteDance:** ở lại Go nhưng thay tầng mạng: Hertz bỏ `net/http` (qua Gin) để dùng Netpoll tự viết, lấy hiệu năng và khả năng mở rộng, đổi lại phải tự làm lại hệ sinh thái. [[bytedance-2022-hertz-http-framework]]
- **2021→2026 · ScyllaDB:** "One Driver To Rule Them All": chỉ phát triển driver Rust, driver các ngôn ngữ khác là lớp binding mỏng (C++ rồi Node.js, rồi C#). Với C# họ tự viết khung FFI async (bindgen sẵn có không hỗ trợ async, napi-rs ở Node.js gây nhiều lỗi ẩn); bẫy: luồng Tokio chạy continuation của C# nên executor có thể bị đói. Theo ScyllaDB, driver C# mới nhanh gần gấp đôi bản fork DataStax khi tải đồng thời cao. [[scylladb-2026-async-ffi-rust-csharp]] [[scylladb-2026-csharp-driver-tren-rust]]
- **2021 · V8:** thêm tầng compiler không tối ưu Sparkplug giữa interpreter và TurboFan: dịch thẳng bytecode sang mã máy trong một lượt, không IR, gọi builtin dùng chung, giữ khung stack giống hệt interpreter nên debugger, profiler, OSR chạy gần như không đổi. Speedometer +5–10%, thời gian V8 trên main thread −5–15%. Hướng "tối ưu runtime đang dùng" ở phía chính runtime. [[v8-2021-sparkplug]]
- **2022–2023 · Discord:** Rust thành ngôn ngữ của data service đứng trước DB (request coalescing); migrator viết lại bằng Rust rút thời gian migrate từ 3 tháng xuống 9 ngày. Engine DB cũng đổi từ Java (Cassandra) sang C++ (ScyllaDB) để bỏ GC. [[discord-2023-trillions-messages]]
- **2022 · ByteDance:** Go là ngôn ngữ nghiệp vụ chính từ 2014; framework RPC thế hệ hai Kitex thay Kite; codec Thrift JIT (Frugal) để khỏi sinh hàng chục nghìn dòng code codec. [[bytedance-2022-kitex-thong-nhat-open-source]]
- **2022 · Stripe:** type checker Flow (dùng từ 2016) treo laptop vì tốn bộ nhớ, tích hợp editor chậm; chuyển cả Dashboard sang TypeScript trong một PR, dùng project references để giảm bộ nhớ compiler. [[stripe-2022-migrate-typescript]]
- **2022→2026 · Yelp:** chọn Flow năm 2017 khi chưa có bên thắng rõ; vài năm sau TypeScript có hệ sinh thái lớn hơn hẳn; chuyển xong 2/2026, type coverage từ 83,15% lên 96,44%. [[yelp-2026-flow-sang-typescript]]
- **2025 · Grab:** viết lại Counter Service (Go) bằng Rust, chọn theo ba tiêu chí: đơn giản, traffic lớn, team sẵn lòng học. Viết lại theo contract (hộp đen), shadow traffic. Kết quả: cùng QPS từ 20 xuống 4,5 core, p99 tương đương. Kết luận của Grab: Rust không nhanh hơn Go nhưng hiệu quả hơn; async là chỗ dễ vấp. [[grab-2025-counter-service-rust]]
- **2025 · Dropbox:** đường phục vụ feature store của Dash viết lại từ Python (SDK Feast) sang Go: profiling cho thấy parse JSON nặng CPU và GIL là nút thắt ở concurrency cao, chạy nhiều process thì thêm chi phí điều phối; bản Go phục vụ hàng nghìn request/giây, chỉ thêm 5–10 ms, p95 khoảng 25–35 ms. Phần định nghĩa feature vẫn là PySpark. [[dropbox-2025-feature-store-dash]]
- **2026 · ClickHouse:** viết lại WAL-G (Go) thành WAL-RUS (Rust) không vì tốc độ mà vì **bộ nhớ dự đoán được**: đỉnh virtual memory từ gần 2,8 GB xuống dưới 1 GB trong benchmark của họ, throughput tương đương; quan trọng khi Postgres chạy với overcommit tắt. Theo ClickHouse (nhà cung cấp). [[clickhouse-2026-wal-rus]]
- **2026 · Trigger.dev:** broker long-poll Node.js → Bun được 5 lần throughput, nhưng hai bước đầu là bỏ SQLite trong RAM cho tra cứu 4 trường (31% CPU) và profile ra tầng `node:http` chiếm hơn 50%. Bẫy: Bun giữ trạng thái request tới khi `Promise<Response>` settle, client ngắt mà không resolve thì leak bộ nhớ. [[triggerdev-2026-node-sang-bun]]
- **2026 · Uber:** chỉnh runtime Go qua linkname tới biến riêng (tắt stack khởi đầu thích ứng và co stack), cô lập bằng build tag và kiểm lại ở mỗi phiên bản Go, coi là cách tạm cho tới khi có giải pháp chính thức; song song sửa middleware yarpc tốn 2,6 KB stack mỗi request còn 600 byte. [[uber-2026-stack-allocation-go]]

## Ba hướng
| Hướng | Ví dụ | Khi nào |
|---|---|---|
| Tối ưu runtime đang dùng | Instagram (GC), Discord (BEAM) | Điểm nghẽn đo được, nằm ở runtime, có cách vượt qua |
| Cải tiến dần | Slack PHP → HHVM/Hack | Codebase lớn, viết lại quá rủi ro, có đường nâng cấp tương thích |
| Viết lại có phạm vi | Grab từng endpoint; Twitter từng service; Discord một service | Có lý do đo được, cắt nhỏ được, kiểm chứng song song được |

## Quy tắc rút ra
1. Không ai trong các nguồn viết lại **toàn bộ** hệ thống một lần.
2. **GC xuất hiện ở cả hai chiều:** Instagram tắt GC; Discord bỏ Go và bỏ Cassandra (JVM) vì GC. Hiểu runtime quan trọng hơn chọn ngôn ngữ "đúng".
3. Ngôn ngữ "không thời thượng" vẫn chạy được hệ thống lớn (Slack PHP, Instagram Python, Stack Overflow .NET).
4. **Đi tới tận nguyên nhân gốc** (đọc source runtime, `perf`) trước khi quyết định viết lại (Discord 2020, Instagram 2017).
5. Đổi ngôn ngữ thường có lý do tổ chức đi kèm: một codebase chung (Grab), kinh nghiệm sẵn có của đội (Twitter với JVM).
6. Kỹ thuật migrate an toàn: xem [[migration-khong-downtime]].
7. **Lợi ích của việc viết lại có thể nằm ở chi phí, không ở latency** (Grab 2025: Rust bằng ~1/4 tài nguyên, p99 không tốt hơn), ngược với Discord 2020 (viết lại vì spike latency). Xem [[chi-phi-ha-tang]].
8. **Khi không viết lại được, thêm một tập con có kiểm chứng của chính ngôn ngữ, opt-in theo module** (Instagram 2019 strict modules: code mức module thuần, bất biến). [[instagram-2019-python-strict-modules]]
9. **Chọn công cụ theo hệ sinh thái sẽ có, không chỉ theo hôm nay:** Stripe (2016) và Yelp (2017) chọn Flow vì lúc đó tốt hơn, vài năm sau đều phải chuyển sang TypeScript. [[stripe-2022-migrate-typescript]] [[yelp-2026-flow-sang-typescript]]
10. **Nhiều ngôn ngữ cùng cần một logic khó thì viết lõi một lần, bọc mỏng cho từng ngôn ngữ** (ScyllaDB 2021→2026: driver Rust làm lõi cho C++, Node.js, C#); cái giá dồn vào biên FFI: bộ nhớ chéo GC/không GC và hai runtime async có giả định khác nhau về luồng. [[scylladb-2026-async-ffi-rust-csharp]] [[scylladb-2026-csharp-driver-tren-rust]]
11. **DSL cho người không lập trình dễ phình thành một ngôn ngữ dở;** Zerodha 2020 cho đội vận hành viết luật bằng Go với khung chặt và test đi kèm. [[zerodha-2020-business-dsl]]
12. **Đặt cược vào nền tảng mới thì thử đủ lâu ngoài production và dựng prototype sát thật trước khi quyết;** ít phụ thuộc ngoài làm mỗi lần đổi nền rẻ hơn. [[zerodha-2022-native-react-native-flutter]]

## Câu hỏi mở
- Chi phí con người: Grab 2025 đặt điều kiện "team sẵn lòng học, không phụ thuộc một người" và nói phải mất thư viện nội bộ viết cho Go ([[grab-2025-counter-service-rust]]). Vẫn chưa có số liệu về thời gian đào tạo hay tuyển dụng.
