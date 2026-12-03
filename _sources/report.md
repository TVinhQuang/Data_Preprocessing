# Tổng kết và thảo luận

Trên Adult, cùng một mô hình thu nhập có thể phát hiện thêm **430 dòng thu nhập cao** chỉ bằng cách đổi ngưỡng quyết định. Đổi lại, nó báo nhầm thêm **565 dòng**. Trên IMDb, cách biểu diễn cả từ và cụm hai từ bằng TF-IDF đạt **Macro-F1 0,9031**, cao nhất trong bốn cấu hình Linear SVM đã thử. Hai kết quả đặt ra hai câu hỏi khác nhau. Với Adult, ta sẵn sàng chấp nhận bao nhiêu báo nhầm để giảm bỏ sót? Với IMDb, biểu diễn nào giữ được tín hiệu cảm xúc khi bài đánh giá có thể dài hơn giới hạn đầu vào của mô hình? {ref}`Adult, đối chứng ngưỡng <adult-weight-threshold>` · {ref}`IMDb, so sánh Linear SVM <imdb-linear-svm>`

## Adult · Từ quan sát dữ liệu đến quyết định phân loại

**Giá trị thiếu và giá trị hiếm dẫn đến hai quyết định khác nhau.** Trên 32.561 dòng train, ba cột thiếu tự nhiên đều là biến phân loại. Sáu biến số đầy đủ chỉ tạo một mẫu quan sát, cho kiểm định Little 0 bậc tự do. Vì vậy, bằng chứng về cơ chế thiếu đến từ bảng tỷ lệ theo kiểu dữ liệu và các phép hoán vị bổ trợ. Khi che nhân tạo 10% ô số, điền trung bình đứng đầu trên cả năm mặt nạ. Với nghề nghiệp, phương pháp được chọn lại là mode theo nhóm. Còn với lãi và lỗ vốn, nhiều giá trị bằng 0 khiến IQR bằng 0. IQR đánh dấu 41,66% dòng train khi xét toàn bộ các biến số. Loại tất cả các dòng này sẽ làm thay đổi phân phối giờ làm và các khoản vốn, nên nghiên cứu giữ chúng. <a href="01_EDA_tabular.html#mau-thieu-va-co-che-thieu-du-lieu-tren-tap-train">Adult §4, cơ chế thiếu</a> · <a href="02_preprocessing_tabular.html#thu-hang-co-on-dinh-khi-thay-mat-na-mcar">Adult §5.3.1, năm mặt nạ</a> · <a href="02_preprocessing_tabular.html#phan-phoi-thay-doi-bao-nhieu-neu-bo-cac-dong-duoc-danh-dau">Adult §6.4, phân phối sau khi bỏ ngoại lai</a>

**Giảm số cột đem lại mức đánh đổi nhỏ trong thí nghiệm này.** Với Z-score cho biến số, one-hot cho biến phân loại và Logistic Regression, đủ 14 thuộc tính đạt Macro-F1 trung bình 0,7825 qua năm fold. Tám thuộc tính đứng đầu theo Gradient Boosting đạt 0,7797. Mỗi fold học lại giá trị điền, scaler, encoder và bộ chọn trên phần huấn luyện. Loại chiến lược điền đã được chọn ở Mục 5 và giữ cố định, nên các điểm CV mô tả hiệu năng dưới điều kiện đó. <a href="02_preprocessing_tabular.html#f1-tren-nam-fold-ngoai">Adult §8.4, F1 qua năm fold</a>

### Một dự đoán dương thêm có chi phí gì?

Bảng dùng đủ **16.281 dòng test gốc**. Lớp dương là thu nhập trên 50.000 USD/năm. Hai cột số đếm cho biết mô hình tìm được bao nhiêu trong 3.846 dòng dương thực tế, và có bao nhiêu dòng thu nhập thấp bị xếp nhầm vào lớp dương.

| Cấu hình | Dương đúng | Dương nhầm | Recall lớp >50K | Macro-F1 |
|---|---:|---:|---:|---:|
| Baseline, ngưỡng 0 | 2.294 | 845 | 0,5965 | 0,7816 |
| SMOTE | 3.208 | 2.476 | 0,8341 | 0,7690 |
| ADASYN | 3.401 | 3.132 | 0,8843 | 0,7471 |
| Random Undersampling | 3.227 | 2.517 | 0,8391 | 0,7682 |
| Class Weight Balanced | 3.227 | 2.502 | 0,8391 | 0,7691 |
| Baseline, ngưỡng chọn trên train | 2.724 | 1.410 | 0,7083 | 0,7899 |

