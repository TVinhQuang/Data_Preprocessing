# Trạng thái đồ án cá nhân · Tiền xử lý dữ liệu

- Phần A đã hoàn thiện và tạm chốt ngày 30/11/2026. Tác giả Trần Vinh Quang, MSSV 24127523. [Quy trình](QUY_TRINH.md) · [Checklist và bằng chứng](KIEM_TRA_PHAN_A.md).
- Đã sửa giới hạn đánh giá ở Mục 7–8 và thêm bốn phần số liệu trong hai notebook. Giữ nguyên hướng Little giảng viên duyệt, thuật toán và seed.
- Đã cài requirements trong .venv-book biệt lập. pip check đạt. Notebook 01 chạy liền mạch 14/14 ô (43,7 s), notebook 02 chạy 32/32 ô (963,2 s), không có ô lỗi. Các số cũ khớp ở độ chính xác đã lưu. UMAP có cảnh báo widget thanh tiến độ.
- Sau lần chạy đã build lại Jupyter Book cục bộ từ output đã lưu. Đã kiểm tra 3 trang, 12 hình, hai bảng HTML, các số mới và liên kết chương. Bản đọc nằm tại book/_build/html/index.html.
- Đã bổ sung bảng Levene ở 02 §7.1. Riêng lần cập nhật này đã chạy lại ba ô liên quan từ kernel sạch, đối chiếu đủ 30 dòng W, p gốc và p Bonferroni với `levene7`. Build với `--warningiserror` trả mã 0. HTML có cả bảng p Bonferroni ban đầu và bảng chi tiết.
- Checklist gồm 22 Đạt, 1 Đạt một phần (xuất bản GitHub Pages còn thiếu), 1 Nâng cao. Chưa triển khai IMDb và tái cân bằng Adult. Bước nghiên cứu sau là kiểm tra hai tập IMDb có nhãn khi người học bắt đầu Phần B.
