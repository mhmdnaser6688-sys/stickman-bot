"""ينسق كل خطوات النظام بالترتيب - نسخة مبسطة (بدون رفع تلقائي)
النظام بيجهزلك الفيديو + الوصف + الهاشتاغات جاهزين، وانت برفعهم بإيدك.
"""
import json
from src.generate_script import generate_script
from src.generate_audio import generate_audio
from src.generate_video import generate_video
from src.generate_caption import generate_caption

if __name__ == "__main__":
    print("== 1. توليد السكريبت ==")
    generate_script()

    print("== 2. توليد الصوت ==")
    generate_audio()

    print("== 3. توليد الفيديو ==")
    generate_video()

    print("== 4. توليد الوصف والهاشتاغات ==")
    cap = generate_caption()

    with open("output/ready_to_post.txt", "w", encoding="utf-8") as f:
        f.write("=== الوصف ===\n")
        f.write(cap["caption"] + "\n\n")
        f.write("=== الهاشتاغات ===\n")
        f.write(" ".join(cap["hashtags"]) + "\n")

    print("انتهى ✅ - الفيديو والوصف جاهزين بمجلد output/")
