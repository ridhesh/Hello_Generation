import streamlit as st
import json, os
from gemini_helper import analyze_product_image
from banner_generator import generate_banner

st.set_page_config(page_title="AI Product Content Generator", page_icon="🛍️", layout="wide")

# Custom CSS for Premium Look
st.markdown("""
    <style>
    .main {
        background: #0e1117;
        color: #ffffff;
    }
    .stButton>button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        padding: 10px 24px;
        border-radius: 8px;
        font-weight: 600;
        transition: all 0.3s ease;
    }
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(118, 75, 162, 0.4);
    }
    .sidebar .sidebar-content {
        background: #1a1c24;
    }
    h1, h2, h3 {
        color: #a29bfe;
    }
    </style>
    """, unsafe_allow_html=True)

st.title("🛍️ AI Product Content Generator")
st.caption("Upload a product image → Get complete marketing content instantly using Gemini AI")

uploaded_file = st.file_uploader("📸 Upload Product Image", type=["jpg", "jpeg", "png", "webp"])

if uploaded_file:
    os.makedirs("outputs", exist_ok=True)
    image_path = os.path.join("outputs", uploaded_file.name)
    
    with open(image_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    col1, col2 = st.columns([1, 2])
    with col1:
        st.image(image_path, caption="Your Product", width="stretch")

    with col2:
        if st.button("🚀 Generate Content", type="primary"):
            try:
                with st.spinner("Analyzing image with Gemini AI..."):
                    content = analyze_product_image(image_path)

                    # Save JSON
                    with open("outputs/content.json", "w") as f:
                        json.dump(content, f, indent=2)

                    st.success("✅ Content Generated!")

                st.subheader("📝 Product Title")
                st.info(content.get("product_title", "N/A"))

                st.subheader("📄 Description")
                st.write(content.get("product_description", "N/A"))

                st.subheader("⭐ Features")
                features = content.get("product_features", [])
                for feat in features:
                    st.markdown(f"- {feat}")

                st.subheader("🎯 Target Audience")
                st.write(content.get("target_audience", "N/A"))

                st.subheader("🔍 SEO Keywords")
                st.code(", ".join(content.get("seo_keywords", [])))

                st.subheader("🏷️ Hashtags")
                st.code(" ".join(content.get("hashtags", [])))

                st.subheader("📱 Social Media Caption")
                st.text_area("Caption", content.get("social_media_caption", ""), height=120)

                st.subheader("💰 Price Suggestion")
                st.success(content.get("price_suggestion", "N/A"))

                # Banner
                st.subheader("🎨 Promotional Banner")
                banner_html = generate_banner(content, image_path)
                with open("outputs/banner.html", "w") as f:
                    f.write(banner_html)
                st.components.v1.html(banner_html, height=450)

                col_dl1, col_dl2 = st.columns(2)
                with col_dl1:
                    st.download_button("⬇️ Download JSON", json.dumps(content, indent=2),
                                       file_name="product_content.json", mime="application/json")
                with col_dl2:
                    st.download_button("⬇️ Download Banner HTML", banner_html,
                                       file_name="banner.html", mime="text/html")
            
            except Exception as e:
                st.error(f"An error occurred: {str(e)}")
