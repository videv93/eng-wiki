---
type: concept
name: Tự động hoá vận hành và auto-remediation
sources: [netflix-2011-bai-hoc-aws-outage, meta-2014-mysql-gtid, riotgames-2015-chat-phan-2-servers, twilio-2017-ratequeue, gocardless-2017-incident-postgres, openai-2018-kubernetes-2500-node, gocardless-2020-su-co-vault-tls, monzo-2020-autoscaling, openai-2021-kubernetes-7500-node, yelp-2021-kafka-on-paasta-phan-1, yelp-2022-kafka-on-paasta-phan-2, flyio-2022-fly-postgres, zalando-2026-chuyen-sang-flink, upstash-2026-redis-khi-mat-az, stripe-2026-tu-sua-fleet-database, quora-2013-distributed-cron, yelp-2020-cassandra-kubernetes-operator, pinterest-2021-ads-streaming-ha, yelp-2021-failover-strategy, twilio-2011-ha-cloud, dream11-2021-scale-in-scale-out, vitess-2022-vtorc, zalando-2024-autoscale-elasticsearch, allegro-2024-circuit-breaker, vitess-2026-emergency-reparent, trivago-2026-keda-kafka-sinks, dropbox-2021-incident-management, twitter-2023-constraint-management, line-2026-flava-dbaas, linkedin-2018-project-star-on-call, shopify-2018-chatops-incident, dream11-2022-oneclick-blue-green, airbnb-2022-incident-management-slack]
---
# Tự động hoá vận hành và auto-remediation

## Bài toán
Khi số máy, shard, pod tăng lên hàng nghìn, lỗi "hiếm" (một node chết, một đĩa hỏng, một replica trễ) thành chuyện hằng ngày, và thao tác tay không còn theo kịp: Stripe có hàng trăm lần shard suy giảm mỗi năm, mỗi lần người trực mất 15 phút sắp thao tác rồi có khi 3 giờ chờ rebuild [[stripe-2026-tu-sua-fleet-database]]. Lời giải là để máy tự phát hiện và tự sửa: failover tự động, health check rồi thay node, operator reconcile trạng thái, autoscaler, tự cân bằng cụm.

Nhưng tự động hoá là một hệ thống nữa, có quyền hành động trên production. Nó có thể **không làm gì đúng lúc cần** (GoCardless), **làm đúng việc nhưng khuếch đại sự cố** (OpenAI xoá hết worker), hoặc **giẫm lên một tự động hoá khác** (Monzo, Zalando, Yelp). Trang này nói về cả hai mặt.

Khác với [[do-tin-cay-va-multi-region]] (kiến trúc dự phòng) và [[deploy-va-release-an-toan]] (đưa thay đổi của người lên production), trang này nói về **hành động máy tự làm** khi hệ lệch khỏi trạng thái mong muốn.

