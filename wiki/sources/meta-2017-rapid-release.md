---
type: "source"
company: "Meta"
year: 2017
year_note: "Ngày đăng 2017-08-31 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 76, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "6. Hạ tầng & vận hành"
url: "https://engineering.fb.com/2017/08/31/web/rapid-release-at-massive-scale/"
tags: "Continuous delivery, Push from master, Cherry-pick, Release branch, Gatekeeper, Flytrap, Dogfooding, Mobile release, Release engineering"
concepts: ["deploy-va-release-an-toan", "ci-va-build-quy-mo-lon"]
fulltext: true
---
# Rapid release at massive scale (2017)

**[[meta]] · 2017 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2017/08/31/web/rapid-release-at-massive-scale/)

> Theo Facebook, 2017. Số liệu là theo bài. Bài trước về nhịp release mobile: [[meta-2012-timed-mobile-releases]].

## Bối cảnh
- Nhiều năm, facebook.com push ba lần một ngày: engineer xin cherry-pick các change đã qua test từ master vào release branch (500–700 cherry-pick mỗi ngày), mỗi tuần cắt release branch mới.
- Đến 2016, master nhận hơn 1.000 diff mỗi ngày, push tuần có khi 10.000 diff. Theo bài, công sức thủ công để điều phối push như vậy không còn bền vững.

## Thay đổi chính
Tháng 4/2016 Facebook chuyển facebook.com sang "push from master" gần liên tục. Rollout kéo dài khoảng một năm (50% nhân viên, rồi 0,1% → 1% → 10% traffic); tháng 4/2017, trong ba ngày, 100% web server chạy code từ master. Mỗi lần push mang tens đến hàng trăm diff, mỗi vài giờ:
1. Diff qua test tự động và land vào master được push cho nhân viên; push-blocking alert và nút emergency stop chặn release xấu.
2. Nếu ổn, push tới 2% production để bắt edge case mà test và dogfooding bỏ sót.
3. Rollout 100% trong vài giờ; Flytrap gom user report và báo bất thường.
4. Nhiều change nằm sau Gatekeeper, nên có incident thì tắt gatekeeper thay vì revert hay fix forward.

Mobile vẫn dùng branch/cherry-pick và push production mỗi tuần (đã đi từ bốn tuần xuống hai, rồi một). Mỗi commit chạy build, static analysis (Infer) và test song song; riêng Android 50.000–60.000 build mỗi ngày. Release candidate hằng ngày đến canary user, gồm khoảng 1 triệu Android beta tester.

## Vì sao
- Gom ngày càng nhiều code vào mỗi lần giao không scale khi team lớn thêm.
- Hết hotfix ngoài giờ push, và engineer ở mọi múi giờ không phải chờ giờ push cố định.
- Mobile: số engineer tăng 15 lần, nhưng theo dữ liệu 2012–2016 của Facebook, năng suất mỗi engineer và số critical issue mỗi release gần như không đổi.
- Cái giá: mobile chưa làm được như web vì tool mobile hạn chế rapid iteration, còn web thì Facebook sở hữu toàn stack. Bài không nêu tỉ lệ rollback hay số incident trước/sau khi chuyển.

## Bài học cho SWE
- Khi master nhận nhiều diff mỗi ngày và release branch cần người điều phối thủ công thì push từ master theo từng tầng (nhân viên → 2% → 100%) kèm nút dừng (vì release càng gom nhiều code thì công sức điều phối càng tăng).
- Khi muốn tách rủi ro của code mới khỏi release thì để change sau feature flag (vì có incident chỉ cần tắt flag).

## Liên quan
- [[deploy-va-release-an-toan]] · [[ci-va-build-quy-mo-lon]]
- [[meta-2012-timed-mobile-releases]]
