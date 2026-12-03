# Đối chiếu Phần A · Adult Census Income

Cập nhật ngày 03/12/2026. **Phần A đủ điều kiện tạm chốt.** Các lần chạy sạch của hai chương được ghi theo từng phiên bản bên dưới. Ở lần kiểm định toàn sách ngày 03/12/2026, chương 01 và 02 chạy liền mạch trong hai kernel mới, lần lượt đạt 14/14 và 47/47 ô code. Bảng ngưỡng, bảng metric và bảng kiểm thử của §9 khớp bản nghiên cứu đã chốt. Bản Jupyter Book cục bộ đã qua kiểm tra HTML. Trong 24 tiêu chí dưới đây có 22 đạt, một đạt một phần vì còn xuất bản GitHub Pages, và một mục nâng cao đã thực hiện.

Bảng dùng số mục in trong từng notebook. **01** là chương EDA, **02** là chương tiền xử lý. Ba nhóm điểm Phần A lần lượt là EDA và MCAR (10%), ngoại lai và mã hóa (10%), chọn đặc trưng và CV F1 (10%). Các kỹ thuật bắt buộc trong nội dung đề cũng được đối chiếu dưới đây. [Đề và rubric](preprocessing.md) · [Notebook 01](book/01_EDA_tabular.ipynb) · [Notebook 02](book/02_preprocessing_tabular.ipynb)

## Checklist theo yêu cầu

