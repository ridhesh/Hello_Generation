import google.generativeai as genai
import os, json, re
from PIL import Image
from dotenv import load_dotenv

load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

def analyze_product_image(image_path):
    model = genai.GenerativeModel("gemini-flash-lite-latest")
    image = Image.open(image_path)

    prompt = """
    You are a product marketing expert. Analyze this product image and return ONLY a valid JSON object with these keys:
    product_title, product_description, product_features (list of 5),
    seo_keywords (list of 6), hashtags (list of 8), social_media_caption,
    product_category, price_suggestion, target_audience.
    No markdown, no extra text. Only raw JSON.
    """

    response = model.generate_content([prompt, image])
    raw = response.text.strip()

    # Clean markdown code fences if present
    raw = re.sub(r"```json|```", "", raw).strip()

    return json.loads(raw)
