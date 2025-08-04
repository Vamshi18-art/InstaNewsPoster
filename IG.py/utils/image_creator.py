from PIL import Image, ImageDraw, ImageFont
import os
import random
import textwrap

def generate_image_dynamic(text, filename):
    img = Image.new('RGB', (1080, 1080), color=random.choice([(20, 20, 80), (10, 10, 10), (50, 0, 70)]))
    draw = ImageDraw.Draw(img)

    try:
        font = ImageFont.truetype("arial.ttf", 55)
        small_font = ImageFont.truetype("arial.ttf", 30)
    except:
        font = ImageFont.load_default()
        small_font = ImageFont.load_default()

    draw.rectangle([(0, 800), (1080, 1080)], fill=(40, 40, 40))

    wrapped = textwrap.fill(text[:250], width=25)
    draw.multiline_text((50, 150), wrapped, fill=(255, 255, 255), font=font, align="left")

    draw.text((50, 850), "🔔 Follow us for daily insights!", fill=(180, 180, 180), font=small_font)
    draw.text((50, 950), "@Krish", fill=(140, 140, 140), font=small_font)

    os.makedirs('posts', exist_ok=True)
    file_path = os.path.join('posts', filename)
    img.save(file_path)
    return file_path
