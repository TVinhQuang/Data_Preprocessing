# Tiền xử lý dữ liệu

**Trần Vinh Quang · MSSV 24127523**

Đồ án cá nhân môn Khai thác dữ liệu ứng dụng.

## Phần A · Dữ liệu bảng Adult Census Income

Mỗi dòng Adult mô tả một quan sát với 14 thuộc tính đầu vào. Nhãn thu nhập cho biết thu nhập hằng năm có vượt 50.000 USD hay không. Hai chương khảo sát cách xử lý giá trị thiếu, ngoại lai và đặc trưng ảnh hưởng thế nào đến dữ liệu và kết quả phân loại. [Bộ dữ liệu Adult tại UCI](https://archive.ics.uci.edu/dataset/2/adult)

1. [Khám phá dữ liệu Adult](01_EDA_tabular.ipynb). Sáu biến số phân phối ra sao, những thuộc tính nào thiếu và hai cách ghi học vấn mang thông tin gì?
2. [Tiền xử lý và đánh giá](02_preprocessing_tabular.ipynb). Các phương pháp điền khuyết, phát hiện ngoại lai, chuẩn hóa, mã hóa và chọn đặc trưng cho kết quả khác nhau thế nào trên cùng dữ liệu?

Các thí nghiệm so sánh phương pháp dùng 32.561 dòng train theo cách chia gốc của UCI. Mỗi bảng kết quả ghi rõ phạm vi đánh giá để phân biệt điểm trên một lần chia với F1 trung bình qua năm fold.

## Phần B · Văn bản IMDb Movie Reviews

Một bài đánh giá có thể xuất hiện bao nhiêu lần, và cùng một nội dung có luôn mang cùng nhãn cảm xúc? Chương 3 kiểm tra cấu trúc dữ liệu, phân bố lớp và các bài trùng nguyên văn trong hai tập gốc. Trên train, chương so sánh độ dài của hai lớp bằng kiểm định Mann–Whitney U, rồi xét những từ xuất hiện nhiều nhất, mức đa dạng từ vựng và mức độ phù hợp với quy luật Zipf. [Khám phá văn bản IMDb](03_EDA_text.ipynb)

Khi bỏ HTML, token `br` còn xuất hiện bao nhiêu lần? Giữ chữ trong hashtag và giữ điểm như `1/10` ảnh hưởng thế nào đến từ vựng? Chương tiền xử lý đo từng thay đổi trên 25.000 bài train. Sau khi chốt quy tắc, chương đối chiếu các bài có cùng nội dung trong và giữa hai tập, rồi lưu cả bản gốc, bản còn dấu câu và bản sạch. [Chuẩn hóa văn bản IMDb](06_text_preprocessing.ipynb)

Khi đổi đơn vị từ cả câu sang từ, ký tự hoặc mảnh từ BPE, cùng một review sẽ dài bao nhiêu token? Mục 2 đặt bốn cách tách cạnh nhau và đo bao nhiêu lượt token trên test chưa từng xuất hiện ở train. {ref}`So sánh tokenization <imdb-tokenization>`

Nếu xóa `not` khỏi `not good`, mô hình còn phân biệt được gì từ cụm này? Mục 3 đo số token bị loại, thông tin tương hỗ với nhãn cảm xúc và macro-F1 của Naive Bayes trước và sau khi bỏ stop words. {ref}`Đánh giá stop words <imdb-stop-words>`

Khi nào hai từ khác nhau như `universe` và `university` lại trở thành cùng một đặc trưng? Mục 4 đo tỷ lệ gộp của Porter, Snowball và WordNet rồi so sánh macro-F1 của Logistic Regression trên cùng năm fold. {ref}`So sánh stemming và lemmatization <imdb-morphology>`

Trong câu *she leaves the green leaves*, WordNet có thể đưa hai lần xuất hiện của `leaves` về `leave` và `leaf`. Mục 4.6–4.11 xét những ánh xạ theo ngữ cảnh như vậy và đo tác động đến phân loại khi giữ hoặc lọc stop words. {ref}`WordNet với POS trên IMDb <imdb-morphology-pos>`