## Diễn tiến theo thời gian
- **2011 · Netflix:** sau sự cố EBS của AWS, failover zone phải thành thao tác "một nút bấm" thay vì qua từng team; Chaos Monkey đã có nhưng chưa có gì mô phỏng mất cả AZ, nên ý tưởng Chaos Gorilla ra đời. [[netflix-2011-bai-hoc-aws-outage]]
- **2011 · Twilio:** với five nines (khoảng 5 phút/năm), người không thể nằm trong vòng phát hiện và khắc phục; hạ tầng phải tự phục hồi, và khó nhất là các thành phần có trạng thái. [[twilio-2011-ha-cloud]]
- **2013 · Quora:** cron từ một máy chạy tuần tự sang worker đối xứng **giữ chỗ job** bằng cập nhật nguyên tử trong một bảng trung tâm; job chết không ghi được kết thúc thì master đặt lại để chạy nơi khác; bảng dựng lại được từ định nghĩa trong code. [[quora-2013-distributed-cron]]
- **2014 · Facebook:** chuyển MySQL sang GTID để failover và khôi phục **tự động hoá được** ở quy mô lớn; trước đó phải sửa mọi automation (nhất là logic promote) và tìm khoảng 20 workload dùng câu lệnh không tương thích. [[meta-2014-mysql-gtid]]
- **2015 · Riot Games:** server chat Erlang **tự lành sau netsplit**: mỗi node là nguồn chính thức cho dữ liệu của chính nó; node khác rơi khỏi cụm thì xoá session của nó, quay lại thì hai bên đẩy và tải trạng thái của nhau, không cần người. [[riotgames-2015-chat-phan-2-servers]]
- **2017 · Twilio:** Ratequeue từ failover tay (20 phút trở lên) sang **Lazarus**: health check mỗi 10 giây, kiểm tra trạng thái cả cụm trước khi promote, dựng replica mới; failover khoảng 1 phút. **Chaos test trên staging mỗi 4 giờ** (Gremlin tắt primary, chỉ khi còn ít nhất 2 shard khoẻ), bắt được nhiều bug không lường trước. [[twilio-2017-ratequeue]]
- **2017 · GoCardless:** Pacemaker tự promote replica và quản lý VIP, chạy tốt 2 năm; khi RAID của primary hỏng thì **không promote được** (bug chỉ lộ với hai crash đồng thời), mọi can thiệp đều bị nó đặt lại cấu hình, phải tắt automation và promote tay: gần 2 giờ thay vì 1–2 phút. Bài học riêng: **tự động hoá làm mai một kỹ năng thao tác tay**. [[gocardless-2017-incident-postgres]]
- **2017 · LinkedIn:** lịch trực của hơn 600 engineer **sinh tự động từ commit** (từ 5 commit/tháng), xếp trước 60 ngày, tự nhắc và điểm danh; theo LinkedIn, tự động hoá là thứ họ đánh giá thấp nhất lúc đầu và quan trọng nhất về sau. [[linkedin-2018-project-star-on-call]]
- **2018 · OpenAI:** etcd chạm giới hạn 2 GB, ngừng nhận ghi, mọi node fail health check, và **autoscaler quyết định xoá toàn bộ worker**. Tự động hoá làm đúng logic của nó và biến một sự cố thành sự cố lớn hơn. [[openai-2018-kubernetes-2500-node]]
- **2018 · Shopify:** ChatOps cho sự cố: bot Spy chạy thao tác giảm thiểu ngay trong kênh #war-room (cân lại traffic, failover data center, blackhole job, khoá deploy), ai cũng thấy lệnh nào đã chạy; tự nhắc cập nhật status page và gọi người thay khi IMOC trực quá lâu. [[shopify-2018-chatops-incident]]
- **2020 · GoCardless:** cert-manager đã tự gia hạn chứng chỉ TLS của Vault, nhưng Vault không tự nạp lại (cần restart hoặc `SIGHUP`) và chưa có automation cho bước đó; chứng chỉ hết hạn vẫn làm sập. Tự động hoá một nửa vòng đời là chưa đủ. [[gocardless-2020-su-co-vault-tls]]
- **2020 · Monzo:** VPA chạy ở chế độ chỉ-gợi-ý trước, bật Auto thì **hàng nghìn pod bị evict liên tiếp không giới hạn** (Monzo đóng góp rate limit eviction); eviction không tôn trọng rollout strategy nên cần Pod Disruption Budget; recommender mất lịch sử Prometheus nên dao động, evict nhiều hơn rồi evict chính nó (có lúc hơn 1.000 eviction/giờ); HPA tính trên cả pod nên sidecar envoy kích scale. [[monzo-2020-autoscaling]]
- **2020 · Yelp:** operator Cassandra trên Kubernetes: reconcile spec, scale **từng pod một** và chỉ khi cụm khoẻ, có nút tạm dừng operator, **khoá etcd có lease** để operator ở nhiều region không cùng hành động. [[yelp-2020-cassandra-kubernetes-operator]]
- **2021 · OpenAI:** health check thụ động (lỗi ECC GPU, đĩa, mạng, sự kiện bảo trì của cloud) thì tự cordon, nặng thì evict; chủ động thì **preflight** test GPU trước khi node nhận việc và chạy định kỳ; autoscaler dùng để **thay node hỏng**, với pod "bóng bay" ưu tiên thấp giữ chỗ để nó không xoá node đang rảnh. [[openai-2021-kubernetes-7500-node]]
- **2021→2022 · Yelp:** Kafka trên Kubernetes với operator tự viết (vòng reconcile CRD với thực tế) và Cruise Control tự phát hiện vi phạm mục tiêu và tự sửa [[yelp-2021-kafka-on-paasta-phan-1]]; khi migrate cụm thì **tắt self-healing** để hai thuật toán rebalance không cùng chạy, chỉ bật lại khi xong. Công cụ tự động hoá cũng là điểm hỏng: Cruise Control từng hỏng vì partition offline. [[yelp-2022-kafka-on-paasta-phan-2]]
- **2021 · Pinterest:** Health Monitor đo QPS vào và độ trễ event của hai pipeline hot-hot, Ads Server tự chọn pipeline khoẻ; bản đầu lật qua lật lại mỗi khoảng 2 phút nên thêm **grace period** (phải khoẻ liên tục khoảng 10 phút mới chuyển về). [[pinterest-2021-ads-streaming-ha]]
- **2021 · Yelp:** "autotuned defaults": công cụ tự sinh CPU/RAM tối ưu sao cho mỗi container dùng khoảng 50% (đủ chịu failover 2x), tự nâng RAM trong hai giờ sau OOM; chạy opt-in vài tuần rồi mới thành mặc định. [[yelp-2021-failover-strategy]]
- **2021 · Dream11:** traffic dồn theo trận đấu nhanh hơn autoscaling: dự báo concurrency theo giờ (XGBoost), game day hiệu năng theo dự báo, Scaler scale chủ động theo bậc trước/trong/sau trận; theo Dream11 chi phí hạ tầng giảm 50%. [[dream11-2021-scale-in-scale-out]]
- **2021 · Dropbox:** người trực từng phải tự quyết "có đủ mức SEV không", mất vài phút và có lần bỏ sót; DropSEV **tự khai báo SEV availability** từ mức ảnh hưởng đo được. Cấu hình PagerDuty của từng team được dịch vụ nội bộ kiểm tra tự động, không ngoại lệ. [[dropbox-2021-incident-management]]
- **2022 · Fly.io:** Postgres HA "tự động" (Stolon + Consul) đem theo một phụ thuộc mới; Consul thành gót chân Achilles nên thay proxy bằng HAProxy hỏi thẳng từng node vai trò của nó mỗi 2 giây; supervisor `flypg` thử phục hồi process lỗi trước khi để VM bị lập lịch lại. [[flyio-2022-fly-postgres]]
- **2022 · Vitess:** VTOrc dùng shard lock trên topology server để nhiều instance failover không giẫm nhau. [[vitess-2022-vtorc]]
- **2022 · Dream11:** OneClick tự động hoá blue-green (chọn load balancer, làm ấm LCU, dựng green theo dự đoán concurrency, chuyển traffic từng bước theo metric). Nhiều automation cùng sửa một hạ tầng (Scaler và OneClick) nên phải có **khoá hạ tầng giữa các automation**. [[dream11-2022-oneclick-blue-green]]
- **2022 · Airbnb:** bot Slack gom mở ticket, tạo kênh, page qua danh mục PagerDuty và gom timeline; với Log4j (12/2021) bot **page hơn 300 team trong vài phút**, theo Airbnb tiết kiệm khoảng 4 giờ so với gọi tay. [[airbnb-2022-incident-management-slack]]
- **2023 · Twitter:** under-replication Kafka do người và automation cùng thao tác trên một cụm; dựng **dịch vụ quản lý ràng buộc** làm trọng tài cuối cùng cho drain/reboot/restart: giới hạn số máy và tần suất mỗi cụm, một thao tác mỗi máy, query kiểm tra under-replication, moratorium; **trong sự cố lớn thì thao tác tự động không chạy** trừ khi `--force` kèm lý do. [[twitter-2023-constraint-management]]
- **2024 · Zalando:** es-operator scale Elasticsearch theo lịch bị kẹt: vòng retry drain node không phản ứng với huỷ, và bị ngắt giữa chừng thì không dọn danh sách loại trừ, để lại node "zombie"; zone awareness chặn dời shard khỏi node cuối của một AZ. Sửa gốc khó vì operator có thể crash giữa chừng. [[zalando-2024-autoscale-elasticsearch]]
- **2024 · Allegro:** circuit breaker (Resilience4j) cho từng phương thức thanh toán, nuôi bằng event thành công/thất bại qua broker, tự ẩn phương thức hỏng trên frontend thay cho tắt tay bằng cấu hình; lượng traffic thử ở HALF_OPEN theo độ phổ biến. [[allegro-2024-circuit-breaker]]
- **2025→2026 · Zalando:** **Karpenter evict pod** trong lúc Flink đang tự rescale; phải chặn bằng annotation hoặc PodDisruptionBudget. [[zalando-2026-chuyen-sang-flink]]
- **2026 · Upstash:** luật failover viết ra để không mất ghi: replica có số thứ tự ghi cao nhất thắng; không có bản đủ mới thì thử lại rồi **tạm dừng ghi** thay vì promote; kiểm tra nền định kỳ bắt split-brain và bầu lại. Theo Upstash. [[upstash-2026-redis-khi-mat-az]]
- **2026 · Stripe:** tự sửa fleet khoảng 2.000 shard MongoDB. V1 là plugin chạy theo thứ tự ưu tiên cố định: phụ thuộc ngầm tạo vòng, nhiều lỗi cùng lúc thì kẹt, huỷ giữa chừng để lại trạng thái lạ. V2 coi sửa chữa là **tìm đường trên đồ thị trạng thái** với bất biến an toàn (BFS, rồi Dijkstra để sửa một phần khi không về được trạng thái khoẻ), mô phỏng bằng chính code workflow Temporal. Gọi người giảm 30%. [[stripe-2026-tu-sua-fleet-database]]
- **2026 · Vitess:** failover tự động của VTOrc không bao giờ tự chọn bên khi split-brain; chỉ thất bại kèm bằng chứng để người quyết. [[vitess-2026-emergency-reparent]]
- **2026 · trivago:** autoscale theo **việc đang chờ** (consumer lag) thay vì CPU/RAM; mất metric 6 lần liên tiếp thì **fallback giữ 1 replica**; cooldown 300 giây chống dao động; rollout một sink → một region → một tuần → tất cả, mỗi bước so tín hiệu KEDA với metric sẵn có. [[trivago-2026-keda-kafka-sinks]]
- **2026 · LINE (LY Corp):** DBaaS Flava theo operator pattern: API server nhận khai báo, manager reconcile CustomResource, agent trên VM chạy lệnh cục bộ; sự cố tra được từ spec/status. [[line-2026-flava-dbaas]]

