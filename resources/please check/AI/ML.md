> dự doán hành vi của mối quan hệ -> phải đặt điều kiện thủ công ->  tự ra luật cho mô hình(người A huấn luyện như này , người B huấn luyện khác)
> out : HS giỏi - nhưng dữ liệu lại không có thang đo -> đầu ra phụ thuộc vào nhiều thuộc tính -> tìm ra đại lượng đó = phân cụm


– Nên dùng mô hình nào?
– Dùng phương pháp nào?
– Triển khai ra sao để giải quyết vấn đề?” 
Giai đoạn 1 (bạn làm):
Hiểu bài toán: “Mình cần dự đoán gì? Dữ liệu có gì?”
Chọn kiểu hàm f : Dùng mạng neural? Cây quyết định? Hồi quy?
Quyết định cách học: Dùng tối ưu nào? Huấn luyện bao lâu?
→ Đây gọi là thiết kế mô hình (model design) — do con người, không do ML tự làm.


1. Làm sao mô hình hóa dữ liệu? → Generative Models
    Giai đoạn 2 (máy làm):
    Với hàm f bạn đã chọn, máy tìm tham số sao cho f(input)≈label .
    → Đây mới là “mô hình hoá” (theo nghĩa kỹ thuật).


    Mô hình hoá là tìm hàm f sao cho f(input)≈label .”
    “Kết quả mô hình hoá là một hàm đã được “chỉnh” (huấn luyện) xong.” 


    Mô hình thống kê truyền thống:
        Naive Bayes: giả định độc lập giữa các đặc trưng.
        Gaussian Mixture Models (GMM): mô hình hóa dữ liệu bằng tổ hợp các phân bố chuẩn.
        Hidden Markov Models (HMM): dùng cho chuỗi, với trạng thái ẩn sinh ra quan sát.
    Mô hình dựa trên đồ thị:
        Bayesian Networks (directed graphical models): biểu diễn quan hệ nhân quả.
        Markov Random Fields (undirected): biểu diễn tương quan cục bộ.
    Mô hình sinh sâu (Deep Generative Models):
        Variational Autoencoders (VAE): dùng suy luận xấp xỉ (variational inference) để học biểu diễn ẩn.
        Generative Adversarial Networks (GAN): hai mạng (generator & discriminator) đối kháng để sinh dữ liệu.
        Normalizing Flows: biến đổi phân bố đơn giản thành phức tạp qua ánh xạ khả nghịch.
        Diffusion Models: học quá trình đảo ngược nhiễu để sinh dữ liệu — hiện tại là SOTA trong hình ảnh/âm thanh.

    💡Mô hình hóa dữ liệu?
        Hiểu & sinh dữ liệu
        Generative models (VAE, GAN, Diffusion, GMM…)


2. Làm sao suy luận tham số? → Inference: Exact vs Approximate
    A. Exact Inference (suy luận chính xác)
        Chỉ khả thi khi mô hình đơn giản hoặc có cấu trúc đặc biệt.
        Ví dụ:
        Forward-Backward (trong HMM)
        Variable Elimination
        Belief Propagation (trên cây → chính xác; trên đồ thị có vòng → xấp xỉ)
    B. Approximate Inference (suy luận xấp xỉ)
        Khi exact inference NP-hard (đa số trường hợp thực tế), ta dùng:

        Sampling-based:
        Monte Carlo (MC): lấy mẫu ngẫu nhiên.
        Markov Chain Monte Carlo (MCMC): Metropolis-Hastings, Gibbs Sampling — sinh mẫu tiệm cận phân bố đích.
        Deterministic approximation:
        Variational Inference (VI): biến bài toán suy luận thành tối ưu — tìm phân bố q(z) gần nhất với p(z∣x) theo KL divergence.
        Ví dụ: VAE dùng VI.
            💡 So sánh: 

            MCMC: chính xác hơn về mặt lý thuyết (asymptotically exact) nhưng chậm, khó hội tụ.
            VI: nhanh, scalable, dễ kết hợp với deep learning — nhưng bias do ràng buộc họ phân bố q .
    💡 Suy luận tham số?
        Rút ra tri thức từ dữ liệu
        Exact (BP, VE) / Approx (VI, MCMC)


3. Làm sao ra quyết định dưới bất định? → Decision Theory & Reinforcement Learning
Khi có mô hình và suy luận, hành động như thế nào?

A. Decision Theory (Lý thuyết ra quyết định)
    Dựa trên utility theory: chọn hành động a tối đa kỳ vọng lợi ích:
    Gắn chặt với Bayesian decision theory: kết hợp mô hình xác suất và hàm mất mát/lợi ích.
