---
type: "source"
company: "Meta"
year: 2019
year_note: "Ngày đăng 2019-06-06 (trong URL), trình bày ở Systems @Scale; Twine (trước đây là Tupperware) triển khai lần đầu năm 2011. Bài ngoài sheet."
stage: "3. Quy mô lớn"
difficulty: "Khó"
assessed_by: wiki
roadmap: "2. Lõi dữ liệu & mở rộng"
url: "https://engineering.fb.com/2019/06/06/data-center-engineering/twine/"
tags: "Twine, Tupperware, Cluster management, Container, Resource Broker, TaskControl, Scheduler sharding, Elastic compute, Shared fleet"
concepts: ["nen-tang-noi-bo-cho-service", "chi-phi-ha-tang"]
fulltext: true
---
# Efficient, reliable cluster management at scale with Twine (2019)

**[[meta]] · 2019 · 3. Quy mô lớn · Độ khó: Khó** — [bài gốc](https://engineering.fb.com/2019/06/06/data-center-engineering/twine/)

> Số liệu và nhận định ghi "theo Facebook". Twine đứng dưới [[meta-2020-shard-manager]] trong stack hạ tầng của Facebook.

## Bối cảnh
- Twine chạy container cho gần như mọi service của Facebook, trên hàng triệu server. Từ 2011 hạ tầng đi từ một data center lên **15 địa điểm**. Ba nhóm dùng nó: developer (deploy, di chuyển container khi server hỏng), capacity engineer (cấp quota theo ngân sách) và data center operator (bảo trì ít can thiệp tay).
- Ban đầu mỗi cluster có một scheduler riêng và job không vượt qua cluster; decommission cluster phải làm tay, server nằm nhàn rỗi hàng tháng. Hạ tầng cũng chia thành hàng trăm pool server riêng của từng team.

## Thay đổi chính
- **Kiến trúc:** front end API; *scheduler* (control plane, vòng đời job/container, chia shard theo job); scheduler proxy che việc chia shard để người dùng thấy một control plane; *allocator* gán container vào server; *Resource Broker* là source of truth về server và sự kiện bảo trì (một cái mỗi data center, chạy trên [[meta-2019-delos]], theo bài Delos); agent trên mỗi server.
- **Stateful service:** giao diện **TaskControl** cho phép service state báo "lúc nào thì an toàn" khi Twine muốn restart, update, migrate hay bảo trì; ví dụ server X chứa replica của một database mà replica ở nơi khác đang hỏng và chưa hồi phục: Twine giữ việc nâng cấp X lại, và chỉ nâng cấp X khi quá hạn chót nâng cấp kernel mà replica vẫn chưa hồi phục. Nhiều service dùng gián tiếp qua ShardManager; web tier stateless cũng dùng để điều chỉnh tốc độ update, nên release nhiều lần mỗi ngày mà vẫn khả dụng.
- **Một control plane qua nhiều data center:** Resource Broker gán server vào scheduler một cách động; job khai báo ý định theo fault domain (ví dụ hai fault domain trong một vùng) thay vì chọn zone.
- **Scheduler sharding:** shard control plane theo job, không chia tĩnh pool server theo topology, để scale lên hàng trăm nghìn server mỗi vùng, giới hạn thiệt hại khi bug hoặc mất điện; vẫn một cửa vào.
- **Elastic compute:** ban đêm service lớn (News Feed, Messaging, web) thu nhỏ, server rảnh được cho ML/MapReduce mượn; khi tải tăng thì Resource Broker thu hồi nhanh. Đơn vị cho mượn là cả server vì service lớn được tối ưu dùng cả máy; máy nhỏ tiết kiệm điện (điện là giới hạn của data center) nên overcommit ít hiệu quả.

## Vì sao
- Theo Facebook, khoảng **20%** server mới ở shared pool lúc đăng bài; mục tiêu là một fleet dùng chung toàn cầu, còn phải làm storage, tự động bảo trì, multi-tenant demand control.

## Bài học cho SWE
- Ánh xạ control plane tới server linh hoạt (không gắn cứng vào cluster) giúp decommission và chuyển capacity; control plane chia shard bên trong vẫn có thể giữ một cửa vào.
- Cho service stateful một plugin để tham gia vào quyết định vòng đời, thay vì để scheduler đoán.

## Liên quan
- [[nen-tang-noi-bo-cho-service]] · [[chi-phi-ha-tang]]
- [[meta-2020-shard-manager]] · [[meta-2019-delos]] · [[meta-2021-zippydb]]
