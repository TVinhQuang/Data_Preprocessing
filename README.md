# Đồ án cá nhân – Tiền xử lý dữ liệu

Đồ án môn Khai thác dữ liệu ứng dụng khảo sát tác động của các phương pháp tiền xử lý trên hai dạng dữ liệu. Phần bảng dùng Adult Census Income để dự đoán thu nhập trên 50K. Phần văn bản đã chọn IMDb Movie Reviews cho bài toán phân loại cảm xúc. [Đề bài và tiêu chí chấm](preprocessing.md)

| Nội dung | Tiến độ ngày 28/11/2026 |
|---|---|
| [01 · Khám phá dữ liệu Adult](book/01_EDA_tabular.ipynb) | Đã hoàn thành kiểm tra dữ liệu, phân phối, tương quan, mẫu thiếu và tổng kết EDA. |
| [02 · Tiền xử lý Adult](book/02_preprocessing_tabular.ipynb) | Đã hoàn tất nhận xét về điền khuyết, ngoại lai, chuẩn hóa và mã hóa. Mục 8 đã có kết quả chọn đặc trưng qua 5 fold, bảng xếp hạng và hình PCA/t-SNE. Đang chờ nhận xét cuối mục. |
| Văn bản IMDb | Đã chọn dữ liệu. Phân tích văn bản là giai đoạn sau. |

File quy trình ghi lại từng bước đã thực hiện, kết quả chính và phần còn lại trước khi nộp Jupyter Book. [Xem quy trình](QUY_TRINH.md)

## Đọc và chạy hai notebook

Có thể mở hai liên kết trong bảng để xem các biểu đồ và kết quả đã lưu. Để tái hiện thí nghiệm, mở notebook 01 rồi notebook 02 trong Jupyter hoặc VS Code, chọn kernel Python 3.12.10 và chạy các ô từ trên xuống trong từng notebook. Các ô đầu tải dữ liệu Adult từ UCI và cần kết nối mạng. Các gói dùng trực tiếp gồm NumPy, pandas, SciPy, scikit-learn, Matplotlib, missingno, threadpoolctl và IPython.

Adult có 32.561 dòng train và 16.281 dòng test theo cách chia gốc. Thí nghiệm chọn đặc trưng ở Mục 8 dùng năm fold phân tầng trên tập train. IMDb có 25.000 bài đánh giá có nhãn trong mỗi tập train và test. [Adult tại UCI](https://archive.ics.uci.edu/dataset/2/adult) · [IMDb tại Hugging Face](https://huggingface.co/datasets/stanfordnlp/imdb)
