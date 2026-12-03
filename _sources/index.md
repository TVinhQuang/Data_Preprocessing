# Tiền xử lý dữ liệu

**Trần Vinh Quang · MSSV 24127523**

Đồ án cá nhân môn Khai thác dữ liệu ứng dụng.

[Tổng kết và thảo luận](report.md) đối chiếu sáu cách dự đoán thu nhập trên Adult và bốn biểu diễn phân loại cảm xúc trên IMDb.

## Phần A · Dữ liệu bảng Adult Census Income

Mỗi dòng Adult mô tả một quan sát với 14 thuộc tính đầu vào. Nhãn thu nhập cho biết thu nhập hằng năm có vượt 50.000 USD hay không. Hai chương khảo sát cách xử lý giá trị thiếu, ngoại lai và đặc trưng ảnh hưởng thế nào đến dữ liệu và kết quả phân loại. [Bộ dữ liệu Adult tại UCI](https://archive.ics.uci.edu/dataset/2/adult)

1. [Khám phá dữ liệu Adult](01_EDA_tabular.ipynb). Sáu biến số phân phối ra sao, những thuộc tính nào thiếu và hai cách ghi học vấn mang thông tin gì?
2. [Tiền xử lý và đánh giá](02_preprocessing_tabular.ipynb). Các phương pháp điền khuyết, phát hiện ngoại lai, chuẩn hóa, mã hóa và chọn đặc trưng cho kết quả khác nhau thế nào trên cùng dữ liệu?

Lấy mẫu, đổi trọng số lớp hoặc đổi ngưỡng quyết định giúp tìm thêm bao nhiêu dòng thu nhập trên 50.000 USD và làm tăng bao nhiêu báo dương nhầm? Mục 9 so sánh sáu cấu hình dự đoán trên cùng test gốc. {ref}`Tái cân bằng và đối chứng ngưỡng <adult-weight-threshold>`

Các thí nghiệm so sánh phương pháp dùng 32.561 dòng train theo cách chia gốc của UCI. Mỗi bảng kết quả ghi rõ phạm vi đánh giá để phân biệt điểm trên một lần chia với F1 trung bình qua năm fold.

## Phần B · Văn bản IMDb Movie Reviews

Một bài đánh giá có thể xuất hiện bao nhiêu lần, và cùng một nội dung có luôn mang cùng nhãn cảm xúc? Chương 3 kiểm tra cấu trúc dữ liệu, phân bố lớp và các bài trùng nguyên văn trong hai tập gốc. Trên train, chương so sánh độ dài của hai lớp bằng kiểm định Mann–Whitney U, rồi xét những từ xuất hiện nhiều nhất, mức đa dạng từ vựng và mức độ phù hợp với quy luật Zipf. [Khám phá văn bản IMDb](03_EDA_text.ipynb)

Khi bỏ HTML, token `br` còn xuất hiện bao nhiêu lần? Giữ chữ trong hashtag và giữ điểm như `1/10` ảnh hưởng thế nào đến từ vựng? Chương tiền xử lý đo từng thay đổi trên 25.000 bài train. Sau khi chốt quy tắc, chương đối chiếu các bài có cùng nội dung trong và giữa hai tập, rồi lưu cả bản gốc, bản còn dấu câu và bản sạch. [Chuẩn hóa văn bản IMDb](06_text_preprocessing.ipynb)

Khi đổi đơn vị từ cả câu sang từ, ký tự hoặc mảnh từ BPE, cùng một review sẽ dài bao nhiêu token? Mục 2 đặt bốn cách tách cạnh nhau và đo bao nhiêu lượt token trên test chưa từng xuất hiện ở train. Bản sách này dùng BPE tự cài bằng Python. Các quy tắc gộp được học trên train và giữ cố định khi tách test. Đề nêu `tokenizers` của Hugging Face ở mục subword nhưng không liệt kê riêng gói này trong danh sách thư viện. Đồ án chọn cách tự cài theo hướng dẫn chung của giảng viên về thư viện. {ref}`So sánh tokenization và căn cứ chọn BPE <imdb-tokenization>`

Nếu xóa `not` khỏi `not good`, mô hình còn phân biệt được gì từ cụm này? Mục 3 đo số token bị loại, thông tin tương hỗ với nhãn cảm xúc và macro-F1 của Naive Bayes trước và sau khi bỏ stop words. {ref}`Đánh giá stop words <imdb-stop-words>`

Khi nào hai từ khác nhau như `universe` và `university` lại trở thành cùng một đặc trưng? Mục 4 đo tỷ lệ gộp của Porter, Snowball và WordNet rồi so sánh macro-F1 của Logistic Regression trên cùng năm fold. {ref}`So sánh stemming và lemmatization <imdb-morphology>`

Trong câu *she leaves the green leaves*, WordNet có thể đưa hai lần xuất hiện của `leaves` về `leave` và `leaf`. Mục 4.6–4.11 xét những ánh xạ theo ngữ cảnh như vậy và đo tác động đến phân loại khi giữ hoặc lọc stop words. {ref}`WordNet với POS trên IMDb <imdb-morphology-pos>`

Một cụm như `not good` xuất hiện bao nhiêu lần trong một review và trong bao nhiêu review khác nhau? Mục 5 dùng hai số đếm này để so sánh BoW và TF-IDF, từ unigram đến trigram, trên cùng 25.000 bài train. {ref}`Sáu ma trận n-gram của IMDb <imdb-vectorization>`

Ở ngưỡng tối thiểu năm review, còn bao nhiêu trigram và ma trận đếm giảm được bao nhiêu bộ nhớ? Mục 5.4–5.9 đối chiếu độ hiếm, trọng số TF-IDF, dung lượng CSR và chi phí tạo mỗi biểu diễn. {ref}`Thống kê và đối chứng n-gram <imdb-ngram-statistics>`

Có thể mô tả mỗi review bằng 50 giá trị học từ các từ xung quanh như thế nào? Mục 5.10–5.14 huấn luyện Word2Vec trên train, theo dõi loss và gộp các vector từ theo đúng khóa review đã dùng cho BoW. {ref}`Word2Vec trên IMDb <imdb-word2vec>`

Vì sao `good` lại gần `bad` sau khi học? Mục 5.15–5.19 đối chiếu top 10 trước và sau huấn luyện, kiểm tra độ phủ từ vựng trên test và so sánh trung bình thường với trung bình theo IDF. {ref}`Láng giềng từ và pooling trên hai split <imdb-word2vec-quality>`

Hai review cùng nhãn cảm xúc có gần nhau hơn hai review khác nhãn không? Mục 5.20–5.22 tính trung bình toàn bộ cặp train và đối chiếu phân phối trên cùng mẫu ghép cho tám biểu diễn, gồm cả Word2Vec mean và weighted pooling. {ref}`Cosine giữa các review IMDb <imdb-review-cosine>`

Khi chiếu cùng 2.000 review xuống hai chiều, mức trộn màu thay đổi thế nào so với không gian gốc? Mục 5.23–5.25 trình bày tám hình t-SNE cùng silhouette của hai lớp. {ref}`Bản đồ t-SNE và silhouette trên IMDb <imdb-tsne-silhouette>`

Bao nhiêu review vượt giới hạn 256 vị trí của MiniLM? Mục 5.26 đo độ dài trên toàn bộ train, kiểm tra 32 vector review và đối chiếu cosine với ví dụ của nhà phát hành. {ref}`Kiểm chứng MiniLM trên IMDb <imdb-minilm-pilot>`

Gom các review có độ dài gần nhau giúp CPU xử lý thêm bao nhiêu bài mỗi giây? Mục 5.27–5.30 đối chiếu các vector theo từng khóa, đo thời gian thực trên 512 review và ước tính chi phí đọc toàn văn bằng chunking. {ref}`Benchmark và kiểm chứng encoder <imdb-minilm-benchmark>`

Hai review thuộc cùng một cụm có thường mang cùng nhãn cảm xúc? Mục 5.31–5.34 so sánh TF-IDF, hai cách đọc review bằng MiniLM và Word2Vec weighted. Bảng chéo trên cùng 2.000 review cho thấy thành phần âm/dương của mỗi cụm. {ref}`Embedding toàn IMDb và phân cụm K-Means <imdb-minilm-clusters>`

Trên 10.021 review dài hơn 254 WordPiece, đọc thêm phần đuôi giúp MiniLM sửa đúng bao nhiêu dự đoán? Mục 5.36–5.41 so sánh bốn Linear SVM trên cùng review và cùng năm fold train. {ref}`Linear SVM, phân tích chunking và tổng kết Sentence Transformer <imdb-linear-svm>`