## Các lựa chọn và đánh đổi
| Kiểu tự động hoá | Ví dụ | Được | Rủi ro |
|---|---|---|---|
| Failover tự động (promote replica) | Twilio, GoCardless, Upstash, Facebook | Phút thay vì giờ | Không chạy đúng lúc cần; promote bản thiếu dữ liệu |
| Health check + cordon/thay node | OpenAI 2021, Fly.io | Loại phần cứng hỏng âm thầm | Health check hỏng diện rộng thì tự động xoá hết (OpenAI 2018) |
| Operator / reconcile loop | Yelp, Kubernetes nói chung | Khai báo trạng thái, máy tự đưa về | Hai vòng reconcile tranh nhau; hiểu sai trạng thái đặc thù |
| Autoscaler / right-sizing | Monzo, OpenAI | Rẻ và đủ headroom | Evict hàng loạt; tự scale chính nó; giẫm lên hệ có trạng thái (Zalando) |
| Tự sửa theo plugin | Stripe V1 | Dễ bắt đầu | Phụ thuộc ngầm, kẹt khi nhiều lỗi |
| Tìm đường trên đồ thị trạng thái | Stripe V2 | Xử lý được tổ hợp lỗi và trạng thái dở dang | Phải mô hình hoá trạng thái và bất biến đầy đủ |
| Worker giữ chỗ việc trong kho chung | Quora 2013 | Bỏ điểm hỏng đơn, tự chạy lại job mồ côi | Phụ thuộc DB trung tâm |
| Chuyển pipeline theo health | Pinterest 2021 | Không cần người lúc nửa đêm | Flip-flop nếu thiếu hysteresis |
| Tự lành theo thiết kế dữ liệu | Riot | Không cần điều phối | Chỉ hợp khi mỗi node sở hữu rõ dữ liệu của mình |

