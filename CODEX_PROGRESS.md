# Trạng thái đồ án cá nhân · Tiền xử lý dữ liệu

- Mục 4.6–4.11 WordNet + POS hoàn tất. Trên 25.000 bài train, D/E đạt macro-F1 0,88219 / 0,87919 khi giữ token và 0,87699 / 0,87519 khi lọc. E có 5.702 dạng nguồn nhiều lemma, collision 33,605%, 64.494 dạng đầu ra. Gói tagger và WordNet đã được xác minh trong data/raw. Chương 06 chạy sạch 45/45 ô trong 2.316,5 giây, 50 lượt fit hội tụ, đủ dự đoán OOF. Mã kiểm tra của 77 ô cũ khớp. Bước kế tiếp của đề là vector hóa văn bản.

- Mục 4 chương 06 đã hoàn tất. Macro-F1 trung bình là 0,88188 / 0,87859 / 0,87783 / 0,88219 với gốc / Porter / Snowball / WordNet danh từ. Số đếm collision và 20 điểm từng fold khớp phép đối chứng độc lập. Chương chạy liền mạch 39/39 ô từ kernel sạch trong 1.066,3 giây, bảng và hình Mục 4 tái hiện khớp. Mã kiểm tra 68 ô cũ khớp. Bước tiếp theo theo đề là vector hóa văn bản.

- Chương 06 §3 Stop Words đã hoàn tất cả ba cấu hình A/B/C. Macro-F1 trên test gốc là 0,81161 / 0,82181 / 0,82254. Sau khi loại khỏi phép tính 123 dòng test trùng văn bản sạch với train (95 neg, 28 pos), macro-F1 là 0,81126 / 0,82126 / 0,82203. B có một cặp chuỗi sau lọc nằm ở hai fold.
- Chương 06 chạy từ kernel sạch 35/35 ô code trong 760,3 giây. Đã khớp mã kiểm tra của 54 ô cũ, 12 phiên bản thư viện và các import. Đã đối chiếu MI trên 100 ma trận và tái hiện kết quả C từ số đếm token độc lập. Kết quả chi tiết ở Mục 3.5–3.11.

- Tuân thủ danh sách thư viện của đề. Đã tự cài UMAP bằng NumPy/SciPy trong 02 §8.5 và BPE bằng Python trong 06 §2.2. Các gói bên thứ ba do mã phân tích import là NumPy, pandas, SciPy, scikit-learn, Matplotlib, missingno và NLTK.

