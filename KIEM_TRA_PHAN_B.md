# Đối chiếu Phần B · Văn bản IMDb

**Tạm chốt ngày 03/12/2026.** Hai chương IMDb đã có kết quả cho cả ba nhóm tiêu chí 10% của phần văn bản, bao gồm so sánh Sentence Transformer bằng K-Means và Linear SVM. Điểm cần phân biệt khi đối chiếu nguyên văn đề là lựa chọn tự cài BPE. [Đề và rubric](preprocessing.md) · [Chương 03 · Text EDA](book/03_EDA_text.ipynb) · [Chương 06 · Tiền xử lý văn bản](book/06_text_preprocessing.ipynb)

| Yêu cầu | Vị trí | Đánh giá và bằng chứng |
|---|---|---|
| Chọn dữ liệu có ít nhất 10.000 mẫu và hai nhãn | 03 §1.1–1.4 | Đạt. IMDb Stanford có 50.000 review, train và test gốc đều có 12.500 neg và 12.500 pos. Đã phân biệt khóa review với nội dung trùng. |
| Phân phối số từ, số ký tự theo nhãn và Mann–Whitney U | 03 §2 | Đạt. Có bảng thống kê, ECDF và hai kiểm định trên train. Hai lớp cùng trung vị 174 từ. Giá trị p gốc theo số từ và ký tự lần lượt là 0,6548 và 0,8757. |
| Word cloud, top 50 và TTR cho từng lớp | 03 §3.1–3.3 | Đạt. Hai hình đặt được 50/50 từ mỗi lớp. Có hai bảng tần suất, TTR toàn lớp và đối chứng 10 lần lấy mẫu cùng cỡ 100.000 token. |
| Đồ thị log–log và đánh giá Zipf | 03 §3.4 và §4 | Đạt. Có đồ thị và bảng ước lượng. Trên hạng 10–1.000, số mũ là 1,081 với neg và 1,060 với pos. |
| Chuẩn hóa và đo tác động của từng bước | 06 §1.1–1.8 | Đạt. Có chính sách cho HTML, chữ thường, URL, mention, hashtag, số và khoảng trắng. Từng bước có thống kê từ vựng và độ dài. Sau toàn bộ pipeline, từ vựng train giảm từ 100.965 xuống 80.723 dạng. |
| Bốn chiến lược tokenization, kích thước từ vựng, OOV test và độ dài trung bình | 06 §2.1–2.10 | Đạt về thuật toán và số đo. Có Treebank, Punkt, character và BPE. OOV theo lượt trên test của thiết kế chính lần lượt là 0,906080%, 96,438536%, 0,000045% và 0,000183%. Câu mới nguyên văn được tính OOV ở cấp câu. |
| Công cụ cho subword BPE | 06 §2.2, §2.6–2.8 | Bản xuất bản ngày 04/12/2026 dùng BPE tự cài bằng Python. Đề nêu Hugging Face `tokenizers` ở dòng 309–312 nhưng không liệt kê riêng gói này ở dòng 338–341. Chương học quy tắc gộp trên train, kiểm thử trên dữ liệu nhân tạo và phân biệt OOV quan sát với token lạ của mô hình. Đây là lựa chọn của tác giả theo hướng dẫn chung về thư viện. Giảng viên chưa xác nhận riêng trường hợp BPE. |
| Stop words, kích thước từ vựng, MI trung bình và Naive Bayes | 06 §3.1–3.11 | Đạt. Ba chính sách dùng cùng năm fold có nhóm. Macro-F1 CV lần lượt là 0,84393 khi giữ toàn bộ từ, 0,85805 khi dùng danh sách từ dừng và 0,85840 khi bảo toàn thêm phủ định. Có bảng MI theo bit và diễn giải giới hạn. |
| Porter, Snowball, WordNet, collision rate và Logistic Regression 5-fold | 06 §4.1–4.11 | Đạt. Có baseline, hai stemmer, WordNet danh từ và WordNet với POS. Các bảng phân biệt tỷ lệ dạng nguồn tham gia nhóm gộp, mức giảm từ vựng và hiệu năng phân loại. |
| BoW, TF-IDF với unigram, bigram, trigram và Word2Vec học trên train | 06 §5.1–5.19 | Đạt. Sáu ma trận n-gram có số chiều, NNZ, độ thưa và dung lượng CSR. Word2Vec CBOW tự cài có thống kê ma trận, kiểm thử và so sánh mean pooling với pooling có trọng số IDF. |
| Cosine cùng/khác lớp, t-SNE 2D và silhouette | 06 §5.20–5.25 | Đạt. Có trung bình cosine theo cặp trên train. Tám biểu diễn dùng chung mẫu 2.000 review cân bằng nhãn cho t-SNE và silhouette, có phân biệt không gian đặc trưng gốc với hình chiếu 2D. |
| Sentence Transformer pretrained và K-Means | 06 §5.26–5.35 | Đạt mục nâng cao. Đã kiểm chứng encoder MiniLM và hai chính sách xử lý review dài. K-Means fit trên toàn bộ 25.000 train; silhouette và các chỉ số đối chiếu nhãn dùng cùng mẫu 2.000 train. |
| Linear SVM và giải thích khác biệt về ngữ nghĩa | 06 §5.36–5.41 | Đạt mục nâng cao. Bốn biểu diễn dùng cùng năm fold, chọn C trên train. Trên 25.000 test, Macro-F1 của TF-IDF unigram + bigram là 0,90312, MiniLM truncation là 0,81396 và chunking là 0,83367. Có phân tích theo độ dài và giới hạn diễn giải. |

