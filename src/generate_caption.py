"""يكتب وصف + هاشتاغات مناسبة لكل منصة عبر Claude API"""
import os
import json
from anthropic import Anthropic

client = Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])


def generate_caption():
    with open("output/script.json", encoding="utf-8") as f:
        data = json.load(f)

    prompt = f"""بناء على هالسكريبت لفيديو ستيك مان:
"{data['script']}"

اكتب وصف قصير جذاب + 6 هاشتاغات مناسبة (خليط عربي وانجليزي).
أرجع JSON فقط بالشكل:
{{
  "caption": "...",
  "hashtags": ["#...", "#..."]
}}
"""
    message = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=400,
        messages=[{"role": "user", "content": prompt}]
    )
    text = message.content[0].text.strip().replace("```json", "").replace("```", "")
    result = json.loads(text)

    with open("output/caption.json", "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2)

    print("تم توليد الوصف والهاشتاغات")
    return result


if __name__ == "__main__":
    generate_caption()
