# 🧠 Tổng Quan & Phân Loại Machine Learning

Rất hiểu cảm giác của bạn — Machine Learning (ML) **dễ gây rối** vì có **nhiều thuật toán**, lại **phân nhánh lồng nhau**, và đôi khi **cùng tên nhưng khác ngữ cảnh**.  
Mình sẽ giúp bạn **sắp xếp lại toàn bộ** theo cách **rõ ràng, có hệ thống**, từ **phân loại cấp cao xuống chi tiết từng nhóm thuật toán**, kèm **mục đích** và **ví dụ minh họa**.

---

## 🧭 1. Cấu Trúc Tổng Quan Của Machine Learning

ML được chia **theo bản chất của dữ liệu huấn luyện** thành **3 nhánh chính** (mặc dù bạn chỉ nêu 2, nhưng thực tế có 3):

| Nhánh | Dữ liệu huấn luyện | Mục tiêu chính | Ghi chú |
|------|--------------------|----------------|--------|
| **Supervised Learning** | Có **input + label** (đáp án) | Dự đoán label mới | Phổ biến nhất |
| **Unsupervised Learning** | Chỉ có **input**, **không có label** | Khám phá cấu trúc ẩn | Dữ liệu “hoang dã” |
| **Reinforcement Learning (RL)** | Không có cặp (input, label), chỉ có **phần thưởng/trừng phạt** | Học chính sách hành động tối ưu | Dùng trong game, robot |

> ✅ **RL thường được tách riêng**, nên nếu bạn chỉ thấy 2 nhánh, người ta đang **bỏ qua RL** để đơn giản.

---

## 🔍 2. Supervised Learning (Học Có Giám Sát)

> **Mục tiêu**: Dựa vào dữ liệu đã biết **kết quả**, học cách dự đoán kết quả cho dữ liệu mới.

### ➤ Chia Theo Kiểu Output (Label)

#### A. Classification (Phân Loại)
→ Output là **giá trị rời rạc** (category, class)

| Loại | Mô tả | Ví dụ thuật toán |
|------|-------|------------------|
| **Binary Classification** | 2 lớp | Logistic Regression, SVM, Decision Tree |
| **Multiclass Classification** | >2 lớp | Random Forest, k-NN, Naive Bayes, Neural Networks |
| **Multilabel Classification** | 1 mẫu → nhiều nhãn | Binary Relevance + base classifier |

> 💡 **Chú ý**: Hồi quy logistic (**Logistic Regression**) **không phải hồi quy**, mà là **phân loại** (dù tên có “regression”) — đây là **nguồn nhầm lẫn phổ biến**!

---

#### B. Regression (Hồi Quy)
→ Output là **số liên tục**

| Mô tả | Ví dụ thuật toán |
|------|------------------|
| Dự đoán giá trị số thực | Linear Regression, Polynomial Regression, SVR (Support Vector Regression), Decision Tree Regressor, Random Forest Regressor, Neural Networks |

> ✅ **Phân biệt nhanh**:  
> - Dự đoán **loại hoa** → Classification  
> - Dự đoán **giá nhà** → Regression

---

## 🔍 3. Unsupervised Learning (Học Không Giám Sát)

> **Mục tiêu**: Không có đáp án → tìm **mẫu**, **cấu trúc**, **biểu diễn tốt hơn**.

### ➤ Chia Theo Nhiệm Vụ Chính

#### A. Clustering (Gom Cụm / Gộp Nhóm)
→ Nhóm các điểm dữ liệu **tương tự nhau** lại

| Thuật toán | Đặc điểm |
|-----------|--------|
| **k-Means** | Số cụm cố định, dựa trên khoảng cách Euclid |
| **Hierarchical Clustering** | Tạo cây phân cụm (dendrogram) |
| **DBSCAN** | Không cần chỉ định số cụm, phát hiện outlier |
| **Gaussian Mixture Models (GMM)** | Dựa trên xác suất, mềm dẻo hơn k-Means |

> 🎯 **Ứng dụng**: Phân khúc khách hàng, nén ảnh, phát hiện bất thường.

---

#### B. Dimensionality Reduction (Giảm Chiều)
→ Giảm số đặc trưng (features) mà **giữ thông tin quan trọng**

