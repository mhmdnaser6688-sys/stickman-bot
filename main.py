"""ينسق كل خطوات النظام بالترتيب - نسخة بدون API
النظام بيقرأ input.txt (يلي تحطه إنت يدوياً) ويجهز الفيديو + الوصف جاهزين.
"""
import json
from src.read_input import parse_input
from src.generate_audio import generate_audio
from src.generate_video import generate_video

if __name__ == "__main__":
    print("== 1. قراءة input.txt ==")
    script_text, caption_text, hashtags = parse_input()

    print("== 2. توليد الصوت ==")
    generate_audio()

    print("== 3. توليد الفيديو ==")
    generate_video()

    with open("output/ready_to_post.txt", "w", encoding="utf-8") as f:
        f.write("=== الوصف ===\n")
        f.write(caption_text + "\n\n")
        f.write("=== الهاشتاغات ===\n")
        f.write(" ".join(hashtags) + "\n")

    print("انتهى ✅ - الفيديو والوصف جاهزين بمجلد output/")