## Quy tắc rút ra
1. **Tự động hoá phải được thử bằng lỗi thật, thường xuyên**: Twilio chaos mỗi 4 giờ; GoCardless chỉ thấy bug khi hai crash cùng lúc ở production.
2. **Mọi hành động tự động cần giới hạn tốc độ và phạm vi**: rate limit eviction, PDB, chỉ chaos khi còn đủ shard khoẻ (Monzo, Twilio). Không có giới hạn thì một tín hiệu sai thành xoá cả cụm (OpenAI 2018).
3. **Kiểm tra trạng thái cả cụm trước khi hành động**, không chỉ tín hiệu cục bộ (Twilio Lazarus; Upstash từ chối promote khi không có bản đủ mới).
4. **Chạy ở chế độ chỉ-gợi-ý trước khi cho hành động** (Monzo VPA).
5. **Hai tự động hoá không được tranh nhau cùng một thứ**: khoá hạ tầng giữa autoscaler và công cụ deploy (Dream11 2022), tắt self-healing khi migrate (Yelp), chặn autoscaler node khi ứng dụng đang tự rescale (Zalando), tách metric để hai autoscaler không giẫm nhau (Monzo).
6. **Tự động hoá trọn vòng đời, không nửa vời**: gia hạn chứng chỉ mà không nạp lại thì vẫn sập (GoCardless 2020).
7. **Giữ đường thao tác tay và kỹ năng của người**: game day kiểu "automation đã hỏng" (GoCardless 2017); nút tắt automation phải dùng được.
8. **Nhiều lỗi cùng lúc là trường hợp chuẩn, không phải ngoại lệ**: luật cố định theo thứ tự ưu tiên sẽ kẹt; mô hình hoá trạng thái và bất biến thì tổ hợp được (Stripe).
9. **Chuyển tự động cần độ trễ khi quay lại** (hysteresis): phải khoẻ liên tục một khoảng mới chuyển về, không thì lật qua lật lại (Pinterest 2021).
10. **Mặc định tự động đi từ gợi ý sang mặc định sau khi đo**, giá trị đặt tay luôn thắng (Yelp 2021 autotune, Monzo 2020 VPA).
11. Tự động hoá thêm phụ thuộc mới (kho đồng thuận, Cruise Control); đưa nó ra khỏi đường đi nóng và cấp dư cho nó (Fly.io, Yelp).
12. **Một điểm cấp phép chung cho mọi thao tác nguy hiểm trên cụm**, cả người lẫn automation, biết thao tác nào đang diễn ra và còn bao nhiêu vùng đệm; kỷ luật của từng bên không đủ (Twitter 2023).
13. **Tự động hoá cả bước kích hoạt quy trình**, không chỉ bước sửa: tự khai báo sự cố từ mức ảnh hưởng đo được bớt vài phút và tránh bỏ sót (Dropbox 2021); các bước hành chính quanh sự cố (ticket, kênh, page, timeline) cũng nên do bot làm (Shopify 2018, Airbnb 2022). Xem [[xu-ly-su-co-va-on-call]].