Nếu ưu tiên hạn chế báo nhầm, baseline mặc định có 845 lần báo nhầm và accuracy cao nhất (0,8528). Nếu ưu tiên Macro-F1, cùng baseline với ngưỡng −0,498795 đạt điểm cao nhất. Ngưỡng này tối đa hóa Macro-F1 trên dự đoán ngoài fold (OOF) của train. Mức tăng OOF từ 0,7825 lên 0,7934 là kết quả của bước lựa chọn. Khi áp dụng ngưỡng đã khóa lên test, ROC-AUC vẫn là 0,9046 vì mô hình giữ nguyên thứ tự các điểm quyết định. {ref}`Điểm tại hai ngưỡng, ma trận nhầm lẫn và đường ROC <adult-weight-threshold>`

Nếu ưu tiên phát hiện nhiều dòng thu nhập cao, ADASYN đạt recall cao nhất và cũng có nhiều báo nhầm nhất. Class Weight đạt cùng recall với Random Undersampling, ít hơn 15 báo nhầm, đồng thời dùng đủ 32.561 dòng train thay vì 15.682 dòng sau lấy mẫu giảm. Kết quả này cho thấy trọng số lớp là một lựa chọn thực tế khi muốn giữ dữ liệu gốc. Trên 16.255 dòng test có bộ 14 thuộc tính khác mọi dòng train, thứ tự Macro-F1 của sáu cấu hình vẫn giữ nguyên. Adult thiếu mã cá nhân nên phép đối chiếu này chỉ kiểm tra sự trùng khớp thuộc tính. <a href="02_preprocessing_tabular.html#so-sanh-sau-cau-hinh-va-do-nhay-theo-dong-trung">Adult §9.9, kết quả test và chi phí</a>

## IMDb · Thông tin nào giúp phân biệt cảm xúc?

**EDA giúp chọn thứ cần làm sạch và thứ cần giữ.** Hai lớp trên train cùng có trung vị 174 từ. Mann–Whitney U cho p gốc 0,6548 theo số từ, nên kết quả này ít ủng hộ việc dùng riêng độ dài để phân biệt cảm xúc. Token HTML `br` lại đứng thứ 6 ở lớp âm và thứ 8 ở lớp dương. Trong đoạn hạng 10–1.000, số mũ Zipf của hai lớp là 1,081 và 1,060. Sau làm sạch, từ vựng train giảm từ 100.965 xuống 80.723 dạng. Khi lấy nguyên một câu làm token, một câu mới dù chỉ đổi một từ cũng được tính là ngoài từ vựng. Vì thế, tỷ lệ OOV ở cấp câu 96,44% và ở cấp từ 0,91% cần được đọc cùng đơn vị đếm. <a href="03_EDA_text.html#tong-ket-text-eda">IMDb §4, tổng kết EDA</a> · {ref}`Đối chiếu đơn vị token và OOV <imdb-tokenization>`

**Một cụm hai từ có thể giữ được tín hiệu mà từng từ đứng riêng làm mất.** Trong `not good`, đếm riêng `good` bỏ qua quan hệ với từ phủ định ngay trước nó. Với Naive Bayes, Macro-F1 CV lần lượt là 0,84393 khi giữ mọi từ, 0,85805 khi lọc stop words, và 0,85840 khi lọc nhưng bảo toàn phủ định. Lợi ích tăng thêm của chính sách bảo toàn phủ định khá nhỏ trong phép so sánh này. Ví dụ trên cũng gợi ra một cách giải thích cho kết quả của bigram, dù thí nghiệm chưa tách riêng đóng góp của các cụm phủ định khỏi các cụm hai từ khác. {ref}`Ba chính sách stop words <imdb-stop-negation>` · {ref}`Tần suất và document frequency của n-gram <imdb-ngram-statistics>`

Hai phép biến đổi khác cho thấy vì sao cần đo cả độ phủ lẫn hiệu năng. BPE tự học 2.000 phép gộp giảm tỷ lệ token test chưa từng xuất hiện ở đầu ra train xuống 0,000183%, nhưng kéo dài review trung bình từ 231,57 token theo từ lên 328,02 mảnh. Với WordNet, bổ sung từ loại giúp đưa cả 70 lượt `studying` về `study`, đồng thời đưa 284 lượt `hated` về `hat`. Macro-F1 CV của Logistic Regression khi giữ mọi token là 0,88219 với WordNet danh từ và 0,87919 khi thêm từ loại. Một quy tắc có thể xử lý đúng một biến thể trong khi làm mất dấu hiệu cảm xúc ở biến thể khác. {ref}`Bảng OOV và độ dài theo tokenizer <imdb-tokenization>` · {ref}`Nhóm từ bị gộp và kết quả Logistic Regression <imdb-morphology-pos>`

### Biểu diễn được chọn có phụ thuộc vào độ dài review?

