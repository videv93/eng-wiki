---
type: "source"
company: "Meta"
year: 2017
year_note: "Ngày đăng 2017-09-26 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 76, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "5. Frontend & client"
url: "https://engineering.fb.com/2017/09/26/web/react-16-a-look-inside-an-api-compatible-rewrite-of-our-frontend-ui-library/"
tags: "React 16, React Fiber, Rewrite, Feature flag, Jest, Dogfooding, Gradual rollout, A/B test, messenger.com"
concepts: ["kien-truc-frontend", "migration-khong-downtime", "deploy-va-release-an-toan"]
fulltext: true
---
# React 16: viết lại phần lõi, giữ nguyên API (2017)

**[[meta]] · 2017 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2017/09/26/web/react-16-a-look-inside-an-api-compatible-rewrite-of-our-frontend-ui-library/)

> Theo Facebook, 2017. Số liệu là theo bài.

## Bối cảnh
- Repo web chính của Facebook có hơn 30.000 React component. React 16 viết lại toàn bộ phần lõi (tên lúc phát triển: React Fiber) nhưng giữ public API gần nguyên, vì không thể buộc người dùng viết lại component.
- Lõi mới hỗ trợ asynchronous rendering và các tính năng khó thêm trước đó (error boundary, trả nhiều component từ `render`).

## Thay đổi chính
1. **Feature flag, không dùng long-running branch** (vì merge conflict): code mới nằm cạnh code cũ trong cùng repo, một entry point kiểm tra flag `useFiber` để chọn renderer.
2. **Bộ test Jest làm đích:** renderer mới bắt đầu là skeleton, thêm tính năng dần cho tới khi test qua.
3. **Theo dõi tiến độ:** một file text trong git liệt kê các test đang qua; mỗi pull request sửa test phải thêm tên test vào file, CI kiểm file luôn cập nhật. Số test đi từ khoảng 700/1.500 lên khoảng 2.000 (thêm 500 test mới).
4. **Dogfooding sớm:** khi khoảng một nửa test qua, bật Fiber trên facebook.com cho vài người trong team.
5. **Rollout từng bước:** messenger.com trước (ít component hơn), rồi nhân viên, một phần nhỏ public, toàn bộ facebook.com, sau đó app mobile (React Native). Mỗi bước dùng A/B test theo dõi metric và error log.

## Vì sao
- Nhiều regression do khác biệt nhỏ không được tài liệu hoá, ví dụ thứ tự gọi lifecycle của sibling. Có chỗ renderer mới sửa cho giống bản cũ; có chỗ sửa component giòn và ghi breaking change nhỏ vào release note.
- Rollout đầu trên messenger.com cho thấy regression nhỏ do bug của React; sau khi sửa và reset experiment, hiệu năng tương đương nên mới mở rộng.
- Theo bài, với hơn 2 tỉ user thì rollout 0,1% đã là hàng trăm nghìn user; thay đổi hạ tầng mà làm đổi hành vi user thường là bug.
- Bài không nêu chi phí nhân lực hay tổng thời gian. Lúc release Facebook vẫn chạy chế độ synchronous để tương thích code cũ.

## Bài học cho SWE
- Khi viết lại phần lõi mà API phải giữ nguyên thì dùng bộ test hiện có làm tiêu chí parity và commit danh sách test đang qua vào repo (vì thay đổi danh sách được review và CI bắt regression ngay).
- Khi đổi hạ tầng mà user không được thấy khác biệt thì rollout theo nhóm kèm A/B test (vì metric sản phẩm đổi là dấu hiệu có bug).

## Liên quan
- [[kien-truc-frontend]] · [[migration-khong-downtime]] · [[deploy-va-release-an-toan]]
- [[meta-2015-react-native]] · [[meta-2016-react-native-performance]]
