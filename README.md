# Đồ án cá nhân · Tiền xử lý dữ liệu

**Trần Vinh Quang · MSSV 24127523**

Môn Khai thác dữ liệu ứng dụng.

Phần A khảo sát tiền xử lý dữ liệu bảng Adult Census Income cho bài toán phân loại thu nhập trên 50.000 USD/năm. Adult có 32.561 dòng train, 16.281 dòng test và 14 thuộc tính đầu vào. Phần B khảo sát các bài đánh giá phim IMDb, bắt đầu bằng số bài theo nhãn và phân phối độ dài của văn bản gốc. [Adult tại UCI](https://archive.ics.uci.edu/dataset/2/adult) · [IMDb tại Stanford](https://ai.stanford.edu/~amaas/data/sentiment/)

| Chương | Nội dung |
|---|---|
| [01 · Khám phá Adult](book/01_EDA_tabular.ipynb) | Phân phối, tương quan, cơ chế thiếu và đối chiếu hai cách ghi học vấn. |
| [02 · Tiền xử lý Adult](book/02_preprocessing_tabular.ipynb) | Điền khuyết, ngoại lai, chuẩn hóa, mã hóa, chọn đặc trưng và các phép chiếu PCA, t-SNE, UMAP. Mục 8.5 trình bày mã UMAP tự cài bằng NumPy và SciPy. |
| [03 · Khám phá IMDb](book/03_EDA_text.ipynb) | Kiểm tra cấu trúc và trùng lặp của hai tập. Trên train, so sánh độ dài bằng Mann–Whitney U, đối chiếu top 50 từ và kiểm tra bố cục word cloud tự vẽ bằng Matplotlib. So sánh TTR toàn lớp với 10 lần rút 100.000 token mỗi lớp và phân tích đường hạng–tần suất Zipf. Mục 4 tổng kết kết quả cùng những giới hạn cần lưu ý khi tiền xử lý. |
| [06 · Tiền xử lý IMDb](book/06_text_preprocessing.ipynb) | Mục 1 đo tác động của chín bước làm sạch. Mục 2 so sánh bốn tokenizer và kích thước BPE. Mục 3 đánh giá ba chính sách stop words qua MI, dự đoán ngoài fold và test không trùng train. Mục 4 so sánh token gốc, Porter, Snowball, WordNet danh từ và WordNet theo POS. Mục 4.6–4.11 có nhóm từ bị gộp, chi phí xử lý, điểm Logistic Regression và ma trận nhầm lẫn ngoài fold cho cả hai chính sách giữ/lọc từ dừng. |

[Trang giới thiệu sách](book/index.md) · [Đề và rubric](preprocessing.md) · [Đối chiếu Phần A](KIEM_TRA_PHAN_A.md) · [Quy trình đồ án](QUY_TRINH.md)

## Cài môi trường

Dùng CPython 3.12.10, 64 bit. Chạy các lệnh PowerShell sau tại thư mục gốc của repository. Danh sách phiên bản gồm thư viện phân tích, kernel và công cụ dựng sách. [requirements.txt](requirements.txt)

Mã phân tích trong bốn notebook dùng thư viện chuẩn Python cùng NumPy, pandas, SciPy, scikit-learn, Matplotlib, missingno và NLTK. Chương 06 dùng NLTK 3.10.4 cho Treebank và Punkt. Notebook học tham số Punkt từ train và tự cài phần học lẫn mã hóa BPE bằng Python. Hai phương pháp này chạy cục bộ sau khi cài requirements. Các phụ thuộc Jupyter ở cuối danh sách phục vụ chạy ô, hiển thị bảng và xuất HTML. [Yêu cầu kỹ thuật](preprocessing.md)

```powershell
py -3.12 -m venv .venv-book
.\.venv-book\Scripts\python.exe -m pip install -r requirements.txt
.\.venv-book\Scripts\python.exe -m pip check
```

## Tái hiện kết quả

Hai chương Adult đọc hai tệp gốc từ UCI. Có thể chạy từng chương trong VS Code với kernel `.venv-book\Scripts\python.exe`, hoặc dùng lệnh dưới đây để chạy lần lượt từ kernel mới và lưu output vào notebook. Cấu hình tái hiện dùng một luồng cho BLAS và OpenMP. Đặt các biến trong phiên PowerShell trước khi khởi động kernel.

```powershell
$env:OPENBLAS_NUM_THREADS = '1'
$env:OMP_NUM_THREADS = '1'
$env:MKL_NUM_THREADS = '1'
.\.venv-book\Scripts\jupyter-execute.exe --inplace --timeout=1800 book/01_EDA_tabular.ipynb book/02_preprocessing_tabular.ipynb
```

Nếu muốn dùng cùng một bản tải về cho cả hai kernel, tải ZIP của UCI một lần rồi đặt `ADULT_ZIP_PATH` bằng đường dẫn tuyệt đối đến file trước khi chạy. SHA-256 của ZIP dùng trong lần kiểm tra là `7537312dd56c2b98035880805ce99e68183a30ee468aa5329d6df0fbb3cc21bb`. Có thể đối chiếu bằng `Get-FileHash -Algorithm SHA256`. [Tải Adult ZIP gốc](https://archive.ics.uci.edu/static/public/2/adult.zip)

Notebook 02 tốn thời gian ở đánh giá điền khuyết qua năm mặt nạ, khảo sát DBSCAN và CV lồng nhau cho RFE. UMAP tìm láng giềng Euclid chính xác trên mẫu 2.000 dòng, dựng đồ thị mờ rồi tối ưu tọa độ hai chiều trong 500 epoch. Tham số timeout trong lệnh trên áp dụng cho từng ô.

Hai chương IMDb tự đọc `data/raw/aclImdb_v1.tar.gz` nếu có. Git bỏ qua thư mục `data/raw/`. Có thể đặt `IMDB_ARCHIVE_PATH` trỏ đến một bản nén cục bộ khác. Nếu chưa có bản cục bộ, notebook tải bản v1.0 từ Stanford vào bộ nhớ. Cả hai đối chiếu SHA-256 trước khi đọc. Chương 06 chạy độc lập với chương EDA, hoàn tất kiểm tra chính sách trên train rồi mới nạp test. Chương tạo `data/processed/imdb_cleaning_views.jsonl.gz` để đọc lại văn bản gốc (`text`), bản còn dấu câu (`text_sentence`) và bản sạch (`text_clean`), kèm khóa split, nhãn và mã bài. Git bỏ qua tệp dữ liệu này. [Tải bản nén IMDb](https://ai.stanford.edu/~amaas/data/sentiment/aclImdb_v1.tar.gz)

Trước lần chạy đầu của Mục 4 chương 06, tải WordNet 3.0 và bộ gán từ loại tiếng Anh của NLTK 3.10.4. Chạy lệnh sau từ thư mục gốc của đồ án. Notebook đọc và xác minh SHA-256 của hai tệp `corpora/wordnet.zip` và `taggers/averaged_perceptron_tagger_eng.zip` trong `data/raw/nltk_data/`. Khi có hai bản ZIP, cả cấu hình danh từ và cấu hình POS đều chạy ngoại tuyến. [Chỉ mục dữ liệu NLTK](https://raw.githubusercontent.com/nltk/nltk_data/gh-pages/index.xml)

```powershell
.\.venv-book\Scripts\python.exe -m nltk.downloader -d data/raw/nltk_data wordnet averaged_perceptron_tagger_eng
```

```powershell
.\.venv-book\Scripts\jupyter-execute.exe --inplace --timeout=600 book/03_EDA_text.ipynb
.\.venv-book\Scripts\jupyter-execute.exe --inplace --timeout=2400 book/06_text_preprocessing.ipynb
```

## Dựng và đọc Jupyter Book

```powershell
.\.venv-book\Scripts\jupyter-book.exe build book --all --warningiserror --keep-going
```

Mở `book/_build/html/index.html` trong trình duyệt. Thứ tự các chương nằm trong `book/_toc.yml`. Lệnh build dùng output đã lưu trong notebook. Khi sửa mã phân tích, chạy lại notebook trước khi dựng sách.

Hai chương Adult và chương EDA IMDb đã chạy từ kernel sạch ở các lần trước, lần lượt 14/14, 33/33 và 22/22 ô code. Chương 06 với phần POS đã chạy liền mạch 45/45 ô từ kernel sạch trong 2.316,5 giây. Cả 50 lượt fit Logistic Regression đã hội tụ, mỗi review train có đúng một dự đoán ngoài fold cho từng cấu hình và chính sách. WordNet danh từ và WordNet + POS đạt macro-F1 trung bình lần lượt 0,88219 và 0,87919 trong thí nghiệm chính. Sách build thành công với cảnh báo được coi là lỗi. Toàn bộ 74 bảng và 26 hình HTML khớp output, trong đó chương 06 có 57 bảng và 10 hình.