| Yêu cầu | Vị trí | Trạng thái | Bằng chứng |
|---|---|---|---|
| Điều kiện chọn dữ liệu, nguồn và cách tạo tập | 01 §1, 02 §5 mở đầu | Đạt | Hai notebook dùng hai tệp gốc trong ZIP của UCI, nhận diện dấu `?` và chuẩn hóa nhãn test. Có 48.842 dòng, 6 thuộc tính số, 8 phân loại. Trên toàn bộ dữ liệu, hai cột thiếu lần lượt 5,75% và 5,73%. |
| Phân phối từng biến số, kiểm định theo cỡ mẫu và định hướng chuẩn hóa | 01 §2, §5, 02 §7.1 | Đạt | Cả sáu biến có 32.561 quan sát train, dùng D’Agostino–Pearson, lưu thống kê và p trong `normality`. Cả sáu bác bỏ chuẩn ở mức 5%. Histogram, boxplot và phân tích khối tại 0 giải thích các phép biến đổi đem so sánh. |
| Pearson, Spearman, heatmap và xử lý thuộc tính tương quan mạnh | 01 §3, §5 | Đạt | Hai ma trận và bảng đủ 15 cặp số. Không cặp nào vượt 0,90. Đối chứng riêng tìm thấy 16 cặp nhãn–mã học vấn tương ứng một-một. |
| Ma trận thiếu, kiểu dữ liệu và tỉ lệ thiếu | 01 §4 | Đạt | Hình `missingno` có hai ô, một ô cho toàn train và một ô cho các dòng thiếu. Bảng `missing_by_type` có đủ 14 thuộc tính. Trên train, `occupation` thiếu 1.843 dòng (5,66%), `workclass` 1.836 (5,64%), `native-country` 583 (1,79%). Cả ba có dtype `object` trong môi trường đã chạy. |
| Little tổng thể và diễn giải MCAR/MAR/MNAR | 01 §4 và tổng kết §5 | Đạt | Theo hướng giảng viên duyệt ngày 24/11, ghi nhận trong quy trình. Trên sáu biến số đầy đủ, Little có một mẫu quan sát và 0 bậc tự do. Ba cột thiếu là danh nghĩa. Bài giải thích vì sao không báo p Little tổng thể. Ba phép hoán vị bổ trợ cho p đã chỉnh 0,003 / 0,003 / 0,366 theo thứ tự workclass / occupation / native-country. Báo cáo giữ mở khả năng MNAR. |
| Che nhân tạo 10% MCAR, so sánh trung bình, trung vị, mode, k-NN và MICE | 02 §5.1–5.3.1 | Đạt | Đủ k = 3, 5, 10. MICE lấy trung bình năm chuỗi. Bảng RMSE theo sáu cột dùng đơn vị gốc, NRMSE dùng cho so sánh chung. Điền trung bình đứng đầu cả 5 mặt nạ, NRMSE trung bình 1,0370 (SD 0,0359). |
| Chọn chiến lược có lý giải, xử lý thiếu tự nhiên | 02 §5.4–5.5 và nhận xét | Đạt | So sánh đúng nhãn ở các ô che. Chọn mode theo nhóm cho nghề, mode toàn cột cho loại hình việc làm và quốc gia. Báo cáo cả hạn chế với nhãn quốc gia ngoài Mỹ. `imputation_audit` kiểm tra số ô còn thiếu. |
| IQR, Z-score, Isolation Forest, LOF, DBSCAN | 02 §6.1–6.2 | Đạt | IQR và ngưỡng Z tuyệt đối 3. IF đủ ba mức 0,01 / 0,05 / 0,10. LOF đủ 10 / 20 / 50 láng giềng. DBSCAN có mốc tham chiếu và bảng độ nhạy 3 × 3. |
| Tỉ lệ phát hiện và mức trùng giữa phương pháp | 02 §6.2–6.3 | Đạt | `flag_counts`, biểu đồ chín tỉ lệ và heatmap `jaccard` 9 × 9. IQR đánh dấu 41,66%, DBSCAN 5,60%. Jaccard cao nhất ngoài đường chéo là 0,599 giữa Z-score và IF10%. |
| KS trước/sau khi loại ngoại lai, kết luận xử lý | 02 §6.4 và nhận xét | Đạt | `ks_effect` có 54 khoảng cách KS. So với 999 lần bỏ ngẫu nhiên cùng số dòng, hiệu chỉnh theo chín cấu hình. D lớn nhất của IQR là 0,1694 ở giờ làm. Bài giải thích lý do giữ toàn bộ dòng. |
| Min–Max, Z-score, Robust và Quantile | 02 §7.1 | Đạt | Có cả hai đích uniform/normal. `scale_stats7` có 36 dòng × 10 chỉ số, hai hình violin có cột dữ liệu gốc. Sau ma trận p Bonferroni, bảng chi tiết từ `levene7` hiển thị W, p gốc và p Bonferroni cho cả 30 phép thử (5 phương pháp × 6 thuộc tính). |
| One-Hot, Ordinal, Frequency, Binary với trên 20 mức | 02 §7.2–7.3 | Đạt | `native-country` có 41 mức ở phần học và được mã hóa thành 6 bit. Nhận xét so sánh số chiều, F1 và trường hợp gặp nhãn mới. |
| Target Encoding dùng CV tránh lộ nhãn | 02 §7.2 | Đạt | Mỗi dòng học nhận mã từ bốn fold khác. Prior, thống kê đích và giá trị điền đều lấy từ phía học. Mã cho validation dùng `y7_fit`. |
| Đánh giá đa cộng tuyến sau từng cách mã hóa | 02 §7.3 | Đạt | `vif_details7` chứa R² hồi quy phụ và VIF theo từng cột. `encoding_scores7` tổng hợp đủ năm cách. Liên hệ VIF vô hạn với hai cách biểu diễn học vấn. |
| ANOVA F, Chi-square, Mutual Information | 02 §8.2 | Đạt | Xếp sáu biến số bằng F, tám biến phân loại bằng χ² và 14 biến bằng MI. Có giả thuyết, giả định và số đếm kỳ vọng minh họa. Ở fold 1, quốc gia có 10/80 ô với kỳ vọng dưới 5. |
| Random Forest, Gradient Boosting, RFE kèm CV | 02 §8.3–8.4 | Đạt | Gộp độ quan trọng theo thuộc tính gốc. RFE loại từng nhóm và chọn k bằng ba fold trong. Cả năm lượt chọn giữ 14 thuộc tính. |
| CV F1 5-fold, đường F1 theo số đặc trưng và nhận xét cuối | 02 §8.1, §8.4, ô Markdown cuối | Đạt | `fold_results8`, `summary8`, `control_scores8` lưu kết quả. Mốc 14 thuộc tính là 0,7825 (SD 0,0047), tám thuộc tính theo Gradient Boosting là 0,7797 (SD 0,0056). Có đường F1, thanh SD, heatmap hạng và giải thích giới hạn do tập ứng viên khác nhau. |
| PCA, t-SNE, UMAP | 02 §8.5 và ô Markdown cuối | Đạt | Cùng mẫu 2.000 dòng, seed 42. Hai trục PCA giải thích 26,04% phương sai. Hàm `umap_2d` tự dựng đồ thị mờ rồi tối ưu tọa độ bằng NumPy và SciPy. Silhouette theo nhãn lần lượt là 0,1644 / 0,1738 / 0,2183. |
| Tái cân bằng lớp bằng SMOTE, ADASYN, lấy mẫu giảm và chấm trên test gốc | 02 §9.1–9.12 | Nâng cao · đã đạt | Cùng năm fold và baseline Mục 8. Trên 16.281 dòng test gốc, baseline đạt Macro-F1 0,78156. ADASYN nâng recall lớp >50K từ 0,59646 lên 0,88430, thêm ròng 1.107 TP và 2.287 FP. Trên cùng test, baseline đổi ngưỡng đạt Macro-F1 0,789852 và Class Weight đạt Balanced Accuracy 0,818924. Các bảng có đủ chỉ số từng lớp, đường cong, chi phí và độ nhạy theo 14 thuộc tính trùng. |
| Mỗi kỹ thuật có giải thích, code, kết quả, nhận xét cuối | Hai notebook, đặc biệt 01 §1–5 và 02 §5–8 | Đạt | Cả 66 ô Markdown đều có nội dung. Đã đọc các kết luận, kể cả Mục 8 về thứ hạng, CV, hai cột học vấn và giới hạn của phép chiếu. |
| Kết quả định lượng được in/hiển thị và có biến Python để tra | 01 §2.2, 02 §5.3.1, §6.1, §7.1, §8.4–8.5 | Đạt | Output có bảng Levene chi tiết và các mốc F1, p, RMSE, VIF, KS khớp bản trước ở độ chính xác đã in. Điểm của ba phép chiếu nằm trong `projection_scores8`. |
| Phạm vi đánh giá và diễn giải về leakage | 01 §1, 02 §5, §7.2, §8.1–8.5 | Đạt | Đã chỉ rõ validation từng tham gia chọn cách điền, các thống kê được học lại trong fold, và mỗi dòng train được chấm một lần. CV đánh giá bộ chọn dưới chiến lược điền cố định. |
| Mã Python, hướng dẫn môi trường, khả năng tái tạo | README, requirements.txt, hai notebook | Đạt | Môi trường mới dùng CPython 3.12.10, biệt lập khỏi site-packages hệ thống. Cài đúng các phiên bản trong requirements và pip check thành công. Hai notebook chạy hết từ hai kernel mới. |
| Cấu trúc nguồn book, README nộp bài, build và GitHub Pages | book/index.md, cấu hình, mục lục, README | Đạt một phần | Có tên và MSSV, lệnh cài/chạy/build, trang đầu và hai chương Adult. Bản build cục bộ đạt. Còn xuất bản và kiểm tra link GitHub Pages khi hoàn thiện cuốn sách. |

