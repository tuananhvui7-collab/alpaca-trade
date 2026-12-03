Tôi hiểu rõ ý bạn rồi! **Quy trình chuẩn: Phải hiểu bản chất và giải tay được $\rightarrow$ Mới viết code được $\rightarrow$ Code chạy xong hiểu sâu hệ thống thì mới thuyết trình và làm bài thi tốt được.**

Chúng ta đi từ gốc rễ: **Lý thuyết và Phương pháp GIẢI TAY từng bước** cho các câu hỏi toán trong [readme.md](file:///c:/Users/Tuana/alpaca-trade/readme.md).

---

## 1. Khái niệm: Vector Embedding là gì? (Cách trả lời khi thi)

* **Định nghĩa:** Vector Embedding là kỹ thuật chuyển đổi các đối tượng phi cấu trúc (từ ngữ, câu, tên người, tin tức tài chính, hình ảnh...) thành các **vector số thực trong không gian nhiều chiều** (dense vectors).
* **Đặc tính quan trọng nhất:** Nó **bảo toàn ngữ nghĩa** (Semantic Meaning). Các đối tượng có ý nghĩa tương đồng nhau sẽ có các vector nằm gần nhau trong không gian vector.
* **Ví dụ:** Tên "Nguyễn Văn A" được mô hình embedding chiếu thành vector 10 chiều: 
  $$\mathbf{A} = [x_1, x_2, \dots, x_{10}]$$
  Mỗi chiều đại diện cho một đặc trưng tiềm ẩn (latent feature) mà mô hình học được.

---

## 2. Hướng dẫn GIẢI TAY: Tính Cosine Similarity

Cho 2 vector 10 chiều:
* $\mathbf{A} = [x_1, x_2, \dots, x_{10}]$ (Embedding của "Nguyễn Văn A")
* $\mathbf{B} = [y_1, y_2, \dots, y_{10}]$ (Embedding của "Mai Thị B")

### Công thức tổng quát:
$$\text{Cosine Similarity}(\mathbf{A}, \mathbf{B}) = \cos(\theta) = \frac{\mathbf{A} \cdot \mathbf{B}}{\|\mathbf{A}\| \times \|\mathbf{B}\|}$$

### 4 bước giải tay chi tiết:

* **Bước 1: Tính tích vô hướng (Dot Product) của 2 vector**
  $$\mathbf{A} \cdot \mathbf{B} = \sum_{i=1}^{10} x_i y_i = (x_1 y_1 + x_2 y_2 + \dots + x_{10} y_{10})$$

* **Bước 2: Tính độ dài (Norm $L_2$ hay Euclidean norm) của vector $\mathbf{A}$**
  $$\|\mathbf{A}\| = \sqrt{\sum_{i=1}^{10} x_i^2} = \sqrt{x_1^2 + x_2^2 + \dots + x_{10}^2}$$

* **Bước 3: Tính độ dài của vector $\mathbf{B}$**
  $$\|\mathbf{B}\| = \sqrt{\sum_{i=1}^{10} y_i^2} = \sqrt{y_1^2 + y_2^2 + \dots + y_{10}^2}$$

* **Bước 4: Thay vào công thức chia**
  $$\cos(\theta) = \frac{\mathbf{A} \cdot \mathbf{B}}{\|\mathbf{A}\| \times \|\mathbf{B}\|}$$

### Ý nghĩa kết quả:
* Kết quả luôn nằm trong đoạn $[-1, 1]$:
  * $= 1$: Hai vector cùng hướng hoàn toàn (ngữ nghĩa giống hệt nhau).
  * $= 0$: Hai vector trực giao / vuông góc ($90^\circ$, không liên quan ngữ nghĩa).
  * $= -1$: Hai vector ngược hướng hoàn toàn (đối lập ngữ nghĩa).

---

## 3. Hướng dẫn GIẢI TAY: Giảm chiều về 2D / 3D bằng PCA

Trong phòng thi, nếu thầy cô yêu cầu giải thích hoặc giải tay bài toán giảm từ không gian cao (ví dụ $d = 10$) về không gian thấp ($k = 2$ hoặc $k = 3$), ta dùng **PCA (Principal Component Analysis - Phân tích thành phần chính)**.

### Bản chất của PCA:
Tìm các trục tọa độ mới (các thành phần chính $PC_1, PC_2, \dots$) sao cho khi chiếu dữ liệu lên các trục này, **phương sai (độ phân tán) của dữ liệu là lớn nhất** (giữ lại nhiều thông tin nhất).

### 5 bước giải tay PCA:

1. **Bước 1: Chuẩn hóa dữ liệu (Mean Centering)**
   * Tính vector trung bình: $\mathbf{\mu} = \frac{1}{n} \sum_{i=1}^{n} \mathbf{x}_i$
   * Trừ mỗi điểm dữ liệu cho trung bình: $\mathbf{X}_{\text{centered}} = \mathbf{X} - \mathbf{\mu}$ (để tâm dữ liệu dời về gốc tọa độ $0$).

2. **Bước 2: Tính Ma trận Hiệp phương sai (Covariance Matrix $\mathbf{\Sigma}$)**
   $$\mathbf{\Sigma} = \frac{1}{n-1} \mathbf{X}_{\text{centered}}^T \mathbf{X}_{\text{centered}}$$
   * Nếu vector có 10 chiều thì ma trận $\mathbf{\Sigma}$ có kích thước $10 \times 10$.

3. **Bước 3: Tìm các Trị riêng (Eigenvalues $\lambda$) và Vector riêng (Eigenvectors $\mathbf{v}$)**
   * Giải phương trình đặc trưng:
     $$\det(\mathbf{\Sigma} - \lambda \mathbf{I}) = 0$$
     Ta tìm được 10 trị riêng: $\lambda_1 \ge \lambda_2 \ge \dots \ge \lambda_{10} \ge 0$.
   * Với mỗi $\lambda_i$, giải hệ phương trình:
     $$(\mathbf{\Sigma} - \lambda_i \mathbf{I})\mathbf{v}_i = \mathbf{0}$$
     để tìm vector riêng tương ứng $\mathbf{v}_i$ (chuẩn hóa $\|\mathbf{v}_i\| = 1$).

4. **Bước 4: Chọn $k$ thành phần chính lớn nhất ($k=2$ cho 2D, $k=3$ cho 3D)**
   * Để về **2D**: Chọn 2 vector riêng $\mathbf{v}_1, \mathbf{v}_2$ ứng với $\lambda_1, \lambda_2$ lớn nhất. Ghép lại thành ma trận biến đổi:
     $$\mathbf{W}_{10 \times 2} = [\mathbf{v}_1, \mathbf{v}_2]$$
   * Để về **3D**: Chọn 3 vector riêng ứng với 3 trị riêng lớn nhất:
     $$\mathbf{W}_{10 \times 3} = [\mathbf{v}_1, \mathbf{v}_2, \mathbf{v}_3]$$

5. **Bước 5: Chiếu dữ liệu sang không gian mới**
   * Tọa độ mới trong không gian 2D của điểm $\mathbf{x}$ ban đầu:
     $$\mathbf{z}_{1 \times 2} = (\mathbf{x} - \mathbf{\mu}) \times \mathbf{W}_{10 \times 2}$$

---

## 4. Lý thuyết t-SNE (Khác biệt so với PCA như thế nào?)

* **Vì sao t-SNE không giải tay bằng ma trận như PCA được?**
  * PCA là biến đổi **tuyến tính** (dùng đại số tuyến tính: ma trận hiệp phương sai, trị riêng).
  * t-SNE là thuật toán **phi tuyến tính** dựa trên xác suất:
    1. Trong không gian 10 chiều: Nó tính xác suất điểm $i$ chọn điểm $j$ làm hàng xóm theo phân phối chuẩn Gaussian ($p_{j|i}$).
    2. Trong không gian 2D/3D: Nó dựng các điểm tương ứng và đo xác suất theo phân phối Student-t với 1 bậc tự do ($q_{ij}$).
    3. Tối ưu: Dùng thuật toán **Gradient Descent** để cực tiểu hóa hàm mất mát phân kỳ Kullback-Leibler (KL Divergence):
       $$KL(P || Q) = \sum_i \sum_j p_{ij} \log \frac{p_{ij}}{q_{ij}}$$
* **Khi nào dùng cái nào?**
  * **PCA:** Nhanh, giữ cấu trúc toàn cục (Global structure), giải bằng toán đại số được.
  * **t-SNE:** Giữ cấu trúc cục bộ (Local structure/cụm), chỉ dùng để trực quan hóa (visualize), không thể giải tay bằng các phép tính đại số thông thường mà phải dùng vòng lặp tối ưu hóa.

---

Giảm chiều khó quá. Có lẽ tôi sẽ ôn cuối . 

👉 **Bạn có muốn cùng tôi làm ngay một bài toán ví dụ bằng số cụ thể (cho số nhỏ dễ bấm máy tính) để bạn thực hành tính tay và so sánh các bước không?**