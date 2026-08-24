"""يكتب سكريبت قصير لفيديو الستيك مان عبر Claude API"""
import os
import json
from anthropic import Anthropic

client = Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])

PROMPT = """اكتب سكريبت قصير (بين 30-45 ثانية كلام، حوالي 70-100 كلمة) لفيديو
شخصية اسمها "ستيك مان" - شخصية بسيطة كوميدية/تحفيزية (اختر نوع مناسب).

أرجع النتيجة كـ JSON فقط بدون أي شيء إضافي، بالشكل:
{
  "topic": "موضوع الفيديو بجملة",
  "script": "النص الكامل يلي رح يتحكى بالفيديو",
  "scene_notes": ["حركة 1 مقترحة للستيك مان", "حركة 2", "حركة 3"]
}
"""

def generate_script():
    message = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=800,
        messages=[{"role": "user", "content": PROMPT}]
    )
    text = message.content[0].text.strip()
    text = text.replace("```json", "").replace("```", "").strip()
    data = json.loads(text)

    os.makedirs("output", exist_ok=True)
    with open("output/script.json", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    print("تم توليد السكريبت:", data["topic"])
    return data

if __name__ == "__main__":
    generate_script()