Ở phiên bản trước khi thêm §9.6, Mục 9 đã chạy trong một kernel kiểm chứng riêng và tái hiện khi chạy toàn bộ 39 ô code của chương 02 từ kernel sạch. Đã tính lại các chỉ số từ 130.244 dự đoán ngoài fold và 65.124 dự đoán test. Hai lượt khớp dự đoán, số mẫu và các chỉ số. Bản sách cục bộ có 5 bảng và 1 hình cho Mục 9.

### Nghiệm thu phần bổ sung cuối Adult

| Kiểm tra | Bằng chứng |
|---|---|
| Bảo toàn nghiên cứu cũ | SHA-256 của 90 ô đầu, gồm source và output, vẫn là `1242e3d344cc240a763c7cb26e0f68ca795e260a8b86c4898a7dc38ffc62de71`. Dự đoán và điểm từ bốn mô hình cũ được đọc từ gói §9.5 sau khi kiểm tra checksum và khóa dòng. |
| Trọng số, ngưỡng và metric | Tại §9.11, kiểm tra trọng số bằng dữ liệu tính tay và sáu lượt fit thực. Đã đối chiếu 30 bộ điểm có giá trị bằng nhau và một ca hòa trong dung sai. Metric hai lớp, ROC-AUC và AP khớp ví dụ tính tay. Tính lại các chỉ số cũ cho bốn mô hình trên năm fold và test. ROC-AUC và AP của baseline khớp chính xác ở hai ngưỡng trên năm fold và cả hai tập test. |
| Trùng thuộc tính | Khóa tuple đối chứng khớp mặt nạ và vị trí dòng train đầu tiên trên cả 16.281 dòng test. Có 26 dòng trùng ít nhất một dòng train theo 14 thuộc tính thô. Cả sáu phương án dùng chung 16.255 dòng trong phân tích phụ. |
| Tái lập kết quả | Runner thực thi 8/8 ô code bổ sung từ kernel mới với định nghĩa tiền xử lý gốc. Bản cuối có 105 ô, 47/47 ô code biên dịch thành công. Lượt này tái sử dụng kết quả cũ và chỉ fit sáu lượt Class Weight. Gói bổ sung có 12 bảng, bốn hình PNG và checksum. |
| Bản đọc | Jupyter Book build với `--all --warningiserror --keep-going`, mã thoát 0, chế độ `execute_notebooks: off`. Đã đối chiếu đủ bảy mục 9.6–9.12, tám bảng HTML và bốn hình trong trang Adult. |
| Phạm vi kết luận | Đổi ngưỡng nâng Macro-F1 test từ 0,781560 lên 0,789852, đồng thời tăng 430 dự đoán dương đúng và 565 báo dương nhầm. Class Weight và lấy mẫu giảm đạt cùng recall lớp dương với số mẫu train lần lượt là 32.561 và 15.682. Đây là so sánh mô tả trên Adult. Điểm OOF ở ngưỡng đã chọn dùng cho lựa chọn, và các mô hình fold có thể có thang điểm khác mô hình cuối. |

