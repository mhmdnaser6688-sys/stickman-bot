"""يرسم فيديو ستيك مان بسيط (رسم برمجي) ويزامنه مع الصوت والنص"""
import json
import math
from PIL import Image, ImageDraw, ImageFont
from moviepy.editor import ImageSequenceClip, AudioFileClip

W, H = 720, 1280
FPS = 12
BG_COLOR = (20, 20, 30)
STICK_COLOR = (255, 255, 255)


def draw_stickman(t, frame_idx):
    img = Image.new("RGB", (W, H), BG_COLOR)
    draw = ImageDraw.Draw(img)

    cx, cy = W // 2, H // 2 - 100
    bounce = math.sin(frame_idx / 3) * 8
    wave = math.sin(frame_idx / 2) * 25

    head_r = 40
    body_len = 120
    leg_len = 90
    arm_len = 80

    head_center = (cx, cy - body_len - head_r + bounce)
    neck = (cx, cy - body_len + bounce)
    hip = (cx, cy + bounce)

    draw.ellipse(
        [head_center[0] - head_r, head_center[1] - head_r,
         head_center[0] + head_r, head_center[1] + head_r],
        outline=STICK_COLOR, width=6
    )
    draw.line([neck, hip], fill=STICK_COLOR, width=6)
    draw.line([hip, (hip[0] - 40, hip[1] + leg_len)], fill=STICK_COLOR, width=6)
    draw.line([hip, (hip[0] + 40, hip[1] + leg_len)], fill=STICK_COLOR, width=6)
    draw.line([neck, (neck[0] - arm_len, neck[1] + 40)], fill=STICK_COLOR, width=6)
    draw.line([neck, (neck[0] + arm_len * 0.8, neck[1] - wave)], fill=STICK_COLOR, width=6)

    return img


def add_caption(img, text):
    draw = ImageDraw.Draw(img)
    try:
        font = ImageFont.truetype(
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 34
        )
    except Exception:
        font = ImageFont.load_default()

    words = text.split()
    lines, line = [], ""
    for w in words:
        test = (line + " " + w).strip()
        if len(test) > 28:
            lines.append(line)
            line = w
        else:
            line = test
    lines.append(line)

    y = H - 220
    for l in lines[:4]:
        bbox = draw.textbbox((0, 0), l, font=font)
        tw = bbox[2] - bbox[0]
        draw.text(((W - tw) / 2, y), l, fill=(255, 220, 0), font=font)
        y += 45
    return img


def generate_video():
    with open("output/script.json", encoding="utf-8") as f:
        data = json.load(f)

    audio = AudioFileClip("output/audio.mp3")
    duration = audio.duration
    n_frames = int(duration * FPS)

    import os
    os.makedirs("output/frames", exist_ok=True)
    paths = []
    for i in range(n_frames):
        t = i / FPS
        img = draw_stickman(t, i)
        img = add_caption(img, data["script"])
        p = f"output/frames/f_{i:04d}.png"
        img.convert("RGB").save(p)
        paths.append(p)

    clip = ImageSequenceClip(paths, fps=FPS).set_audio(audio)
    clip.write_videofile("output/video.mp4", codec="libx264", audio_codec="aac")
    print("تم توليد الفيديو: output/video.mp4")


if __name__ == "__main__":
    generate_video()
