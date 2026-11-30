# Tiền xử lý dữ liệu

**Trần Vinh Quang · MSSV 24127523**

Đồ án cá nhân môn Khai thác dữ liệu ứng dụng.

## Phần A · Dữ liệu bảng Adult Census Income

Mỗi dòng Adult mô tả một quan sát với 14 thuộc tính đầu vào. Nhãn thu nhập cho biết thu nhập hằng năm có vượt 50.000 USD hay không. Hai chương khảo sát cách xử lý giá trị thiếu, ngoại lai và đặc trưng ảnh hưởng thế nào đến dữ liệu và kết quả phân loại. [Bộ dữ liệu Adult tại UCI](https://archive.ics.uci.edu/dataset/2/adult)

1. [Khám phá dữ liệu Adult](01_EDA_tabular.ipynb). Sáu biến số phân phối ra sao, những thuộc tính nào thiếu và hai cách ghi học vấn mang thông tin gì?
2. [Tiền xử lý và đánh giá](02_preprocessing_tabular.ipynb). Các phương pháp điền khuyết, phát hiện ngoại lai, chuẩn hóa, mã hóa và chọn đặc trưng cho kết quả khác nhau thế nào trên cùng dữ liệu?

Các thí nghiệm so sánh phương pháp dùng 32.561 dòng train theo cách chia gốc của UCI. Mỗi bảng kết quả ghi rõ phạm vi đánh giá để phân biệt điểm trên một lần chia với F1 trung bình qua năm fold.