- Phần A đã hoàn thiện và tạm chốt ngày 30/11/2026. Tác giả Trần Vinh Quang, MSSV 24127523. [Quy trình](QUY_TRINH.md) · [Checklist và bằng chứng](KIEM_TRA_PHAN_A.md).
- Đã sửa giới hạn đánh giá ở Mục 7–8 và thêm bốn phần số liệu trong hai notebook. Giữ nguyên hướng Little giảng viên duyệt, thuật toán và seed.
- Môi trường .venv-book vượt qua pip check. Hai notebook Adult đã chạy sạch 14/14 (20,9 s) và 33/33 ô (388,8 s). Silhouette PCA / t-SNE / UMAP tự cài là 0,1644 / 0,1738 / 0,2183. Một lần chạy kiểm chứng UMAP độc lập cho cùng điểm.
- Đã build Jupyter Book cục bộ với cảnh báo coi như lỗi và đối chiếu liên kết Mục 4.6, 26 hình và 74 bảng HTML với output. Bản đọc nằm tại book/_build/html/index.html.
- Đã bổ sung bảng Levene ở 02 §7.1. Riêng lần cập nhật này đã chạy lại ba ô liên quan từ kernel sạch, đối chiếu đủ 30 dòng W, p gốc và p Bonferroni với `levene7`. Build với `--warningiserror` trả mã 0. HTML có cả bảng p Bonferroni ban đầu và bảng chi tiết.
- Checklist Phần A gồm 22 Đạt, 1 Đạt một phần (xuất bản GitHub Pages còn thiếu), 1 Nâng cao. Mục tái cân bằng Adult còn mở.
- Notebook 03 đã hoàn tất hai mục đầu. Bản gốc IMDb v1.0 lưu tại `data/raw/aclImdb_v1.tar.gz` và khớp SHA-256 đã công bố. Train và test mỗi tập có 12.500 bài mỗi nhãn và 0 bài trống. Trung vị trên train là 174 từ ở cả hai lớp. Hai kiểm định Mann–Whitney U cho p gốc 0,6548 và 0,8757 theo số từ và ký tự.
- Mục 1 có bảng cấu trúc, tỉ lệ lớp và kiểm tra trùng nguyên văn. Có 49.582 nội dung phân biệt, 0 khóa trùng và 0 nội dung xung đột nhãn. Train có 92 nội dung lặp, test có 191 và có 123 nội dung chung giữa hai tập. Các số đếm khớp với phép đối chiếu độc lập bằng Counter và tập hợp.
- IMDb đã hoàn thành Text EDA và Mục 4 tổng kết. Mục 3 dùng đủ 25.000 bài train. Hai top 50 có 46 từ chung, TTR tiêu cực / tích cực là 1,960% / 1,981%, số mũ Zipf hạng 10–1.000 là 1,081 / 1,060. Hai word cloud đều đạt 50/50 từ, 0 cặp chồng lấn, 0 hộp vượt khung. Ca 5 từ cho cùng bố cục khi chạy lại, ca khung hẹp báo lỗi.
- Đối chứng TTR với 10 mẫu không hoàn lại, mỗi mẫu 100.000 token mỗi lớp, seed 42. Trung bình tiêu cực / tích cực là 11,783% / 12,554%, độ lệch chuẩn mẫu 0,054 / 0,065 điểm phần trăm. Đã chạy lại từ kernel sạch đủ 22/22 ô và kiểm tra các bảng, hình, output nghiên cứu cũ cùng import của ba notebook đầu.
- Chương 06 đã sửa thứ tự HTML/chữ thường, xử lý URL, giữ chữ trong hashtag và chuẩn hóa điểm. Trên train, từ vựng 100.965 → 80.723 dạng, tổng token 5.941.001 → 5.807.251. Sau làm sạch có 95 nhóm trùng ở train, 194 ở test, 123 nội dung chung và 0 nội dung khác nhãn. Vượt qua 20 ca hồi quy, 3 kiểm tra từng bước và kiểm tra làm sạch lần hai trên 25.000 bài train. Chạy sạch 12/12 ô trong 107 giây. Các notebook 01–03 giữ cùng SHA-256.
- Đã lưu và đọc lại ba phiên bản của 50.000 bài ở `data/processed/imdb_cleaning_views.jsonl.gz` (Git bỏ qua) và kiểm chứng độc lập số liệu từ vựng, trùng lặp.
- Chương 06 §2 hoàn tất. OOV trên test là 0,906080% cho từ, 96,438536% cho câu, 0,000045% cho ký tự và 0,000183% cho BPE. BPE học 2.000 lần gộp trên train. NLTK 3.10.4 đã cài, pip check đạt. BPE khớp phép đối chứng trên 100 corpus tổng hợp. Chạy sạch 18/18 ô trong 274,8 giây, số liệu Mục 1 giữ nguyên.
- Chương 06 §2.6–2.10 hoàn thành. Chạy sạch 24/24 ô trong 1.038,1 giây, tái hiện output 34 ô gốc và giữ nguyên mã kiểm tra của 22 ô Text Cleaning. Hai thiết kế đầu vào, khảo sát BPE 1.000/5.000/10.000 ký hiệu cùng mốc 2.000 merges, bảng OOV theo review, độ dài, thời gian và đồ thị đã có trên sách. Kiểm thử BPE với 500 corpus, bất biến khi mã hóa test, công thức thống kê và toàn bộ 12 phiên bản thư viện đều đạt. Đối chiếu độc lập 6 và 11 review test chứa ký tự OOV ở hai thiết kế.

- Kernel POS · Hoàn tất 45/45 ô từ kernel sạch trong 2316.5 s.
