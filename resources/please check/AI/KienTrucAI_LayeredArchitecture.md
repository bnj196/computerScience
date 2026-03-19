# 🧱 Tổng quan: Kiến trúc AI theo lớp (Layered Architecture)

## Layer 0: User / External World (Giao tiếp đầu cuối)
**Vai trò:** Nơi người dùng hoặc hệ thống bên ngoài tương tác.  
**Thành phần:**
- Web UI / Mobile App / CLI / API client  
- Thiết bị IoT, cảm biến, hệ thống ERP, CRM…  
**Dữ liệu vào:** Prompt, voice, image, file, form…  
**Dữ liệu ra:** Response, visualization, action trigger…

## Layer 1: Interface & Orchestration Layer (Lớp giao diện & điều phối)
**Vai trò:** Nhận request từ user, định tuyến, xác thực, điều phối luồng xử lý.  
**Thành phần:**
- Web server (Flask/FastAPI/Express…)  
- API Gateway  
- Auth & Rate-limiting middleware  
- Session & Context manager (lưu lịch sử chat, user state…)  
**Đặc điểm vận hành:**
- Stateless hoặc stateful (tuỳ vào ứng dụng)  
- Có thể cache request/response để tăng tốc  

## Layer 2: Prompt & Input Processing Layer
**Vai trò:** Tiền xử lý input thô → input “sạch” và có cấu trúc cho AI.  
**Thành phần:**
- Input parser (text → JSON, speech → text, image → embedding…)  
- Prompt engineering engine (template, few-shot, dynamic context injection)  
- Safety & moderation filter (NSFW, toxic content detection)  
- Context enrichment (tra cứu RAG, user profile, external DB…)  
**Vận hành:**
- Có thể gọi API bên ngoài (Google Vision, Whisper, v.v.)  
- Dữ liệu được chuẩn hóa trước khi vào AI core  

## Layer 3: AI Core / Inference Engine
**Vai trò:** Chạy mô hình AI để sinh output.  
**Thành phần:**
- LLM (Llama, Mistral, GPT…)  
- Vision model (CLIP, SAM…)  
- Multimodal model (LLaVA, GPT-4V…)  
- Fine-tuned/custom model (nếu có)  
**Kiến trúc triển khai:**
- Local: ONNX, GGUF, vLLM, Ollama…  
- Cloud: API (OpenAI, Anthropic…) hoặc self-hosted (TGI, vLLM…)  
- Hybrid: Một phần local (privacy), một phần cloud (power)  
- Streaming: Hỗ trợ sinh token theo thời gian thực (SSE, WebSockets)  

## Layer 4: Post-processing & Output Structuring
**Vai trò:** Biến output thô từ AI → output có ích cho user.  
**Thành phần:**
- JSON/schema enforcement (JSON mode, output parser)  
- Fact-checking / hallucination filter  
- Tone/style adapter (formal → casual…)  
- Multi-turn memory update (lưu vào vector DB hoặc session)  
- Action executor (nếu AI ra lệnh: “gửi email”, “tạo task”…)  
**Vận hành:**
- Có thể gọi tool/function (Function Calling, ReAct)  
- Có thể trigger workflow (Zapier-style)  

## Layer 5: Memory & Knowledge Layer (RAG / Vector DB)
**Vai trò:** Cung cấp kiến thức ngoài mô hình (real-time, private, cập nhật).  
**Thành phần:**
- Vector database (Chroma, Pinecone, Weaviate…)  
- Document loader & chunker  
- Embedding model (text-embedding-ada-002, bge…)  
- Metadata & retrieval filter (theo user, time, source…)  
**Vận hành:**
- Retrieval xảy ra trước hoặc trong quá trình inference (RAG)  
- Có thể kết hợp với fine-tuning (hybrid knowledge)  

## Layer 6: Observability & Feedback Loop
**Vai trò:** Theo dõi hiệu suất, lỗi, và cải tiến hệ thống.  
**Thành phần:**
- Logging (input/output, latency, error)  
- Tracing (end-to-end flow)  
- Evaluation pipeline (auto scoring, human feedback)  
- A/B testing framework  
- Model drift detection  
**Vận hành:**
- Dữ liệu feedback → retrain hoặc điều chỉnh prompt  
- Có thể đóng vòng (closed-loop learning)  

## Layer 7: Infrastructure & Deployment
**Vai trò:** Nền tảng chạy toàn bộ hệ thống.  
**Thành phần:**
- Container (Docker)  
- Orchestration (Kubernetes, Docker Compose)  
- GPU/TPU resource manager  
- CI/CD pipeline  
- Monitoring (Prometheus, Grafana)  
**Lưu ý:**
- Local dev (localhost:5000, :18181) → Production (cloud, scale-out)  

## 🧩 Các biến thể kiến trúc phổ biến
**Simple LLM App:**  
Layer 1 → 2 → 3 → 4 → user  

**RAG System:**  
Thêm Layer 5 trước Layer 3  

**Agent System:**  
Layer 3 có thể gọi lại Layer 2/4 nhiều lần (planning → act → observe)  

**Fine-tuned Pipeline:**  
Layer 3 dùng custom model thay vì LLM tổng quát  

**Multimodal App:**  
Layer 2 & 3 xử lý nhiều modal (text + image + audio)
