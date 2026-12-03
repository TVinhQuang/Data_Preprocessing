# Đồ án cá nhân · Tiền xử lý dữ liệu

**Trần Vinh Quang · MSSV 24127523**

Môn Khai thác dữ liệu ứng dụng.

**[Đọc Jupyter Book trên GitHub Pages](https://tvinhquang.github.io/Data_Preprocessing/)** · [Tổng kết kết quả Adult và IMDb](https://tvinhquang.github.io/Data_Preprocessing/report.html)

Phần A khảo sát tiền xử lý dữ liệu bảng Adult Census Income cho bài toán phân loại thu nhập trên 50.000 USD/năm. Adult có 32.561 dòng train, 16.281 dòng test và 14 thuộc tính đầu vào. Phần B dùng 25.000 review train và 25.000 review test của IMDb để khảo sát các bước xử lý văn bản và so sánh TF-IDF với MiniLM trong phân loại cảm xúc. [Adult tại UCI](https://archive.ics.uci.edu/dataset/2/adult) · [IMDb tại Stanford](https://ai.stanford.edu/~amaas/data/sentiment/)

| Chương | Nội dung |
|---|---|
| [01 · Khám phá Adult](book/01_EDA_tabular.ipynb) | Phân phối, tương quan, cơ chế thiếu và đối chiếu hai cách ghi học vấn. |
| [02 · Tiền xử lý Adult](book/02_preprocessing_tabular.ipynb) | Điền khuyết, ngoại lai, chuẩn hóa, mã hóa, chọn đặc trưng và các phép chiếu PCA, t-SNE, UMAP. Mục 9 so sánh sáu cách dự đoán bằng Logistic Regression, gồm ba cách lấy mẫu, Class Weight Balanced và baseline ở hai ngưỡng. |
| [03 · Khám phá IMDb](book/03_EDA_text.ipynb) | Kiểm tra cấu trúc và trùng lặp của hai tập. Trên train, so sánh độ dài bằng Mann–Whitney U, đối chiếu top 50 từ và kiểm tra bố cục word cloud tự vẽ bằng Matplotlib. So sánh TTR toàn lớp với 10 lần rút 100.000 token mỗi lớp và phân tích đường hạng–tần suất Zipf. Mục 4 tổng kết kết quả cùng những giới hạn cần lưu ý khi tiền xử lý. |
| [06 · Tiền xử lý IMDb](book/06_text_preprocessing.ipynb) | Mục 1 đo tác động của chín bước làm sạch. Mục 2 so sánh bốn tokenizer và kích thước BPE. Mục 3 đánh giá ba chính sách stop words qua MI, dự đoán ngoài fold và test không trùng train. Mục 4 so sánh token gốc, Porter, Snowball, WordNet danh từ và WordNet theo POS. Mục 4.6–4.11 có nhóm từ bị gộp, chi phí xử lý, điểm Logistic Regression và ma trận nhầm lẫn ngoài fold cho cả hai chính sách giữ/lọc từ dừng. Mục 5.1–5.41 đi từ BoW và TF-IDF đến Word2Vec và MiniLM, với so sánh cosine, silhouette, phân cụm K-Means và đánh giá Linear SVM trên test. |

[Trang giới thiệu sách](book/index.md) · [Tổng kết và thảo luận](book/report.md) · [Đề và rubric](preprocessing.md) · [Đối chiếu Phần A](KIEM_TRA_PHAN_A.md) · [Đối chiếu Phần B](KIEM_TRA_PHAN_B.md) · [Quy trình đồ án](QUY_TRINH.md)

## Cài môi trường

Dùng CPython 3.12.10, 64 bit. Chạy các lệnh PowerShell sau tại thư mục gốc của repository. Danh sách phiên bản gồm thư viện phân tích, kernel và công cụ dựng sách. [requirements.txt](requirements.txt)

Mã phân tích trong bốn notebook dùng thư viện chuẩn Python cùng NumPy, pandas, SciPy, scikit-learn, Matplotlib, missingno, NLTK và PyTorch. Chương 06 dùng NLTK cho Treebank, Punkt và WordNet, tự học BPE bằng Python và dùng PyTorch cho inference MiniLM. Các phụ thuộc Jupyter ở cuối danh sách phục vụ chạy ô, hiển thị bảng và xuất HTML. [Yêu cầu kỹ thuật](preprocessing.md)

```powershell
py -3.12 -m venv .venv-book
.\.venv-book\Scripts\python.exe -m pip install -r requirements.txt
.\.venv-book\Scripts\python.exe -m pip check
```

## Tái hiện kết quả

Stanford NLP cũng công bố IMDb trên Hugging Face ở định dạng Parquet. Để tái hiện khóa `(split, label, review_id)` và checksum trong đồ án, hai notebook IMDb đọc tệp `aclImdb_v1.tar.gz` của Stanford và lấy ID từ tên tệp review. [IMDb trên Hugging Face](https://huggingface.co/datasets/stanfordnlp/imdb) · [Kho dữ liệu Stanford](https://ai.stanford.edu/~amaas/data/sentiment/)

Hai chương Adult đọc hai tệp gốc từ UCI. Có thể chạy từng chương trong VS Code với kernel `.venv-book\Scripts\python.exe`, hoặc dùng lệnh dưới đây để chạy lần lượt từ kernel mới và lưu output vào notebook. Cấu hình tái hiện dùng một luồng cho BLAS và OpenMP. Đặt các biến trong phiên PowerShell trước khi khởi động kernel.

```powershell
$env:OPENBLAS_NUM_THREADS = '1'
$env:OMP_NUM_THREADS = '1'
$env:MKL_NUM_THREADS = '1'
.\.venv-book\Scripts\jupyter-execute.exe --inplace --timeout=1800 book/01_EDA_tabular.ipynb book/02_preprocessing_tabular.ipynb
```

Nếu muốn dùng cùng một bản tải về cho cả hai kernel, tải ZIP của UCI một lần rồi đặt `ADULT_ZIP_PATH` bằng đường dẫn tuyệt đối đến file trước khi chạy. SHA-256 của ZIP dùng trong lần kiểm tra là `7537312dd56c2b98035880805ce99e68183a30ee468aa5329d6df0fbb3cc21bb`. Có thể đối chiếu bằng `Get-FileHash -Algorithm SHA256`. [Tải Adult ZIP gốc](https://archive.ics.uci.edu/static/public/2/adult.zip)

Notebook 02 tốn thời gian ở đánh giá điền khuyết qua năm mặt nạ, khảo sát DBSCAN và CV lồng nhau cho RFE. UMAP tìm láng giềng Euclid chính xác trên mẫu 2.000 dòng, dựng đồ thị mờ rồi tối ưu tọa độ hai chiều trong 500 epoch. Tham số timeout trong lệnh trên áp dụng cho từng ô.

Mục 9 của notebook 02 dùng lại toàn bộ 14 thuộc tính, bộ tiền xử lý và năm fold của Mục 8. Ba cách tái cân bằng dùng NumPy và scikit-learn. Các mẫu nội suy chỉ đi vào phần fit. Chạy notebook theo thứ tự để tái tạo `data/processed/adult_resampling.zip`. Bảng `cv.csv` ghi phân bố lớp trước/sau cùng chỉ số từng fold, `cv_summary.csv` ghi mean và SD. Hai bảng `oof.csv` và `test_predictions.csv` lưu nhãn thực, nhãn dự đoán và điểm quyết định theo vị trí dòng trong từng split. `test_metrics.csv` ghi cả số dự đoán đúng thêm và số báo nhầm thêm so với baseline. Manifest lưu cấu hình, phiên bản và SHA-256.

Mục 9.6–9.12 tái sử dụng điểm OOF và test của bốn mô hình trong gói gốc, học Class Weight Balanced trên năm fold và toàn train, rồi chấm sáu cấu hình. Khi đã có gói từ §9.5, chạy lệnh dưới đây tại thư mục dự án trong môi trường vừa cài. Có thể dùng cùng biến `ADULT_ZIP_PATH` như trên. Runner mở kernel mới, nạp các định nghĩa cần thiết và chỉ cập nhật output của tám ô code bổ sung.

```powershell
.\.venv-book\Scripts\python.exe scripts/run_adult_balance_extension.py
```

Gói cục bộ `data/processed/adult_resampling_supplement.zip` có 12 bảng CSV, bốn hình PNG và manifest ghi khóa dòng, checksum dữ liệu nguồn, checksum gói gốc và từng tệp kết quả. Xem `threshold_selection.csv` để đối chiếu hai ngưỡng OOF, `cv.csv` và `cv_summary.csv` cho năm fold, `test_metrics.csv` cho cả hai tập đánh giá, `cost.csv` cho thời gian và số mẫu từng cấu hình. Mục 9.12 tổng kết cả Phần A. Trên test gốc, baseline đổi ngưỡng đạt Macro-F1 0,789852 và Class Weight đạt Balanced Accuracy 0,818924.

Hai chương IMDb tự đọc `data/raw/aclImdb_v1.tar.gz` nếu có. Git bỏ qua thư mục `data/raw/`. Có thể đặt `IMDB_ARCHIVE_PATH` trỏ đến một bản nén cục bộ khác. Nếu chưa có bản cục bộ, notebook tải bản v1.0 từ Stanford vào bộ nhớ. Cả hai đối chiếu SHA-256 trước khi đọc. Chương 06 chạy độc lập với chương EDA, hoàn tất kiểm tra chính sách trên train rồi mới nạp test. Chương tạo `data/processed/imdb_cleaning_views.jsonl.gz` để đọc lại văn bản gốc (`text`), bản còn dấu câu (`text_sentence`) và bản sạch (`text_clean`), kèm khóa split, nhãn và mã bài. Git bỏ qua tệp dữ liệu này. [Tải bản nén IMDb](https://ai.stanford.edu/~amaas/data/sentiment/aclImdb_v1.tar.gz)

Mục 5 của chương 06 dùng token Treebank hiện có trong `sw_train`. Để chạy riêng từ một kernel mới, dùng tệp đã xuất ở Mục 1.7, chạy ô đầu tiên của Mục 3.1 để tạo `sw_train`, rồi chạy các ô Mục 5 theo thứ tự. Mục 5.3 xuất `data/processed/imdb_train_ngrams.zip` gồm sáu ma trận CSR, khóa review theo hàng, tên n-gram theo cột và IDF học trên train. Đọc `reviews.csv` để nối hàng với nhãn và mã review. Git bỏ qua toàn bộ `data/processed/` và `.tmp/`.

Mục 5.4–5.9 có bảng mật độ và bộ nhớ thực của sáu ma trận, top 20 theo tổng tần suất và DF, phân phối IDF, ví dụ tính trọng số trên review thật, khảo sát `min_df=2/5` và thời gian hai lệnh `fit_transform`. Các ma trận IMDb luôn ở dạng thưa. Riêng TF-IDF trigram cần 66,60 MiB theo ba mảng CSR, còn dạng dense cùng dtype ước tính cần 669,41 GiB. Để tái hiện bảng thời gian, Mục 5.8 chạy thêm một lượt trên mỗi cấu hình.

Mục 5.10–5.14 tự cài Word2Vec CBOW với negative sampling bằng NumPy và hàm sigmoid của SciPy. Để chạy riêng phần này, dùng tệp văn bản đã xuất ở Mục 1.7, chạy ô đầu Mục 3.1 rồi các ô Mục 5.10–5.14. Gói `data/processed/imdb_train_word2vec.zip` chứa `words.txt`, `counts.npy`, hai ma trận từ `word_input.npy` và `word_output.npy`, cấu hình `config.json`, ma trận review `reviews.npy` và chỉ mục hàng `reviews.csv`. Có thể mở mảng bằng `numpy.load` trên luồng đọc của `zipfile.ZipFile.open` với `allow_pickle=False`. Ghép các biểu diễn bằng bộ khóa `(split, label, review_id)`.

Mục 5.15–5.19 dùng lại CBOW và IDF unigram đã học trên train. Notebook hiển thị top 10 cho 16 truy vấn trước và sau học, số từ đã cập nhật, thống kê norm và độ phủ hai split. Gói `data/processed/imdb_word2vec_pooling.zip` chứa `train/` và `test/`, mỗi thư mục có `mean.npy`, `weighted.npy` và `rows.csv`. Bảng tra cứu đầy đủ nằm trong `tables/neighbors.csv` với 320 dòng gồm từ truy vấn, hạng, láng giềng và cosine. Khi đọc lại, kiểm tra `manifest.json` để xác nhận đúng SHA-256 của nguồn, mô hình, IDF và từng tệp thành phần. Các ma trận được tạo lại bằng lệnh chạy toàn bộ chương 06 ở trên.

Trước lần chạy đầu của Mục 4 chương 06, tải WordNet 3.0 và bộ gán từ loại tiếng Anh của NLTK 3.10.4. Chạy lệnh sau từ thư mục gốc của đồ án. Notebook đọc và xác minh SHA-256 của hai tệp `corpora/wordnet.zip` và `taggers/averaged_perceptron_tagger_eng.zip` trong `data/raw/nltk_data/`. Khi có hai bản ZIP, cả cấu hình danh từ và cấu hình POS đều chạy ngoại tuyến. [Chỉ mục dữ liệu NLTK](https://raw.githubusercontent.com/nltk/nltk_data/gh-pages/index.xml)

```powershell
.\.venv-book\Scripts\python.exe -m nltk.downloader -d data/raw/nltk_data wordnet averaged_perceptron_tagger_eng
```

```powershell
.\.venv-book\Scripts\jupyter-execute.exe --inplace --timeout=600 book/03_EDA_text.ipynb
.\.venv-book\Scripts\jupyter-execute.exe --inplace --timeout=2400 book/06_text_preprocessing.ipynb
```

Mục 5.20–5.25 của chương 06 đọc các gói IMDb đã xuất ở Mục 1.7, 5.3 và 5.19. Với ba đầu vào đó, chạy các ô từ Mục 5.20 đến hết Mục 5.25 trong một kernel mới để tái hiện phân tích từ các trọng số đã học. Gói `data/processed/imdb_train_review_cosine.zip` lưu tám điểm trên mỗi cặp ở `pairs.csv`, các trung bình chính xác, phân phối từng loại cặp, AUC cặp và SHA-256.

Mục 5.26 dùng PyTorch 2.10.0 (bản đã chạy trên Windows là `2.10.0+cpu`). Để tái hiện đúng bản CPU, cài trong môi trường của sách bằng `.\.venv-book\Scripts\python.exe -m pip install "torch==2.10.0" --index-url https://download.pytorch.org/whl/cpu`. Mở kernel mới, chạy riêng năm ô code của Mục 5.26 khi đã có `imdb_cleaning_views.jsonl.gz` và `imdb_train_feature_space.zip` trong `data/processed/`. Lần đầu cần mạng để tải bảy tệp MiniLM vào `data/raw/all-MiniLM-L6-v2/` (trọng số 90.888.945 byte). Các lần sau đọc và kiểm tra bản cục bộ. [Phiên bản mô hình đã dùng](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2/tree/1110a243fdf4706b3f48f1d95db1a4f5529b4d41)

Mục này dùng `text_sentence` để đo tỷ lệ bị cắt trên train và suy luận trên mẫu 32 review. Tệp `data/processed/imdb_minilm_pilot.npz` chứa vector, khóa review, phiên bản mô hình, checksum đầu vào và các bảng kiểm tra. Đọc bằng `numpy.load(..., allow_pickle=False)`.

Mục 5.27–5.30 tiếp nối năm ô code của Mục 5.26 trong cùng kernel. Benchmark dùng 512 review train có khóa cố định, thử số luồng trên 64 review rồi đo bốn batch size theo hai thứ tự. Mỗi lần khởi chạy mới có một thư mục riêng tại `data/processed/imdb_minilm_benchmark/<run_id>/`. Để tiếp tục sau gián đoạn, đặt biến môi trường `MINILM_BENCHMARK_RUN` bằng tên thư mục của lượt đó trước khi khởi động kernel và chạy lại từ Mục 5.26. Notebook xác minh `design.json` và mẫu trước khi đọc số đo cũ. Xóa biến môi trường khi muốn đo lại từ đầu.

Trong mỗi lượt, `weights.csv` ghi tên, shape và dtype từng tensor, `threads.csv` và `runs.csv` chứa từng lần đo. `benchmark.csv` tổng hợp tốc độ, `estimates.csv` chứa dự toán và `results.json` ghi cấu hình, checksum cùng các đồng hồ riêng. `vectors.sqlite3` lưu vector truncation theo khóa review, checksum văn bản và cấu hình. Git bỏ qua thư mục kết quả cùng trọng số pretrained.

Mục 5.31–5.35 ưu tiên phiên benchmark Giai đoạn 1 đang chạy trong notebook. Runner độc lập tìm manifest hoàn chỉnh mới nhất khớp CPU, số CPU logic, bản PyTorch, dữ liệu, trọng số và cấu hình số học. Trên máy mới, runner thực hiện benchmark Giai đoạn 1 nếu chưa tìm thấy phiên phù hợp. Có thể chỉ định một phiên cục bộ bằng `MINILM_BENCHMARK_RUN` (32 ký tự hex thường). Để runner tự chọn, để trống biến này. Mỗi cấu hình được đối chiếu trên 512 review train với explicit attention và với cách mã hóa từng chính sách riêng. Các đầu vào còn lại là gói văn bản sạch, n-gram, Word2Vec pooling và không gian đặc trưng được tạo ở các mục trước. Từ thư mục gốc có thể thực thi riêng phần mới bằng lệnh sau.

```powershell
.\.venv-book\Scripts\python.exe scripts/run_imdb_phase2.py
```

Lệnh dùng kernel mới, nạp đúng định nghĩa encoder của notebook và lưu output của từng ô mới. Cache tại `data/processed/imdb_minilm_phase2/<checksum cấu hình>/joint.sqlite3` commit hai vector cùng lúc theo từng khối review. Chạy lại cùng lệnh sau gián đoạn để đọc các khối hoàn chỉnh. Bốn ma trận `.npy` dùng `train_rows.csv` và `test_rows.csv` làm chỉ mục. `embedding_manifest.json` ghi cấu hình và SHA-256. `kmeans.csv` ghi riêng số hàng fit và đánh giá, `sample_scores.csv` chứa silhouette từng điểm, `crosstab.csv` chứa số review theo cụm và nhãn.

Giai đoạn 2 đã mã hóa đủ 50.000 review từ 80.250 đoạn. Tổng thời gian forward dùng chung là 27,21 phút, tổng bốn đồng hồ xử lý là 27,58 phút. Năm mô hình K-Means fit toàn bộ 25.000 review train và dùng chung 2.000 review train để đánh giá. Word2Vec weighted có silhouette cụm cao nhất (0,24417) và ARI 0,04114. MiniLM chunking tăng ARI từ 0,01774 lên 0,02609 so với truncation. Ba hình, bảng chéo cụm–nhãn, thống kê độ dài hai split và các giới hạn diễn giải có trong Mục 5.31–5.34.

Khi đã có kết quả cho cấu hình hiện tại, chạy `python scripts/run_imdb_phase2.py --verify-only` bằng môi trường đồ án để kiểm tra benchmark, bốn ma trận, 50.000 khóa và cosine, rồi tái tạo Mục 5.35. Tùy chọn này chỉ chạy inference đối chứng trên mẫu. Bảng `chunking_by_length.csv` và hình `chunking_by_length.png` nằm cạnh manifest. Trong nhóm từ 763 WordPiece, mức thay đổi trung bình `1 − cosine` là 0,18373 trên train và 0,18534 trên test.

Gói `data/processed/imdb_train_feature_space.zip` chứa `sample.csv` với 2.000 khóa theo thứ tự dùng chung, `coordinates.csv` với tọa độ và hai giá trị silhouette của từng điểm, `silhouette.csv` với thống kê từng lớp, `comparison.csv` với bảng tổng hợp tám biểu diễn và `tsne.png` với tám bản đồ. Manifest ghi tham số t-SNE, seed, phiên bản scikit-learn và SHA-256 của các đầu vào cũng như từng thành phần. Git bỏ qua cả hai gói.

### Giai đoạn 3 · Linear SVM trên IMDb

Mục 5.36–5.41 so sánh TF-IDF (1,1), TF-IDF (1,2), MiniLM truncation và MiniLM chunking. Năm fold dùng chung nhóm nội dung sạch trên 25.000 bài train. Mỗi training fold học từ vựng và IDF của riêng nó. Bốn giá trị C cho mỗi biểu diễn tạo 80 lượt fit CV. Macro-F1 trên 25.000 review test lần lượt là **0,87963 / 0,90312 / 0,81396 / 0,83367**, với C lần lượt bằng **1 / 10 / 1 / 1**. Sau khi loại các dòng trùng train khỏi phép tính, cả bốn mô hình được so trên cùng 24.877 review. Trong nhóm dài hơn 254 WordPiece, chunking tăng Macro-F1 4,962 điểm phần trăm so với truncation.

Từ thư mục gốc, sau khi có gói văn bản sạch, checkpoint MiniLM và kết quả Giai đoạn 2, chạy:

```powershell
.\.venv-book\Scripts\python.exe scripts/run_imdb_phase3.py
```

Runner mở kernel mới và nạp các ô Giai đoạn 3. Nếu có nhiều manifest embedding tương thích, đặt `MINILM_PHASE2_TAG` bằng tên thư mục kết quả Giai đoạn 2 cần dùng. Runner kiểm tra SHA-256 của nguồn và trọng số, rồi mở bốn ma trận ở chế độ chỉ đọc. Trong `data/processed/imdb_linear_svm/`, `cv.zip` lưu bảng fold theo khóa, 80 lượt CV, bảng chọn C, dự đoán OOF và kích thước ma trận từng fold. `evaluation.zip` lưu dự đoán và decision score của từng review, các bảng test, ROC, chi phí, phân tích theo độ dài và McNemar. Hai manifest ghi metadata và checksum từng bảng. Git bỏ qua thư mục kết quả cục bộ. Notebook lưu các bảng và hình để đọc trong Jupyter Book.

## Dựng và đọc Jupyter Book

Ngày 03/12/2026, bốn notebook đã chạy hết 196 ô code, mỗi chương trong một kernel mới. Chương 01, 02, 03 và 06 lần lượt hoàn thành 14/14, 47/47, 22/22 và 113/113 ô, trong 10,8 giây, 415,2 giây, 21,6 giây và 2.727,4 giây. MiniLM dùng lại cache tương thích đã được notebook xác minh. Hai bảng trong chương tổng kết khớp kết quả vừa tái tạo. Bản HTML có đủ 18 liên kết dẫn về các chương nghiên cứu.

Để kiểm định cả bốn notebook theo thứ tự mục lục, chuẩn bị tài nguyên ở các bước trên, đặt ba biến số luồng như phần Adult rồi chạy từ thư mục gốc:

```powershell
.\.venv-book\Scripts\python.exe scripts/verify_book.py
```

Mỗi chương bắt đầu trong một kernel mới. Các ô đọc dữ liệu gốc và ghi lại các gói kết quả theo quy trình của notebook. Để dùng lại benchmark MiniLM tương thích, đặt `MINILM_BENCHMARK_RUN` như ở Mục 5.27–5.30. Bản notebook đã thực thi và `clean_run.json` nằm trong `book/_build/verification/`. Nếu phiên bị ngắt, thêm `--resume` vào lệnh trên. Runner đối chiếu mã nguồn và checksum của các chương đã hoàn thành, rồi chạy chương còn dang dở từ ô đầu. Lệnh build dưới đây đọc các notebook nguồn trong `book/`.

```powershell
$env:PYTHONUTF8 = '1'
.\.venv-book\Scripts\jupyter-book.exe build book --all --warningiserror --keep-going
```

Mở `book/_build/html/index.html` trong trình duyệt. Thứ tự các chương nằm trong `book/_toc.yml`. Lệnh build dùng output đã lưu trong notebook. Khi sửa mã phân tích, chạy lại notebook trước khi dựng sách.

### Xuất bản lại trên GitHub Pages

Kho dùng thư mục gốc của nhánh `gh-pages` để phục vụ HTML tại cùng một địa chỉ. Từ nhánh `main`, sau khi lệnh build thành công, chạy các lệnh sau với tài khoản có quyền đẩy lên kho. Công cụ `ghp-import` chỉ phục vụ xuất bản.

```powershell
.\.venv-book\Scripts\python.exe -m pip install ghp-import==2.1.0
git fetch origin
.\.venv-book\Scripts\ghp-import.exe -n -p -m "Publish Jupyter Book" book/_build/html
```

Ngày 04/12/2026, cả sáu trang công khai khớp bản HTML cục bộ. Hai bảng tổng kết có đủ sáu dòng Adult và bốn dòng IMDb. Cả 18 liên kết tới mục kết quả gốc và 46 hình trong bốn chương đều đã được kiểm tra trực tiếp trên Pages. [Lần triển khai trên GitHub](https://github.com/TVinhQuang/Data_Preprocessing/actions/runs/47231621101)

Hai chương Adult và chương EDA IMDb đã chạy từ kernel sạch ở các lần trước, lần lượt 14/14, 33/33 và 22/22 ô code. Chương 06 với phần POS đã chạy liền mạch 45/45 ô từ kernel sạch trong 2.316,5 giây. Cả 50 lượt fit Logistic Regression đã hội tụ, mỗi review train có đúng một dự đoán ngoài fold cho từng cấu hình và chính sách. WordNet danh từ và WordNet + POS đạt macro-F1 trung bình lần lượt 0,88219 và 0,87919 trong thí nghiệm chính.

Ở mốc Mục 5.1–5.9, toàn bộ chương 06 đã chạy 57/57 ô code từ một kernel sạch trong 1.656 giây (27 phút 36 giây). Đã đọc lại sáu ma trận và đối chiếu 25.000 khóa hàng. Kiểm thử trên 100 corpus nhân tạo × 3 bậc khớp phép tính độc lập. Trên IMDb, cắt trực tiếp cột của CSR ở các ngưỡng 2 và 5 cho cùng số chiều, NNZ và số hàng rỗng với bảng phân tích.

Ở mốc huấn luyện Word2Vec ban đầu, ô nạp dữ liệu và 7/7 ô code mới chạy từ kernel sạch trong 154,1 giây. Nhân BoW unigram với các vector từ rồi chia cho số lượt token đã biết cho kết quả khớp toàn bộ 25.000 vector review train khi lưu dưới dạng `float32`.

Ở mốc Mục 5.19, toàn bộ 71 ô code của chương 06 chạy liền mạch từ kernel sạch trong 1.899,3 giây. Mã và output đã chốt của 125 ô trước đó được bảo toàn. Trọng số CBOW tái tạo khớp từng byte. Đã kiểm tra độc lập 200 batch loss/gradient, 200 corpus cho cửa sổ, 320 kết quả láng giềng và hai cách pooling trên 50.000 review. Sách dựng thành công với `--warningiserror`. Cả 104 bảng và 31 hình khớp output, trong đó chương 06 có 87 bảng và 15 hình.

Ở mốc Mục 5.22, năm ô code cosine mới đã chạy từ kernel sạch trong 24,77 giây. Đã đối chiếu độc lập 175.000 điểm và bảy chênh lệch trung bình toàn train. Nội dung và output của 138 ô cũ khớp bản đã chốt. Sách dựng thành công, 107 bảng và 32 hình HTML khớp output.

Ở mốc Mục 5.25, 11 ô code của Mục 5.20–5.25 đã chạy liền mạch từ một kernel sạch trong 182,6 giây bằng các gói đã lưu. 138 ô trước Mục 5.20 khớp bản đã chốt. Bảy bộ điểm cosine ban đầu giữ nguyên từng giá trị khi thêm Word2Vec weighted. Đã kiểm tra 201 ma trận ở cả dạng dense và CSR, 100 ca ghép cặp, norm cực nhỏ, hàng CSR triệt tiêu và công thức silhouette trên dữ liệu tính tay. Jupyter Book build với cảnh báo coi là lỗi, 115 bảng và 34 hình HTML khớp output.

Lần kiểm tra độc lập đọc lại các gói kết quả và đối chiếu đủ 200.000 điểm cosine, 32.000 giá trị silhouette theo review và AUC của tám biểu diễn. Chạy lại t-SNE bằng cùng cấu hình tái tạo chính xác cả 16.000 cặp tọa độ. Lần kiểm tra này dùng trọng số Word2Vec đã lưu.

Ở Mục 5.26, năm ô code MiniLM chạy từ một kernel sạch trong 80,19 giây. Có 10.281/25.000 review train vượt 254 WordPiece nội dung. Đã đối chiếu 12 ca WordPiece và ba điểm cosine tham chiếu. Trên review ngắn nhất và dài nhất của mẫu 32 bài, phép tính độc lập bằng NumPy/SciPy float64 khớp cả 768 tọa độ với sai lệch tuyệt đối tối đa 1,38 × 10⁻⁷. Đã xác minh khóa mẫu, các phiên bản phụ thuộc và build lại Jupyter Book với cảnh báo coi là lỗi.
