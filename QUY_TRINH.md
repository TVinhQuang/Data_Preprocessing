# Quy trình đồ án cá nhân – Tiền xử lý dữ liệu

**Phần (a) · Adult.** Đã hoàn thiện notebook EDA theo phản hồi của giảng viên. Mục 4 có bảng kiểu dữ liệu, số dòng thiếu và tỉ lệ thiếu trên train cho cả 14 thuộc tính đầu vào. [Mở notebook EDA](book/01_EDA_tabular.ipynb)

**Phần (a) · Tiền xử lý.** Đã hoàn tất Mục 5–8. Bảng năm lần che ở Mục 5.3.1 đã hiển thị đủ. Nhận xét cuối Mục 8 khớp với bảng F1 và kết quả của ba phép chiếu. Phần mất cân bằng lớp là mục nâng cao còn mở. [Mở notebook tiền xử lý Adult](book/02_preprocessing_tabular.ipynb)

**Phần (b) · IMDb.** Sau Text EDA, chuẩn hóa và tokenization, Mục 3 so sánh ba chính sách stop words với MultinomialNB trên test gốc. Mục 4 đo tác động của Porter, Snowball và WordNet bằng Logistic Regression trên năm fold của train. Hai mục có mô hình và phạm vi đánh giá riêng. Bước kế tiếp của đề là biểu diễn văn bản. [Khám phá IMDb](book/03_EDA_text.ipynb) · [Tiền xử lý IMDb](book/06_text_preprocessing.ipynb)

Đã bổ sung bốn phần số liệu, làm rõ việc chọn cách điền và đơn vị đánh giá theo dòng. Dự án có trang giới thiệu và mục lục cho hai chương Adult. [Checklist, kết quả kiểm tra leakage và bằng chứng chạy lại](KIEM_TRA_PHAN_A.md)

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
| Xong | 8. Chọn và giảm chiều đặc trưng | Đã lưu đồ thị F1, heatmap thứ hạng và đối chứng học vấn. Mục 8.2 có giả thuyết ANOVA/Chi-square và số đếm kỳ vọng của fold 1. Mục 8.4 giải thích giới hạn khi so các bộ lọc. Mục 8.5 trình bày UMAP tự cài bằng NumPy và SciPy. Trên cùng mẫu 2.000 dòng, silhouette theo nhãn của UMAP đạt 0,2183. |
| Chưa làm | Nâng cao · Mất cân bằng lớp | So sánh SMOTE, ADASYN và lấy mẫu giảm nếu thực hiện mục điểm thưởng. Đánh giá trên tập test gốc. |

## Phần (b) · Văn bản IMDb Movie Reviews · 30%

