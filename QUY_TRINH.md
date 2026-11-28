# Quy trình đồ án cá nhân – Tiền xử lý dữ liệu

**Phần (a) · Adult.** Đã hoàn thiện notebook EDA theo phản hồi của giảng viên. Mục 4 có bảng kiểu dữ liệu, số dòng thiếu và tỉ lệ thiếu trên train cho cả 14 thuộc tính đầu vào. [Mở notebook EDA](book/01_EDA_tabular.ipynb)

**Phần (a) · Tiền xử lý.** Mục 8 đã có bảng F1 theo số thuộc tính, kết quả đối chứng hai cột học vấn và hình PCA/t-SNE. Việc tiếp theo là viết ô “Nhận xét kết quả chọn và giảm chiều đặc trưng” ở cuối notebook. [Mở notebook tiền xử lý Adult](book/02_preprocessing_tabular.ipynb)

## Phần (a) · Dữ liệu bảng Adult Census Income · 30%

| Trạng thái | Bước | Kết quả hoặc việc cần làm |
|---|---|---|
| Xong | 1. Chọn và kiểm tra dữ liệu | Đã tải dữ liệu từ UCI và lưu nhận xét ở mục 1. Có 48.842 dòng, 14 thuộc tính đầu vào. Hai cột vượt ngưỡng thiếu 5% là `occupation` (5,75%) và `workclass` (5,73%). |
| Xong | 2. Phân phối và thống kê mô tả | Đã có 6 kiểm định phân phối (đều có p < 0,05), histogram, bảng mô tả và boxplot theo thang riêng. Có thêm hai boxplot cho phần vốn dương vì IQR của cả hai cột trên toàn train bằng 0. |
| Xong | 3. Phân tích tương quan | Đã đối chiếu nhận xét với 15 cặp. Cặp mạnh nhất là `education-num` và `hours-per-week` (Pearson 0,148 và Spearman 0,167). Không cặp nào vượt ngưỡng 0,90. |
| Xong theo phản hồi của giảng viên | 4. Phân tích cơ chế thiếu | Giảng viên xác nhận chỉ cần làm rõ phạm vi áp dụng Little và thống kê tỉ lệ thiếu kèm kiểu dữ liệu. Đã bổ sung bảng trên train. Chỉ ba cột phân loại có thiếu tự nhiên. Báo cáo giữ ba phép hoán vị làm bằng chứng bổ trợ. |
| Xong | Tổng kết EDA · Mục 5 của notebook 01 | Đã xác nhận 16 cặp nhãn–mã học vấn tương ứng một-một trên train. Bảng tổng kết nối từng phát hiện với một thí nghiệm dự kiến và điều cần kiểm chứng. |
| Xong | 5. So sánh cách điền khuyết · notebook 02 | Bảy cấu hình số trên năm mặt nạ MCAR, hai kịch bản cho việc làm và 30 lần che quốc gia. Đã lưu trung bình, SD và nhận xét. Chọn mode toàn cột cho `workclass`, `native-country` và mode theo nhóm cho `occupation`. |
| Xong | **6. Phát hiện ngoại lai** | Đã lưu biểu đồ chín cấu hình, heatmap Jaccard, KS đối chứng với bỏ ngẫu nhiên và chín tổ hợp DBSCAN. Giữ min_samples = 12, thay eps quanh mốc gốc ±10% cho tỉ lệ nhiễu từ 4,42% đến 7,58%. |
| **Hoàn tất** | 7. Chuẩn hóa và mã hóa | Đã so sánh năm cấu hình chuẩn hóa với dữ liệu gốc và năm cách mã hóa trên cùng tập đánh giá. Nhận xét của người học khớp với kết quả về hai cột vốn, kiểm định Levene, F1 và thông tin học vấn trùng lặp. |
| **Chờ nhận xét** | 8. Chọn và giảm chiều đặc trưng | Đã lưu đồ thị F1, heatmap thứ hạng của sáu phương pháp, đối chứng học vấn và hai hình PCA/t-SNE. Mục 8.4 giải thích giới hạn khi các bộ lọc dùng tập thuộc tính ứng viên khác nhau. |
| Chưa làm | Nâng cao · Mất cân bằng lớp | So sánh SMOTE, ADASYN và lấy mẫu giảm nếu thực hiện mục điểm thưởng. Đánh giá trên tập test gốc. |

## Phần (b) · Văn bản IMDb Movie Reviews · 30%

| Trạng thái | Bước | Kết quả hoặc việc cần làm |
|---|---|---|
| Xong | 1. Chọn dữ liệu | Đã chốt IMDb, gồm 25.000 bài đánh giá có nhãn cho train và 25.000 cho test. [Nguồn dữ liệu](https://huggingface.co/datasets/stanfordnlp/imdb) |
| Chưa làm | 2. Tải và khám phá văn bản | Tạo notebook, kiểm tra số mẫu và nhãn. Phân tích độ dài theo nhãn, Mann–Whitney U, word cloud, top 50 từ, độ phong phú từ vựng và định luật Zipf. |
| Chưa làm | 3. Làm sạch và tách token | Đo thay đổi sau mỗi bước làm sạch. So sánh 4 cách tách token theo kích thước từ vựng, tỉ lệ token ngoài từ vựng và độ dài chuỗi. |
| Chưa làm | 4. Xử lý từ | Đo tác động khi bỏ stop words. So sánh stemming và lemmatization bằng tỉ lệ từ bị gộp và kết quả phân loại. |
| Chưa làm | 5. Biểu diễn văn bản | So sánh BoW, TF-IDF và Word2Vec qua số chiều, độ thưa, cosine similarity, t-SNE và silhouette score. |
| Chưa làm | Nâng cao · Sentence Transformer | So sánh với TF-IDF qua K-Means và Linear SVM. Đề ghi nâng cao và cũng nhắc mục này trong bảng chấm. |

## Jupyter Book và nộp bài · 40% cho chất lượng mã và book

- [x] Tạo mốc mã nguồn đến Mục 8, gồm hai notebook có output, đề bài, README và tài liệu theo dõi tiến độ. [Repository đồ án](https://github.com/TVinhQuang/Data_Preprocessing)
- [ ] Hoàn thiện README dùng khi nộp bài với họ tên, MSSV, hướng dẫn cài đặt môi trường và build Jupyter Book.
- [ ] Hoàn thiện các chương của hai phần. Mỗi kỹ thuật có lý thuyết, code, kết quả và nhận xét so sánh.
- [ ] Chạy lại toàn bộ notebook từ đầu, build book và kiểm tra trang đã xuất bản trên GitHub Pages.
- [ ] Nộp một link GitHub Pages của cuốn book lên Moodle.

Cập nhật ngày 28/11/2026. Khi hoàn thành hoặc chuyển bước, cập nhật dòng trạng thái tương ứng và việc cần làm ở đầu trang. [Đề bài và tiêu chí chấm](preprocessing.md)