## Bằng chứng chạy và bàn giao

- Lần kiểm định toàn sách ngày 03/12/2026 đã chạy cả chương 03 trong 21,6 giây và chương 06 trong 2.727,4 giây, đạt 22/22 và 113/113 ô code. Mỗi chương có một kernel mới và số thực thi liên tục từ 1. Notebook kiểm tra và dùng lại cache MiniLM hiện có. Bảng so sánh hai tập test của Linear SVM trong chương tổng kết khớp CSV tái tạo ở lần chạy này. [Runner kiểm định](scripts/verify_book.py)

- Ngày 03/12/2026, tác giả xác nhận đã chạy lại toàn bộ notebook thành công sau khi chuyển sang kernel `.venv-book`. Lượt kiểm tra checklist đọc bản lưu trên đĩa: 22/22 ô code của chương 03 và 113/113 ô code của chương 06 biên dịch được, có số thực thi và không chứa traceback. Bộ đếm của chương 06 bắt đầu lại ở một số mục, nên bản lưu riêng lẻ không xác định được lịch sử một phiên kernel liên tục.
- Các import trực tiếp ngoài thư viện chuẩn trong hai notebook thuộc NumPy, pandas, Matplotlib, SciPy, NLTK, scikit-learn và PyTorch. Phiên bản NLTK của môi trường đồ án là 3.10.4. [Phiên bản thư viện](requirements.txt)
- Ở chương 06, ô bàn giao Linear SVM in SHA-256 của hai gói `data/processed/imdb_linear_svm/cv.zip` và `evaluation.zip`. Đã đối chiếu hai mã này với tệp cục bộ và kiểm tra đủ 6 bảng CSV trong gói CV, 8 bảng CSV trong gói đánh giá theo manifest.
- Ngày 04/12/2026, hai chương IMDb trên GitHub Pages khớp bản HTML đã build. Đã kiểm tra 4 hình trong chương EDA và 25 hình trong chương tiền xử lý. [Khám phá IMDb](https://tvinhquang.github.io/Data_Preprocessing/03_EDA_text.html) · [Tiền xử lý IMDb](https://tvinhquang.github.io/Data_Preprocessing/06_text_preprocessing.html)