Bốn Linear SVM dùng cùng năm fold trên 25.000 review train. Các bài có cùng `text_clean` nằm cùng fold. Từ vựng và IDF được học riêng trong từng training fold, còn MiniLM dùng encoder đóng băng. Sau khi chọn C theo Macro-F1 CV, bốn mô hình được chấm trên cùng test. Cột cuối bỏ 123 review có nội dung sạch xuất hiện trong train.

| Biểu diễn | C | Macro-F1 trên 25.000 review | Macro-F1 trên 24.877 review |
|---|---:|---:|---:|
| TF-IDF unigram | 1 | 0,8796 | 0,8790 |
| TF-IDF unigram + bigram | 10 | 0,9031 | 0,9026 |
| MiniLM, giữ 254 WordPiece đầu | 1 | 0,8140 | 0,8142 |
| MiniLM, chia đoạn và gộp vector | 1 | 0,8337 | 0,8337 |

Thêm bigram tăng Macro-F1 khoảng **2,35 điểm phần trăm** so với unigram trên test gốc. TF-IDF có thể giữ trực tiếp các cụm mang sắc thái đánh giá. Hai pipeline còn khác nhau ở văn bản đầu vào, tokenizer và cách gộp thông tin thành vector. Điểm số cho phép chọn giữa bốn cấu hình đã đo trên IMDb; việc quy toàn bộ chênh lệch cho riêng bigram hoặc cho khả năng hiểu ngữ nghĩa cần một đối chứng khác. <a href="06_text_preprocessing.html#danh-gia-tren-test-chinh-thuc">IMDb §5.38, kết quả test của bốn Linear SVM</a>

Với **10.021 review dài hơn 254 WordPiece**, chunking tăng Macro-F1 **4,962 điểm phần trăm**. Đọc thêm phần sau giúp sửa đúng 824 bài mà truncation dự đoán sai, đồng thời làm sai 326 bài theo chiều ngược lại. Với 14.979 bài ngắn, chênh lệch chỉ −0,034 điểm phần trăm. Hai SVM học hai biên phân loại riêng nên các vector đầu vào gần như giống nhau vẫn có thể nhận nhãn khác nhau. Khi chỉ giữ một đại diện cho mỗi nội dung test riêng và loại phần trùng train, còn 24.675 bài. Kiểm định McNemar hai phía trên 936 và 456 cặp bất đồng cho p ≈ 1,81 × 10⁻³⁸. Phép kiểm định này xét xác suất dự đoán đúng của hai mô hình trên cùng bài. <a href="06_text_preprocessing.html#tac-dong-cua-chunking-tren-cung-review">IMDb §5.39, số đếm ghép cặp và McNemar</a>

**Hình học của cụm và chất lượng phân loại trả lời hai câu hỏi khác nhau.** K-Means fit trên đủ 25.000 review train, rồi đánh giá độ tách cụm trên cùng mẫu 2.000 bài. Word2Vec gộp theo IDF đạt silhouette theo cụm 0,24417. Với TF-IDF unigram + bigram, silhouette theo cụm chỉ khoảng 0,00011 dù Linear SVM đạt Macro-F1 0,9031 trên test. Một hướng phân biệt cảm xúc mà SVM học từ nhãn vẫn có thể hữu ích khi hai cụm theo khoảng cách Euclid chồng lấn. Về tài nguyên, ma trận TF-IDF train dạng CSR chiếm khoảng 103,52 MiB, còn một ma trận MiniLM 384 chiều cho một split chiếm 36,62 MiB. MiniLM cũng cần tính embedding; lần đo forward chung hai chính sách trên cả hai split mất 27,21 phút trên CPU của đồ án. {ref}`K-Means và mẫu đánh giá <imdb-minilm-clusters>` · {ref}`Chi phí biểu diễn và so sánh phân loại <imdb-linear-svm>`

## Phạm vi áp dụng

Với Adult, nếu chỉ thay được quy tắc ra quyết định của mô hình đang có, điều chỉnh ngưỡng là phương án đã đo được cả lợi ích lẫn số báo nhầm phát sinh. Với IMDb, nếu mục tiêu là Macro-F1 cho phân loại cảm xúc trên cách chia Stanford, TF-IDF unigram + bigram cho kết quả cao nhất. Nếu cần dùng chính encoder MiniLM để biểu diễn tài liệu, việc đọc phần còn lại của review mang lại lợi ích rõ nhất ở nhóm văn bản dài. Khi áp dụng cho quần thể thu nhập khác hoặc review ngoài IMDb, cần đánh giá lại tỷ lệ lớp, độ dài văn bản và chi phí của từng loại lỗi trước khi chuyển các lựa chọn này sang dữ liệu mới.
