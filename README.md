# Đồ án cá nhân · Tiền xử lý dữ liệu

**Trần Vinh Quang · MSSV 24127523**

Môn Khai thác dữ liệu ứng dụng.

Phần A khảo sát tiền xử lý dữ liệu bảng Adult Census Income cho bài toán phân loại thu nhập trên 50.000 USD/năm. Adult có 32.561 dòng train, 16.281 dòng test và 14 thuộc tính đầu vào. Phần B đã chọn IMDb Movie Reviews, gồm 25.000 bài có nhãn cho mỗi tập train và test. Phân tích IMDb là giai đoạn kế tiếp. [Adult tại UCI](https://archive.ics.uci.edu/dataset/2/adult) · [IMDb tại Hugging Face](https://huggingface.co/datasets/stanfordnlp/imdb)

| Chương | Nội dung |
|---|---|
| [01 · Khám phá Adult](book/01_EDA_tabular.ipynb) | Phân phối, tương quan, cơ chế thiếu và đối chiếu hai cách ghi học vấn. |
| [02 · Tiền xử lý Adult](book/02_preprocessing_tabular.ipynb) | Điền khuyết, ngoại lai, chuẩn hóa, mã hóa, chọn đặc trưng và các phép chiếu PCA, t-SNE, UMAP. |

[Trang giới thiệu sách](book/index.md) · [Đề và rubric](preprocessing.md) · [Đối chiếu Phần A](KIEM_TRA_PHAN_A.md) · [Quy trình đồ án](QUY_TRINH.md)

## Cài môi trường

Dùng CPython 3.12.10, 64 bit. Chạy các lệnh PowerShell sau tại thư mục gốc của repository. Danh sách phiên bản gồm thư viện phân tích, kernel và công cụ dựng sách. [requirements.txt](requirements.txt)

```powershell
py -3.12 -m venv .venv-book
.\.venv-book\Scripts\python.exe -m pip install -r requirements.txt
.\.venv-book\Scripts\python.exe -m pip check
```

## Tái hiện kết quả

Mỗi chương tự đọc hai tệp gốc từ UCI. Có thể chạy từng chương trong VS Code với kernel `.venv-book\Scripts\python.exe`, hoặc dùng lệnh dưới đây để chạy lần lượt từ kernel mới và lưu output vào notebook.

```powershell
.\.venv-book\Scripts\jupyter-execute.exe --inplace --timeout=1800 book/01_EDA_tabular.ipynb book/02_preprocessing_tabular.ipynb
```

Nếu muốn dùng cùng một bản tải về cho cả hai kernel, tải ZIP của UCI một lần rồi đặt `ADULT_ZIP_PATH` bằng đường dẫn tuyệt đối đến file trước khi chạy. SHA-256 của ZIP dùng trong lần kiểm tra là `7537312dd56c2b98035880805ce99e68183a30ee468aa5329d6df0fbb3cc21bb`. Có thể đối chiếu bằng `Get-FileHash -Algorithm SHA256`. [Tải Adult ZIP gốc](https://archive.ics.uci.edu/static/public/2/adult.zip)

Notebook 02 tốn thời gian nhất ở đánh giá điền khuyết qua năm mặt nạ, khảo sát DBSCAN, CV lồng nhau cho RFE và lần đầu biên dịch UMAP. Tham số timeout trong lệnh trên áp dụng cho từng ô.

## Dựng và đọc Jupyter Book

```powershell
.\.venv-book\Scripts\jupyter-book.exe build book --all --warningiserror --keep-going
```

Mở `book/_build/html/index.html` trong trình duyệt. Trang đầu và hai chương dùng mục lục trong `book/_toc.yml`. Lệnh build dùng output đã lưu trong notebook. Khi sửa mã phân tích, chạy lại notebook trước khi dựng sách.

Ngày 30/11/2026, hai chương đã chạy lại từ hai kernel sạch (14/14 và 32/32 ô). Bản HTML cục bộ đã build và đối chiếu đủ 12 hình, hai bảng HTML cùng các bảng số mới. Link GitHub Pages sẽ được bổ sung vào README khi cuốn sách được xuất bản.
