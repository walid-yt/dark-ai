from flask import Flask, request, jsonify, send_file
from google import genai
from google.genai import types

app = Flask(__name__)

# ضع مفتاح API هنا
API_KEY = "AIzaSyDUoWlO1dRMvR_QaKi6S4YIplc2wkjPAcs"

# إنشاء العميل مع مفتاح API
client = genai.Client(api_key=API_KEY)

@app.route('/')
def home():
    return send_file('index.html')

@app.route('/api/generate', methods=['POST'])
def generate():
    data = request.json
    prompt = data.get('prompt', '')

    try:
        # إرسال الطلب إلى نموذج Gemini
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt,
            config=types.GenerateContentConfig()
        )

        text = response.text

        # تعديل النصوص حسب موقعك
        text = text.replace("جوجل", "دارك AI")
        text = text.replace("Google", "دارك AI")
        text = text.replace("نموذج لغوي كبير", "مساعد ذكي")

        return jsonify({"text": text})

    except Exception as e:
        print("Error:", e)
        return jsonify({"text": "⚠️ حدث خطأ: " + str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True)
