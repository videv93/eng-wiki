---
type: "source"
company: "Meta"
year: 2011
year_note: "Ngày đăng 2011-09-06 (trong URL). Bài ngoài sheet, lấy cho dòng thời gian của Meta (đợt 60)."
stage: "3. Quy mô lớn"
difficulty: "Trung bình"
assessed_by: wiki
roadmap: "3. Vận hành & độ tin cậy"
url: "https://engineering.fb.com/2011/09/06/web/keeping-the-site-reliable-while-moving-fast/"
tags: "User-visible errors, Error logging, Sampling, Scribe, Hive, Anomaly detection, Reliability metrics"
concepts: ["observability-va-monitoring"]
fulltext: true
---
# Keeping the Site Reliable While Moving Fast (2011)

**[[meta]] · 2011 · 3. Quy mô lớn · Độ khó: Trung bình** — [bài gốc](https://engineering.fb.com/2011/09/06/web/keeping-the-site-reliable-while-moving-fast/)

> Số liệu là "theo Facebook", năm 2011.

## Bối cảnh
- Deploy hằng ngày và hệ ngày càng nhiều backend service, nên site hỏng theo kiểu tinh vi mà vài graph tổng không thấy; số lỗi chỉ phát hiện khi user phàn nàn tăng dần. Từ 2010 Facebook làm một chương trình đo lỗi user nhìn thấy được.

## Thay đổi chính
- **Đo lỗi ở cả server và browser:** lỗi khi sinh trang (kể cả do backend hỏng), lỗi JavaScript, network, timeout tải tài nguyên. Ghi mẫu 1% qua Scribe kèm loại browser, quốc gia, endpoint, cluster, stack trace (khoảng 600 GB/ngày), xử lý bằng Hive.
- **Metric độ tin cậy:** tỉ lệ request trang không lỗi, tỉ lệ request thành công của từng backend, tỉ lệ user gặp ít nhất một lỗi trong phiên 15 phút.
- **Sửa lỗi đã có từ lâu:** ví dụ lỗi database vì thiếu replica local khi replication lag, nên cho PHP kết nối replica ở xa; thêm rate limiting và failover nhanh sang máy bên cạnh cho backend.
- **Chống regression:** pipeline lỗi được làm thành gần realtime (trễ không quá 10 phút), hơn 1.500 trend line, một hệ ML nội bộ phát hiện bất thường và bắn alert theo mức độ.

## Vì sao
- Mục tiêu là bắt lỗi trước khi user thấy. Theo Facebook, số lỗi user nhìn thấy giảm 5 lần trong khoảng một năm.

## Bài học cho SWE
- Đo lỗi từ phía user, không chỉ đo server còn sống.
- Lỗi đã kiểm soát được vẫn cần trend line và alert để không quay lại khi code ship hằng ngày.

## Liên quan
- [[observability-va-monitoring]]
- [[meta-2010-outage-config-error]] · [[meta-2025-drp-root-cause]]
