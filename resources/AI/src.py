from transformers import AutoTokenizer, AutoModelForCausalLM

# 1. Load LLM (file model + kiến trúc)
model = AutoModelForCausalLM.from_pretrained("meta-llama/Llama-3-8b")
tokenizer = AutoTokenizer.from_pretrained("meta-llama/Llama-3-8b")

# 2. Nhận prompt từ người dùng
prompt = "Viết một câu chào bằng tiếng Pháp."

# 3. Tiền xử lý
inputs = tokenizer(prompt, return_tensors="pt")

# 4. LLM xử lý (inference)
outputs = model.generate(**inputs, max_new_tokens=50)

# 5. Hậu xử lý
response = tokenizer.decode(outputs[0], skip_special_tokens=True)
print(response)