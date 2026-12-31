---
type: "source"
company: "Appian"
year: 2019
year_note: "`datePublished` 2019-11-08 trong bản lưu của blog careers.appian.com (chuyển sang blog này 2021-07-30); bản gốc trên Medium."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://careers.appian.com/blog/the-tech-corner/chaos-testing-a-distributed-system-with-jepsen-part-ii/"
tags: "Jepsen, Docker Compose, Kafka, Zookeeper, Leiningen, Private repo, Jenkins Pipeline, Nemesis crash, CI"
concepts: ["kiem-thu-do-tin-cay", "ci-va-build-quy-mo-lon"]
fulltext: true
---
# Chaos Testing a Distributed System with Jepsen — Part II

**[[appian]] · 2019 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://careers.appian.com/blog/the-tech-corner/chaos-testing-a-distributed-system-with-jepsen-part-ii/)

> Phần 2 của series; phần 1: [[appian-2019-jepsen-chaos-testing-phan-1]]. Phần 3 (lỗi tìm được): [[appian-2019-jepsen-chaos-testing-phan-3]].

## Bối cảnh
- Sau khi chọn Jepsen, việc khó là đưa nó vào hạ tầng thật: hệ cần test (SUT) phụ thuộc Kafka và Zookeeper, binary và thư viện nằm trong kho nội bộ có xác thực, và test phải chạy liên tục chứ không chỉ trên máy dev.

## Thay đổi chính
- **Dịch vụ đi kèm ngoài tầm Jepsen:** Kafka và Zookeeper chạy HA ở production nhưng không phải đối tượng test, nên thêm vào `docker-compose` của Jepsen dưới dạng container một node mà nemesis không đụng tới.
- **Tải binary từ kho nội bộ:** hàm `install-archive` của Jepsen không nhận credential; Appian sửa Jepsen (gửi PR lên upstream) để nhận username/password. Credential truyền vào container qua biến môi trường từ script khởi động, không commit vào repo; thư viện client lấy từ Artifactory qua cấu hình `project.clj` của Leiningen đọc biến môi trường.
- **Đưa vào Jenkins Pipeline:** job nhận tham số phiên bản, thời lượng, số node (3 hoặc 5); chỉ chạy trên `master` (có cờ ép chạy nhánh khác); một script Python chờ mọi container `healthy` rồi mới chạy test; copy kết quả ra và lưu artifact.
- **Phân loại kết quả:** `:valid? false` → **UNSTABLE** (test chạy hết và phát hiện vi phạm linearizability); nemesis crash, hết bộ nhớ hay không có file kết quả → **FAILURE** (kết quả không đáng tin, phải chạy lại). Lý do: nemesis chết giữa chừng thì test có thể "qua" chỉ vì hệ không bị gây lỗi.

## Vì sao
- Theo Appian, chạy Jepsen trên mỗi thay đổi vào `master` làm tăng độ tin cậy vào hệ; container hoá để local và CI giống nhau.

## Bài học cho SWE
- Một test chaos phải tự kiểm rằng chaos đã thật sự xảy ra; "xanh" khi tác nhân gây lỗi chết là false positive.
- Tách ba trạng thái kết quả (đúng, phát hiện lỗi, test hỏng) để người đọc CI biết phải sửa hệ hay sửa test.

## Liên quan
- [[appian-2019-jepsen-chaos-testing-phan-1]] · [[tigerbeetle-2026-protocol-aware-dst]] · [[riotgames-2021-runeterra-cicd]]
- [[kiem-thu-do-tin-cay]] · [[ci-va-build-quy-mo-lon]]