| Trạng thái | Bước | Kết quả hoặc việc cần làm |
|---|---|---|
| Xong | 1. Chọn và kiểm tra dữ liệu | Bản Stanford có 50.000 dòng, 49.582 nội dung nguyên văn phân biệt và 0 khóa trùng. Train có 92 nội dung lặp (96 dòng sau lần đầu), test có 191 (199 dòng sau lần đầu). Có 123 nội dung xuất hiện ở cả hai tập, tương ứng 123 dòng mỗi phía. Số nội dung mang hai nhãn là 0. [Nguồn dữ liệu Stanford](https://ai.stanford.edu/~amaas/data/sentiment/) |
| Xong | 2a. Kiểm tra dữ liệu và độ dài văn bản | Mỗi tập có 12.500 bài mỗi lớp và 0 văn bản trống. Trên train, hai lớp có cùng trung vị 174 từ. Kiểm định Mann–Whitney U cho p gốc 0,6548 theo số từ và 0,8757 theo số ký tự, cả hai bằng 1 sau hiệu chỉnh Bonferroni. |
| Xong | 2b. Khám phá từ vựng | Hai bảng top 50 có 46 từ chung, gồm cả `br` từ thẻ HTML. Cả hai word cloud đặt đủ 50/50 từ, số cặp hộp chồng lấn và số hộp vượt khung đều bằng 0. Với 5 từ nhân tạo, hai lần vẽ cho cùng vị trí và cỡ chữ. Ca khung quá nhỏ báo lỗi đúng như mô tả. |
| Xong | 2b. TTR và Zipf | TTR toàn lớp tiêu cực / tích cực là 1,960% / 1,981%. Ở 10 lần rút 100.000 token không hoàn lại mỗi lớp (seed 42), TTR trung bình lần lượt là 11,783% / 12,554%, với độ lệch chuẩn mẫu 0,054 / 0,065 điểm phần trăm. Trên hạng 10–1.000, số mũ Zipf tương ứng là 1,081 / 1,060. |
| Xong | 3a. Chuẩn hóa văn bản | Từ vựng train giảm từ 100.965 xuống 80.723 dạng, tổng token từ 5.941.001 xuống 5.807.251. Trung vị từ 177 xuống 173 token và từ 979 xuống 935 ký tự. Bỏ HTML trước khi chuyển chữ thường. Giữ nội dung hashtag có chữ và chuẩn hóa điểm nguyên trên thang 5 hoặc 10. Cả 25.000 bài train còn nội dung và ổn định khi làm sạch lần hai. |
| Xong | 3a. Đối chiếu trùng lặp | Nhóm nội dung trùng tăng từ 92 lên 95 trong train và từ 191 lên 194 trong test. Trước và sau đều có 123 nội dung chung giữa hai tập, 0 nội dung mang nhãn mâu thuẫn. Mọi bài vẫn thuộc split gốc. |
| Xong | 3b. So sánh chiến lược tokenization | Tỷ lệ OOV theo lượt trên test lần lượt là 0,906080% (từ), 96,438536% (câu), 0,000045% (ký tự) và 0,000183% (BPE tự cài). BPE học 2.000 lần gộp, phát ra 2.073 dạng trên train và cho trung bình 328,02 mảnh mỗi review test. |
| Xong | 3b. Đối chứng chung đầu vào | Với `text_sentence`, Treebank có 19.713/25.000 review test chứa OOV, so với 15.232 trên `text_clean`. BPE học lại 2.000 merges trên train của cột này, có trung vị 266 mảnh và P95 bằng 956,05 trên test. Có bảng thống kê theo train/test, số review có OOV và đồ thị phân phối độ dài. |
| Xong | 3b. Khảo sát kích thước BPE | Trên `text_clean`, các mô hình 1.000, 5.000 và 10.000 ký hiệu đạt mục tiêu sau 924, 4.924 và 9.924 lần gộp. Độ dài trung bình trên test lần lượt là 388,81, 279,76 và 256,43 mảnh mỗi bài. Cả ba có 14 lượt `<unk>`, còn OOV theo từ vựng quan sát lần lượt có 14, 16 và 25 lượt. Mốc 2.000 merges giữ nguyên. |
| Xong | 4a. Stop words và thông tin | A/B/C có 74.506 / 74.194 / 74.199 dạng trên train. C giữ thêm 52.153 lượt của năm từ phủ định so với B. Cả ba đều giữ `n't`. Mục 3.6–3.7 có độ dài review, tần suất từng từ, top 30 MI theo bit và số review chứa từng từ. |
| Xong | 4a. Đánh giá Naive Bayes | Học từ vựng riêng trong mỗi fold. Macro-F1 trung bình của A/B/C qua năm fold có nhóm là 0,84393 / 0,85805 / 0,85840. Khi hai bài có `text_clean` khác nhau trở thành cùng chuỗi sau lọc, cách chia theo văn bản sạch có thể tách chúng sang hai fold. Có một cặp như vậy ở B. |
| Xong | 4a. Đối chứng test | Loại khỏi phép tính đối chứng 123 dòng test trùng `text_clean` với train (95 tiêu cực, 28 tích cực). Trên 24.877 bài còn lại, macro-F1 của A/B/C là 0,81126 / 0,82126 / 0,82203. Test chính thức vẫn gồm đủ 25.000 bài. |
| Xong | 4b. Stemming và lemmatization | Trong 74.506 dạng từ train, tỷ lệ dạng nằm trong nhóm gộp là 47,846% với Porter, 48,764% với Snowball và 20,298% với WordNet (danh từ). Tỷ lệ giảm từ vựng tương ứng là 31,576%, 32,439% và 10,205%. |
| Xong | 4b. Tác động đến phân loại | Macro-F1 trung bình qua cùng năm fold của Logistic Regression là 0,88188 với token gốc, 0,87859 với Porter, 0,87783 với Snowball và 0,88219 với WordNet. WordNet cao hơn mốc gốc ở hai trong năm fold. Mục 4.3 có điểm, số dạng và kích thước tập theo fold. |
| Xong | 4b. WordNet theo POS | Gán POS trên toàn chuỗi trước khi lọc và cache theo cặp từ–POS. Có 5.702 dạng nguồn có nhiều lemma, 25.038 dạng thuộc ít nhất một nhóm gộp (33,605%) và còn 64.494 dạng đầu ra. Mục 4.7–4.8 trình bày cách đếm, top 20 và ví dụ gộp sai nghĩa. |
| Xong | 4b. Đối chứng stop words | Với mọi token, WordNet danh từ / WordNet + POS đạt macro-F1 0,88219 / 0,87919. Khi lọc bảo toàn phủ định, hai điểm là 0,87699 / 0,87519. Chuẩn hóa POS mất 414,17 giây so với 4,13 giây ở đối chứng danh từ. Cả mười tổ hợp đều có 95 nhóm review trùng sẵn, 0 nhóm mới. |
| Chưa làm | 5. Biểu diễn văn bản | So sánh BoW, TF-IDF và Word2Vec qua số chiều, độ thưa, cosine similarity, t-SNE và silhouette score. |
| Chưa làm | Nâng cao · Sentence Transformer | So sánh với TF-IDF qua K-Means và Linear SVM. Đề ghi nâng cao và cũng nhắc mục này trong bảng chấm. |

## Jupyter Book và nộp bài · 40% cho chất lượng mã và book

- [x] Tạo mốc mã nguồn đến Mục 8, gồm hai notebook có output, đề bài, README và tài liệu theo dõi tiến độ. [Repository đồ án](https://github.com/TVinhQuang/Data_Preprocessing)
- [x] Ghi họ tên Trần Vinh Quang, MSSV 24127523, hướng dẫn cài môi trường và lệnh chạy, build trong README.
- [ ] Hoàn thiện các chương của hai phần. Mỗi kỹ thuật có lý thuyết, code, kết quả và nhận xét so sánh.
- [x] Hai chương Adult và EDA IMDb đã chạy từ kernel sạch ở các lần trước, lần lượt 14/14, 33/33 và 22/22 ô. BPE đã được kiểm tra trên 500 corpus và MI trên 100 ma trận. Với phần POS, chương 06 đã chạy liền mạch 45/45 ô trong 2.316,5 giây. Kiểm thử trên 40 bài nhân tạo, 200 ánh xạ ngẫu nhiên và trường hợp một dạng thuộc nhiều nhóm đều đạt. Đã đối chiếu điểm A–D cũ, SD mẫu, trung bình và ma trận OOF cho hai thí nghiệm. Cả 50 lượt fit hội tụ. Mã kiểm tra 77 ô cũ khớp. Sách build với `--warningiserror`, 74 bảng và 26 hình HTML khớp output.
- [ ] Khi hoàn thiện cả hai phần, build cuốn sách đầy đủ, xuất bản và kiểm tra link GitHub Pages.
- [ ] Nộp một link GitHub Pages của cuốn book lên Moodle.

Cập nhật ngày 01/12/2026. Khi hoàn thành hoặc chuyển bước, cập nhật dòng trạng thái tương ứng và việc cần làm ở đầu trang. [Đề bài và tiêu chí chấm](preprocessing.md)