Mã kiểm thử, số liệu và biểu đồ nằm trong notebook. Có thể tái hiện riêng phần bổ sung bằng runner và gói kết quả của §9.5. [Notebook](book/02_preprocessing_tabular.ipynb) · [Runner](scripts/run_adult_balance_extension.py)

## Dữ liệu đi qua các bước đánh giá như thế nào?

| Bước | Điều đã kiểm tra |
|---|---|
| Tạo dữ liệu | 01 §1 gộp thuộc tính train/test để đếm điều kiện chọn dataset. Phân tích phân phối, tương quan, mẫu thiếu và các mô hình sử dụng train. 02 §5.5 chỉ áp dụng bộ điền học từ train cho test và đếm ô thiếu. |
| Điền và scaling | Khi đánh giá điền số, bộ điền và scaler học từ phần học đã che. Giá trị gốc của ô validation được dùng để chấm. Ở §7, scaler học trên 26.048 dòng rồi biến đổi 6.513 dòng. |
| Chọn cách điền và đánh giá mã hóa | Mục 5 dùng các giá trị thuộc tính đã biết ở validation để chọn cách điền. Mục 7 tái sử dụng chính phép chia đó khi so cách mã hóa. Nhãn thu nhập validation chỉ dùng lúc đánh giá mô hình hoặc so phương sai giữa lớp. Các F1 ở đây là so sánh nội bộ sau khi đã chọn cách điền. |
| Chọn đặc trưng | Mục 8 bắt đầu từ `X_train` gốc. Trong từng fold ngoài, `prepare_fold8` học lại các giá trị điền, scaler và One-Hot. Bộ lọc và mô hình cây dùng nhãn phía học. RFE chạy lại tiền xử lý trong cả ba fold trong. Quyết định *dùng loại bộ điền nào* từ Mục 5 được giữ cố định xuyên suốt, nên CV đánh giá các bộ chọn dưới quyết định đó. |
| Đơn vị quan sát | Với đúng 14 thuộc tính, 26/16.281 dòng test trùng bộ giá trị với ít nhất một dòng train (23 dòng còn trùng cả nhãn). Trong các fold ngoài, số dòng đánh giá trùng bộ giá trị với phía học lần lượt là 9, 7, 9, 8, 4. Adult không cung cấp ID cá nhân để kết luận đó là cùng người. Chỉ số dòng xác nhận mỗi **dòng** được chấm một lần. |
| Tái cân bằng lớp | §9 dùng lại từng phần fit/validation ở §8. Sampler chỉ nhận phần fit sau điền thiếu, chuẩn hóa và mã hóa. Baseline khớp từng fold khi dùng đủ 14 thuộc tính. Bảng OOF và test có khóa vị trí dòng, dự đoán và điểm quyết định để tính lại chỉ số. |
| Giảm chiều | PCA fit trên toàn train để minh họa. t-SNE và UMAP fit trên cùng 2.000 dòng. Nhãn dùng để lấy mẫu phân tầng, tô màu và tính silhouette. Tọa độ của ba phép chiếu không đi vào quy trình tính F1. |

## Những điểm đã chỉnh theo kiểm toán

