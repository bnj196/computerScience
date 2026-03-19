from typing import Dict, List, Any

class KPDLPipeline:
    """
    Mô phỏng pipeline Khai phá Dữ liệu (KPDL) theo đề cương thực chiến.
    Tập trung vào luồng công việc, không lý thuyết — sẵn sàng gắn vào dự án thật.
    """

    def __init__(self, data_source: str = "raw_data.csv"):
        self.data_source = data_source
        self.raw_data = None
        self.processed_data = None
        self.model = None
        self.results = {}

    # ───────────────────────────────────────
    # GIAI ĐOẠN 1: GIỚI THIỆU & CHUẨN BỊ
    # ───────────────────────────────────────

    def step_1_1_introduction(self):
        print("(KPDL) 1.1: Giới thiệu chung — Biến dữ liệu thành tri thức có giá trị.")

    def step_1_2_origin(self):
        print("(KPDL) 1.2: Nguồn gốc — Giao thoa giữa thống kê, ML, DB và AI.")

    def step_1_3_pipeline(self):
        print("(KPDL) 1.3: Pipeline chuẩn: Thu thập → Tiền xử lý → Mô hình → Đánh giá → Triển khai")

    def step_1_4_relationships(self):
        print("(KPDL) 1.4: Liên hệ —")
        print("   • Big Data: xử lý quy mô")
        print("   • Data Science: KPDL là cốt lõi")
        print("   • CS: cung cấp thuật toán & tối ưu")

    def step_1_5_applications(self):
        print("(KPDL) 1.5: Ứng dụng thực tế:")
        print("   • Phát hiện gian lận")
        print("   • Gợi ý sản phẩm")
        print("   • Phân tích mạng xã hội")
        print("   • Dự báo tài chính & nhu cầu")

    # ───────────────────────────────────────
    # GIAI ĐOẠN 2: CHUẨN BỊ DỮ LIỆU
    # ───────────────────────────────────────

    def step_2_1_collect_data(self):
        print(f"(KPDL) 2.1: Thu thập dữ liệu từ {self.data_source}")
        # Trong thực tế: dùng PySpark, requests, API, crawler...
        self.raw_data = "mock_raw_data"

    def step_2_2_represent_raw(self):
        print("(KPDL) 2.2: Biểu diễn dữ liệu thô — JSON, CSV, Parquet...")
        # Trong thực tế: chuẩn hóa schema, xử lý encoding

    def step_2_3_practice_data_prep(self):
        print("(KPDL) 2.3: Thực hành — Lưu dữ liệu thô vào data lake (HDFS/S3)")

    # ───────────────────────────────────────
    # GIAI ĐOẠN 3: TIỀN XỬ LÝ
    # ───────────────────────────────────────

    def step_3_1_analyze_structure(self):
        print("(KPDL) 3.1: Phân tích cấu trúc — missing, outlier, distribution")

    def step_3_2_extract_features(self):
        print("(KPDL) 3.2: Trích đặc trưng — từ log, text, hành vi...")

    def step_3_2_1_dimensionality(self):
        print("(KPDL) 3.2.1: Số chiều dữ liệu — curse of dimensionality")

    def step_3_2_2_dimensionality_reduction(self):
        print("(KPDL) 3.2.2: Giảm chiều — PCA, t-SNE, TruncatedSVD (dùng scikit-learn)")

    def step_3_2_3_practice_preprocessing(self):
        print("(KPDL) 3.2.3: Thực hành — Chuẩn hóa + giảm chiều với PySpark/scikit-learn")
        self.processed_data = "clean_features"

    # ───────────────────────────────────────
    # GIAI ĐOẠN 4: PHÂN LỚP
    # ───────────────────────────────────────

    def step_4_classification(self, algo: str = "knn"):
        print(f"(KPDL) 4.x: Phân lớp — sử dụng {algo.upper()}")
        # Trong thực tế: scikit-learn hoặc PyTorch
        if algo == "knn":
            self.model = "kNN model"
        elif algo == "tree":
            self.model = "Decision Tree"
        elif algo == "svm":
            self.model = "SVM"
        elif algo == "nn":
            self.model = "Neural Network (PyTorch)"
        elif algo == "linear":
            self.model = "Linear Regression"

    def step_4_8_evaluate(self):
        print("(KPDL) 4.8: Đánh giá mô hình — accuracy, precision, recall, F1, ROC-AUC")

    def step_4_9_practice_classification(self):
        print("(KPDL) 4.9: Thực hành — Train + đánh giá trên dữ liệu thực")

    # ───────────────────────────────────────
    # GIAI ĐOẠN 5: PHÂN CỤM
    # ───────────────────────────────────────

    def step_5_clustering(self, method: str = "kmeans"):
        print(f"(KPDL) 5.x: Phân cụm — {method.upper()}")
        if method == "kmeans":
            self.model = "k-Means clusters"

    def step_5_3_evaluate_clustering(self):
        print("(KPDL) 5.3: Đánh giá — Silhouette score, Elbow method")

    def step_5_4_practice_clustering(self):
        print("(KPDL) 5.4: Thực hành — Phân nhóm khách hàng / nội dung mạng xã hội")

    # ───────────────────────────────────────
    # GIAI ĐOẠN 6: LUẬT KẾT HỢP
    # ───────────────────────────────────────

    def step_6_association_rules(self, algo: str = "apriori"):
        print(f"(KPDL) 6.x: Luật kết hợp — {algo}")
        if algo == "apriori":
            self.model = "Apriori rules"
        elif algo == "fpgrowth":
            self.model = "FP-Growth patterns"

    def step_6_5_combined_classification(self):
        print("(KPDL) 6.5: Kết hợp luật + phân lớp — tăng độ giải thích mô hình")

    def step_6_6_practice_association(self):
        print("(KPDL) 6.6: Thực hành — Market basket analysis trên dữ liệu bán hàng")

    # ───────────────────────────────────────
    # GIAI ĐOẠN 7: ỨNG DỤNG THỰC TẾ
    # ───────────────────────────────────────

    def step_7_real_world_applications(self, domain: str):
        applications = {
            "text": "Khai phá văn bản — phân loại, trích xuất",
            "social": "Phân tích mạng xã hội — phát hiện ảo ảnh thành công, cộng đồng",
            "finance": "Dự báo tài chính — giá cổ phiếu, rủi ro",
            "demand": "Dự báo nhu cầu — tồn kho, marketing"
        }
        desc = applications.get(domain, "Ứng dụng chưa hỗ trợ")
        print(f"(KPDL) 7.x: {desc}")

    # ───────────────────────────────────────
    # RUN TOÀN BỘ PIPELINE (MẪU)
    # ───────────────────────────────────────

    def run_demo_pipeline(self, task: str = "social_analysis"):
        """Chạy demo pipeline cho 1 ứng dụng thực tế"""
        print("🚀 BẮT ĐẦU PIPELINE KPDL THỰC CHIẾN\n")

        # Giai đoạn 1
        self.step_1_1_introduction()
        self.step_1_5_applications()

        # Giai đoạn 2–3: Chuẩn bị & tiền xử lý
        self.step_2_1_collect_data()
        self.step_2_2_represent_raw()
        self.step_3_1_analyze_structure()
        self.step_3_2_extract_features()
        self.step_3_2_2_dimensionality_reduction()
        self.step_3_2_3_practice_preprocessing()

        # Giai đoạn 4–6: Mô hình (tùy task)
        if task == "social_analysis":
            self.step_5_clustering("kmeans")
            self.step_5_3_evaluate_clustering()
            self.step_5_4_practice_clustering()
        elif task == "fraud_detection":
            self.step_4_classification("svm")
            self.step_4_8_evaluate()
            self.step_4_9_practice_classification()
        elif task == "market_basket":
            self.step_6_association_rules("fpgrowth")
            self.step_6_6_practice_association()

        # Giai đoạn 7
        domain_map = {
            "social_analysis": "social",
            "fraud_detection": "finance",
            "market_basket": "demand"
        }
        self.step_7_real_world_applications(domain_map.get(task, "text"))

        print("\n✅ KẾT THÚC: Đã hoàn thành pipeline KPDL thực chiến!")


# ───────────────────────────────────────
# VÍ DỤ SỬ DỤNG
# ───────────────────────────────────────

if __name__ == "__main__":
    # Mô phỏng phân tích mạng xã hội (phù hợp với mối quan tâm của bạn)
    pipeline = KPDLPipeline(data_source="facebook_posts.csv")
    pipeline.run_demo_pipeline(task="social_analysis")