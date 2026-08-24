"""يقرأ ملف input.txt (السكريبت + الوصف + الهاشتاغات) ويجهزهم كملفات JSON
بدون أي استخدام لـ API - النص مكتوب يدوياً من المستخدم.
"""
import json
import os


def parse_input():
    with open("input.txt", encoding="utf-8") as f:
        content = f.read()

    sections = {"SCRIPT": "", "CAPTION": "", "HASHTAGS": ""}
    current = None
    for line in content.splitlines():
        stripped = line.strip()
        if stripped.upper() in ("SCRIPT:", "CAPTION:", "HASHTAGS:"):
            current = stripped.upper().replace(":", "")
            continue
        if current:
            sections[current] += line + "\n"

    script_text = sections["SCRIPT"].strip()
    caption_text = sections["CAPTION"].strip()
    hashtags = sections["HASHTAGS"].strip().split()

    os.makedirs("output", exist_ok=True)

    with open("output/script.json", "w", encoding="utf-8") as f:
        json.dump({"topic": "فيديو ستيك مان", "script": script_text}, f, ensure_ascii=False, indent=2)

    with open("output/caption.json", "w", encoding="utf-8") as f:
        json.dump({"caption": caption_text, "hashtags": hashtags}, f, ensure_ascii=False, indent=2)

    print("تم قراءة input.txt بنجاح")
    return script_text, caption_text, hashtags


if __name__ == "__main__":
    parse_input()
