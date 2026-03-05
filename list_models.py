import google.generativeai as genai
import config

genai.configure(api_key=config.GEMINI_API_KEY)

print("Available Models:")
print("-" * 60)
for model in genai.list_models():
    print(f"\n模型名稱: {model.name}")
    print(f"版本: {model.version}")
    print(f"支援的方法: {model.supported_generation_methods}")
    if "generateContent" in model.supported_generation_methods:
        print("✅ 支援 generateContent")
    else:
        print("❌ 不支援 generateContent")
