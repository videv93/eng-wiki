---
type: "source"
company: "Meta"
year: 2016
year_note: "Ngày đăng 2016-08-24 (trong URL); bài đăng lại từ research.facebook.com, giới thiệu paper SIGCOMM 2016. FBNet có từ 2008. Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 74, priority 3)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "4. Hạ tầng & vận hành"
url: "https://engineering.fb.com/2016/08/24/data-center-engineering/robotron-top-down-network-management-at-scale/"
tags: "Robotron, FBNet, Network management, Config generation, Source of truth, Backbone, POP, SIGCOMM, fbpush"
concepts: ["tu-dong-hoa-van-hanh", "deploy-va-release-an-toan"]
fulltext: true
---
# Robotron: Top-down network management at scale (2016)

**[[meta]] · 2016 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2016/08/24/data-center-engineering/robotron-top-down-network-management-at-scale/)

> Theo Facebook, 2016 (tóm tắt paper SIGCOMM 2016).

## Bối cảnh
- Robotron quản lý hàng chục nghìn network device nối hàng trăm nghìn server (data center, backbone, edge POP) trong tám năm. Mục tiêu: giảm công sức và lỗi bằng cách để người ít chạm trực tiếp vào device. Theo bài, task có người làm thì rủi ro cao, có thể gây incident lớn.
- Thời đầu Facebook cấu hình tay bằng script ad-hoc. Năm 2008 có FBNet, object store mô hình hoá ý định của operator; bộ tool quanh nó lớn dần thành Robotron.

## Thay đổi chính
FBNet là source of truth (mỗi thành phần network là một object). Vòng đời:
1. **Design tool chuyển thiết kế thành object:** engineer đưa topology mức cao (số rack mỗi cluster, số uplink mỗi ToR); Robotron tạo object ToR, circuit, interface, IP.
2. **Config generation dựng config theo vendor** từ object, bằng template mở rộng khi có loại device mới.
3. **Deployment đẩy config theo từng phase nhỏ** trước khi tới mọi device, để giảm rủi ro gián đoạn network.
4. **Monitoring kiểm liên tục** để trạng thái thật không lệch thiết kế, ví dụ mọi circuit production phải up và có traffic.

## Vì sao
- Robotron không bắt đầu top-down. FBNet lúc đầu chỉ lưu raw data thu từ device; data đó quá low-level, phụ thuộc vendor, khó dùng, nên team dựng model chuẩn hoá, vendor-agnostic để viết audit tìm misconfiguration và hỏng hardware.
- Sau đó user phản hồi hai việc. Đổi config vẫn phải login từng device và copy-paste, nên team làm hệ deploy có scale và an toàn. Turn-up circuit backbone phải tìm IP point-to-point trống bằng tay; capacity không tăng kịp và nhiều circuit trùng IP, nên design tool cấp IP và circuit theo rule định sẵn và sinh config.
- Bài không nêu số đo hay cái giá của Robotron; usage statistics nằm trong paper.

## Bài học cho SWE
- Khi data thu từ device quá low-level và khác theo vendor thì chuẩn hoá vào model vendor-agnostic trước khi viết audit (vì raw data khó dùng).
- Khi cấp tài nguyên network bằng tay thì chuyển sang design tool cấp theo rule và sinh config (vì làm tay chậm tới mức capacity không theo kịp, lại gây trùng IP).

## Liên quan
- [[tu-dong-hoa-van-hanh]] · [[deploy-va-release-an-toan]]
- [[meta-2018-backbone-zero-touch-provisioning]] · [[meta-2014-configuration-management-chef]] · [[meta-2010-outage-config-error]]
