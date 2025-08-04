import os
import random
from dotenv import load_dotenv
from instagrapi import Client
from utils.image_creator import generate_image_dynamic
from utils.news_fetcher import get_fresh_news
import openai

load_dotenv()

USERNAME = ""
PASSWORD = ""
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

openai.api_key = OPENAI_API_KEY

cl = Client()
cl.login(USERNAME, PASSWORD)

def rewrite_headline(original):
    response = openai.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": f"Rewrite this news title to make it engaging for youth on Instagram:\n\n{original}"}],
        max_tokens=40,
        temperature=0.7
    )
    return response.choices[0].message.content.strip()

if __name__ == "__main__":
    news_items = get_fresh_news()

    for idx, news in enumerate(news_items):
        rewritten = rewrite_headline(news['title'])
        caption = f"{rewritten}\nRead more: #News #India #Youth"

        filename = f"post_{idx + 1}.png"
        img_path = generate_image_dynamic(rewritten, filename)

        print(f"Posting to Instagram: {caption}")
        cl.photo_upload(img_path, caption)

    print("✅ All posts uploaded successfully!")