| Vị trí | Số liệu hoặc cách diễn giải đã kiểm tra |
|---|---|
| 01 §2.2 | `positive_summary` lưu số dòng dương, Q1, trung vị và Q3. Trong 2.712 dòng lãi dương, ba phân vị là 3.411 / 7.298 / 14.084 USD. Với 1.519 dòng lỗ dương, các mức là 1.672 / 1.887 / 1.977 USD. Hình boxplot ghi đúng số dòng và trung vị. |
| 02 §5.3.1 | `nrmse_by_method_column` tổng hợp từ `numeric_by_mask` cho đủ bảy cấu hình và sáu cột. NRMSE của cách điền trung bình cho tuổi là 1,0054 qua năm mặt nạ. |
| 02 §6.1 | `iqr_hours_capital_count` đếm mỗi dòng một lần từ ba mặt nạ giờ làm, lãi và lỗ vốn. Kết quả là 12.124 trong 13.564 dòng do IQR đánh dấu. |
| 02 §7.2, §8.1 | Đã ghi rõ phần đánh giá ở §7 từng tham gia chọn cách điền ở §5. §8 chấm từng dòng, học lại các tham số trong fold và giữ cố định loại bộ điền. |
| 02 §8.4 | `f1_high_income8` hiển thị F1 trung bình của lớp >50K theo từng bộ lọc và số thuộc tính. Đủ 14 thuộc tính đạt 0,6604, tám thuộc tính theo Gradient Boosting đạt 0,6557. F1-macro tương ứng là 0,7825 và 0,7797. Có ghi chú về thứ tự khi đồng hạng ở bảng top ba và heatmap. |

## Kết quả chạy từ kernel sạch và dựng sách

Hai notebook dùng cùng một bản ZIP gốc lấy từ UCI. Sau khi một lần tải trong kernel bị ngắt, lần chạy kiểm chứng dùng đường dẫn `ADULT_ZIP_PATH`. README ghi SHA-256 để đối chiếu. Notebook vẫn hỗ trợ tự tải trực tiếp.

| Kiểm tra | Kết quả thực tế |
|---|---|
| Môi trường | Cài từ `requirements.txt` trong venv độc lập trên Windows, CPython 3.12.10. `pip check` báo không có xung đột. Dùng nbclient 0.10.2 và ipykernel 7.3.0. |
| Notebook 01 | Chạy liền mạch 14/14 ô code từ kernel sạch trong 20,9 giây. Số liệu trong bảng và output văn bản khớp bản trước. |
| Notebook 02 | Chạy liền mạch 33/33 ô code từ kernel sạch trong 388,8 giây, gồm cả Levene, CV lồng nhau và UMAP tự cài. BLAS và OpenMP dùng một luồng theo cấu hình ghi trong README. |
| Đối chiếu với bản lưu trước | Các bảng và output văn bản ngoài ô chiếu 2D khớp bản trước. Trong ô chiếu, silhouette PCA và t-SNE lần lượt là 0,1644 và 0,1738. Hai lần chạy UMAP tự cài trên cùng mẫu đều cho 0,2183 ở độ chính xác hiển thị. Đã kiểm tra đồ thị đối xứng, trọng số trong khoảng (0, 1], đường chéo bằng 0, điểm trùng, thành phần rời và khả năng tái lập với seed cố định. |
| Build và kiểm tra HTML | Jupyter Book dựng lại với `--all --warningiserror --keep-going`, mã thoát 0. Trang đầu liên kết tới cả ba chương. Đã đối chiếu toàn bộ hình và bảng HTML từ output từng chương với notebook. Hai chương Adult có 5 + 7 hình và 1 + 2 bảng HTML, gồm cả bảng Levene. Bản IMDb có Mục 3 về từ vựng gồm 4 hình và 11 bảng HTML. |

Lần cập nhật bảng Levene ở §7.1 đã chạy lại ba ô nạp Adult, chuẩn hóa và kiểm định trong một kernel sạch. Cả 30 dòng của bảng chi tiết khớp với `levene7` ở độ chính xác hiển thị. Bảng p Bonferroni ban đầu khớp nguyên văn với output đã lưu trước đó. Đã kiểm tra định dạng notebook và dựng lại sách với `--warningiserror` (mã thoát 0). Trang HTML chứa cả bảng ban đầu và đủ 30 dòng của bảng chi tiết.

## Phần còn lại trước khi nộp

Phần B IMDb đã tạm chốt qua Linear SVM. Mục nâng cao tái cân bằng Adult đã hoàn thành ở §9. [Checklist IMDb](KIEM_TRA_PHAN_B.md) Sau khi hoàn thiện cuốn sách, cần xuất bản trên GitHub Pages, kiểm tra URL và các chương ở bản công khai, thêm link vào README và nộp Moodle. Đối chứng bằng CV theo nhóm thuộc tính trùng hoặc chọn lại chiến lược điền trong từng fold là các nghiên cứu mở rộng.
