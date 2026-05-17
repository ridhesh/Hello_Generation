import base64
import os

def generate_banner(content: dict, image_path: str) -> str:
    # Read and encode image to base64
    with open(image_path, "rb") as img_file:
        img_base64 = base64.b64encode(img_file.read()).decode('utf-8')
    
    # Determine image mime type
    ext = os.path.splitext(image_path)[1].lower()
    mime_type = "image/png" if ext == ".png" else "image/jpeg"
    img_data_uri = f"data:{mime_type};base64,{img_base64}"

    title = content.get("product_title", "Amazing Product")
    description = content.get("product_description", "")[:120] + "..."
    features = content.get("product_features", [])[:3]
    price = content.get("price_suggestion", "Best Price!")
    hashtags = " ".join(content.get("hashtags", [])[:4])

    features_html = "".join([f"<li>✅ {f}</li>" for f in features])

    html = f"""
<!DOCTYPE html>
<html>
<head>
  <meta charset="UTF-8">
  <style>
    body {{ margin: 0; font-family: 'Segoe UI', sans-serif; background: #f0f4f8; }}
    .banner {{
      width: 800px; height: 420px;
      background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
      display: flex; align-items: center; justify-content: space-between;
      padding: 40px; box-sizing: border-box; border-radius: 16px;
      box-shadow: 0 20px 60px rgba(0,0,0,0.3); color: white;
    }}
    .left {{ width: 55%; }}
    .right {{
      width: 38%; background: white; border-radius: 12px;
      overflow: hidden; display: flex; align-items: center;
      justify-content: center; height: 300px;
    }}
    .right img {{ max-width: 90%; max-height: 90%; object-fit: contain; }}
    h1 {{ font-size: 26px; margin: 0 0 10px; font-weight: 800; line-height: 1.2; }}
    p {{ font-size: 13px; opacity: 0.9; margin: 0 0 12px; line-height: 1.5; }}
    ul {{ padding: 0; list-style: none; margin: 0 0 14px; font-size: 13px; }}
    li {{ margin-bottom: 4px; }}
    .price {{
      background: #FFD700; color: #333; padding: 8px 18px;
      border-radius: 20px; font-weight: 800; font-size: 16px;
      display: inline-block; margin-bottom: 12px;
    }}
    .tags {{ font-size: 11px; opacity: 0.7; }}
  </style>
</head>
<body>
  <div class="banner">
    <div class="left">
      <h1>{title}</h1>
      <p>{description}</p>
      <ul>{features_html}</ul>
      <div class="price">💰 {price}</div>
      <div class="tags">{hashtags}</div>
    </div>
    <div class="right">
      <img src="{img_data_uri}" alt="product">
    </div>
  </div>
</body>
</html>
"""
    return html