| Thuật toán | Loại | Ghi chú |
|-----------|------|--------|
| **PCA** (Principal Component Analysis) | Tuyến tính | Phổ biến nhất, dùng SVD |
| **t-SNE** | Phi tuyến | Tốt cho **visualize** 2D/3D, nhưng không dùng để train |
| **UMAP** | Phi tuyến | Nhanh hơn t-SNE, giữ cấu trúc toàn cục tốt hơn |
| **Autoencoder** (DL) | Học biểu diễn | Dùng mạng neural để nén → giải nén |

> 💡 **Lưu ý**: Autoencoder **thuộc Deep Learning**, nhưng **nhiệm vụ** là giảm chiều → xếp vào unsupervised.

---

#### C. Association Rule Learning (Học Luật Kết Hợp)
→ Tìm **mối quan hệ giữa các mục** trong dữ liệu giao dịch

- **Ví dụ**: “Người mua bỉm thường mua sữa”
- **Thuật toán**: Apriori, FP-Growth

> 📌 Ít được nhấn mạnh trong ML cơ bản, nhưng rất quan trọng trong **data mining**.

---

#### D. Anomaly Detection (Phát Hiện Bất Thường)
- Có thể dùng **unsupervised** (không có nhãn bất thường) hoặc **semi-supervised**.  
- **Thuật toán**: Isolation Forest, One-Class SVM, Autoencoder reconstruction error.

> ✅ Nhiều tài liệu xếp vào **clustering** hoặc **riêng biệt** — tùy cách trình bày.

---

## 🌐 4. Các Nhánh Lai / Hiện Đại (Thường Gây Nhầm)

### ➤ Semi-Supervised Learning
- **Dữ liệu**: Vừa có **ít nhãn**, vừa có **nhiều dữ liệu không nhãn**.  
- **Ý tưởng**: Dùng dữ liệu không nhãn để **cải thiện mô hình**.  
- **Ví dụ**: Label Propagation, MixMatch (trong DL).

### ➤ Self-Supervised Learning
- **Không có nhãn thật**, nhưng **tự tạo nhãn** từ dữ liệu (ví dụ: che một phần ảnh → đoán phần bị che).  
- **Bản chất**: Là **supervised**, nhưng **nhãn được sinh tự động** → thường xếp vào **unsupervised** vì không cần gán tay.

> 🔥 Đây là lý do bạn thấy **“hồi quy” trong unsupervised**: Ví dụ, autoencoder **hồi quy** đầu ra bằng đầu vào gốc → nhưng **nhiệm vụ là học biểu diễn**, nên **xếp vào unsupervised**.

---

## 🧩 5. Tóm Lại: Bảng Phân Loại Rõ Ràng

| Nhánh chính | Nhiệm vụ con | Output | Thuật toán tiêu biểu |
|-------------|--------------|--------|----------------------|
| **Supervised** | Classification | Rời rạc | Logistic Regression, SVM, k-NN, Decision Tree, RF, NN |
|               | Regression     | Liên tục | Linear Regression, SVR, RF Regressor, NN |
| **Unsupervised** | Clustering | Nhãn nhóm ẩn | k-Means, DBSCAN, GMM |
|                 | Dimensionality Reduction | Vector chiều thấp | PCA, t-SNE, UMAP, Autoencoder |
|                 | Association Rules | Luật kết hợp | Apriori |
|                 | Anomaly Detection | Nhãn bất thường | Isolation Forest |

---

## 💡 6. Mẹo Nhớ Nhanh & Tránh Nhầm

1. **Hỏi**: “Dữ liệu có **label thật** do con người gán không?”  
   → Có: **Supervised**  
   → Không: **Unsupervised** (hoặc self-/semi-supervised)

2. **Hỏi**: “Mình đang **dự đoán** hay **khám phá**?”  
   → Dự đoán → Supervised  
   → Khám phá → Unsupervised

3. **‘Hồi quy’ trong unsupervised** thường là **kỹ thuật phụ**, không phải mục tiêu chính  
   (ví dụ: autoencoder dùng MSE loss → giống hồi quy, nhưng mục tiêu là nén dữ liệu).

---