B. Reinforcement Learning (RL)
    Mở rộng decision theory cho chuỗi hành động trong môi trường động.
    Mục tiêu: học policy π(a∣s) để tối đa tổng reward mong đợi.
    Phân loại:
        Model-based RL: học mô hình môi trường p(s  ′∣s,a) → dùng planning (e.g., Dyna, PETS).
        Model-free RL: học trực tiếp Q-value hoặc policy (e.g., DQN, PPO).
    Giao thoa với Bayesian RL: biểu diễn bất định về môi trường, rồi ra quyết định tối ưu dưới bất định (e.g., Thompson Sampling, Bayes-Adaptive RL).

    💡 Ra quyết định?
        Hành động tối ưu dưới bất định
        Decision theory + RL (Bayesian/Model-based nếu cần)




🧩 1️⃣ Hồi quy (Regression)

Mục tiêu: Dự đoán một giá trị số liên tục (continuous value).

Input: có thể là bất kỳ dạng đặc trưng số học (features).

Output: số thực (vd: thời gian hoàn thành, điểm số, giá tiền…).

Cách học: Từ các cặp (x, y), máy tìm ra một hàm gần đúng f(x) ≈ y.

Feedback: Sai số giữa dự đoán và giá trị thật (loss = |f(x) - y|).

🧠 → Dùng khi ta biết “sự khác nhau 1 chút trong input → khác nhau 1 chút trong output”.
(Ví dụ: chơi lâu hơn 1 phút → điểm tăng thêm một ít).

🧩 2️⃣ Phân loại (Classification)

Mục tiêu: Dự đoán loại / nhãn rời rạc (discrete label).

Input: các đặc trưng của đối tượng (người chơi, hành vi, ảnh…).

Output: thuộc nhóm nào (vd: gian lận / không gian lận).

Cách học: Học ranh giới giữa các nhóm dữ liệu khác nhau.

Feedback: “Đúng hay sai” → 0 hoặc 1 (loss = cross-entropy).

🧠 → Dùng khi output không phải số mà là “phân loại” (chọn 1 trong N nhóm).

🧩 3️⃣ Học tăng cường (Reinforcement Learning - RL)

Mục tiêu: Học cách ra quyết định tối ưu qua thời gian.

Input: trạng thái hiện tại của môi trường (state).

Output: hành động cần làm (action).

Feedback: Không có dữ liệu “đúng sẵn” như hồi quy hay phân loại — chỉ có phần thưởng (reward) sau khi hành động.

Cách học: Thử sai nhiều lần, điều chỉnh hành vi để tối đa hóa tổng thưởng về lâu dài.

🧠 → Dùng khi ta không có “đáp án” cụ thể mà phải học qua trải nghiệm.
(Ví dụ: AI chơi game học qua thắng/thua, không ai nói sẵn “nên bấm nút nào”).


Symbolic AI :Không “hiểu” ngữ nghĩa theo cách con người — mà dự đoán từ tiếp theo dựa trên xác suất và mẫu thống kê.LLMs
Statistical AI: 
Là ngôn ngữ để xây dựng ontology — tức là định nghĩa các khái niệm và quan hệ một cách chính xác, có cấu trúc, máy đọc được.
Dùng trong Symbolic AI (AI biểu tượng), không phải Statistical AI.
Mục tiêu: suy luận logic minh bạch, phát hiện mâu thuẫn, tích hợp tri thức có cấu trúc.
→ OWL làm việc với tri thức đã được chuẩn hóa, không xử lý văn bản tự nhiên thô như LLM.

Dùng LLM để trích xuất thông tin từ văn bản:
LLM đọc bài phỏng vấn cựu sinh viên: “Tôi học Python, làm dự án nhóm, thích giải quyết vấn đề…”
→ Trích ra: kỹ_năng = Python, thái_độ = hợp_tác, sở_thích = giải_quyết_vấn_đề
Dùng OWL để ánh xạ vào ontology:
Ánh xạ Python → thuộc Kỹ năng lập trình
hợp_tác → thuộc Kỹ năng mềm
Rồi suy luận: “Người này phù hợp với vai trò DevOps (vì DevOps cần kỹ năng X + Y)”
→ Đây gọi là Neuro-Symbolic AI: kết hợp mạng neural (LLM) + logic biểu tượng (OWL).

Nhưng lưu ý: OWL không “xử lý ngôn ngữ” — nó chỉ xử lý tri thức đã được trích xuất và chuẩn hóa.

ML -> DL -> Computer vision -> MLOPS
big data -> senematic web  -> llms -> NLP -> promt engineer