## Câu hỏi mở
- Bao nhiêu phần trăm sự cố nên để máy tự sửa, bao nhiêu nên gọi người? Stripe giảm 30% số lần gọi, nhưng chưa nguồn nào nêu tiêu chí dừng tự động hoá.
- Tự động hoá trong lúc sự cố có thể khuếch đại (OpenAI 2018, Neon 2026 có vòng tự khuếch đại ở control plane [[neon-2026-cai-thien-do-tin-cay]]): cơ chế "đóng băng automation" khi tín hiệu bất thường diện rộng được thiết kế thế nào? Twitter 2023 trả lời một phần: khi đang có sự cố ảnh hưởng site thì thao tác tự động bị chặn, người muốn chạy phải `--force` kèm lý do, và chủ cụm đặt được moratorium ([[twitter-2023-constraint-management]]). Còn thiếu: tự phát hiện "bất thường diện rộng" để đóng băng mà không cần người tuyên bố sự cố.
- Mất kỹ năng tay khi automation chạy tốt (GoCardless): các công ty khác giữ kỹ năng bằng cách nào ngoài game day?
- Liên hệ: [[do-tin-cay-va-multi-region]] (failover là một phần của kiến trúc dự phòng), [[su-co-va-postmortem]] (automation như bộ khuếch đại), [[nen-tang-noi-bo-cho-service]] (operator và autoscaling là việc của nền tảng), [[deploy-va-release-an-toan]] (rollback tự động).
- Liên hệ: [[failover-va-replica]] (promote replica tự động: luật chọn bản, khi nào từ chối promote).
- Liên hệ: [[xu-ly-su-co-va-on-call]] (ChatOps, tự khai báo sự cố, lịch trực sinh tự động).
