# Product Content AI

Generate complete social media marketing content and promotional banners from product images using Google Gemini AI.

## Setup Instructions

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure API Key**:
   Add your Gemini API key to the `.env` file:
   ```
   GEMINI_API_KEY=your_api_key_here
   ```

3. **Run the App**:
   ```bash
   streamlit run app.py
   ```

## Features
- **AI Image Analysis**: Uses Gemini 1.5 Flash to understand product details.
- **Content Generation**: Automatically generates titles, descriptions, features, SEO keywords, hashtags, and social media captions.
- **Self-Contained Banners**: Generates a beautiful HTML/CSS promotional banner with the product image embedded as Base64.
- **Export Options**: Download generated content as JSON or the banner as a standalone HTML file.

*Note: Gemini 1.5 Flash is free to use with generous limits (15 requests/min, 1M tokens/day).*
