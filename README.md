# XSMB Online

Website tra cứu kết quả xổ số miền Bắc, hiển thị đủ 8 hạng giải / 27 số mỗi kỳ. Dự án này **không có chức năng dự đoán AI**.

## Cấu trúc
- `index.html`: giao diện.
- `assets/`: CSS và JavaScript.
- `data/results.json`: kho kết quả theo ngày.
- `scripts/update_results.py`: lấy dữ liệu và kiểm tra đủ 27 số.
- `.github/workflows/update-results.yml`: tự động cập nhật.

## Lịch tự động
Workflow chạy lúc 12:30 UTC (19:30 giờ Việt Nam). Có thể chạy thủ công tại **Actions → Update XSMB results → Run workflow**.

Mỗi kỳ chỉ được lưu nếu đủ: Đặc biệt 1, giải nhất 1, giải nhì 2, giải ba 6, giải tư 4, giải năm 6, giải sáu 3, giải bảy 4. Các số được lưu dạng chuỗi để giữ số 0 ở đầu. Nếu API thiếu dữ liệu, kho dữ liệu cũ được giữ nguyên.

## Triển khai Cloudflare Pages
- Framework preset: None
- Build command: để trống
- Build output directory: `/` (root)
- Root directory: `/`

Sau khi triển khai, Cloudflare cấp địa chỉ dạng `*.pages.dev`.

## Nguồn dữ liệu
API: https://api.xosovnm.net/api/lottery/region/mien-bac
Tài liệu: https://www.xosovnm.net/nguon-api

Website chỉ phục vụ tra cứu kết quả, không đưa ra dự đoán hay tư vấn đặt cược.
