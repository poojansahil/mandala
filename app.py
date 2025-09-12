import streamlit as st
import openai
import requests
from PIL import Image
import io
import base64

# Page config for dark theme
st.set_page_config(
    page_title="Shiv Nadar School — Personal Mandala Generator",  # [NEW] branded title
    layout="centered",
    initial_sidebar_state="collapsed"
)

# Custom CSS for dark theme and modern design
st.markdown("""
<style>
    .stApp {
        background: linear-gradient(135deg, #1e1e1e 0%, #2d2d2d 100%);
    }
    .main-header {
        text-align: center;
        color: #ffffff;
        font-size: 3rem;
        font-weight: 300;
        margin-bottom: 0.5rem;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.5);
    }
    .sub-header {
        text-align: center;
        color: #b0b0b0;
        font-size: 1.2rem;
        margin-bottom: 2rem;
        font-weight: 300;
    }
    .explain-box {
        background: #1f1f1f;
        border: 1px solid #3a3a3a;
        border-radius: 12px;
        padding: 1rem 1.2rem;
        color: #e8e8e8;
        box-shadow: 0 8px 24px rgba(0,0,0,0.25);
    }
    .affirm-box {
        background: linear-gradient(135deg, #2a2a2a, #252525);
        border: 1px solid #444;
        border-radius: 12px;
        padding: 1rem 1.2rem;
        color: #f5f5f5;
        font-size: 1.05rem;
        font-weight: 400;
        text-align: center;
        margin-top: 0.75rem;
    }
</style>
""", unsafe_allow_html=True)

def create_mandala_prompt(word1, word2, word3):
    """Create a detailed prompt for DALL-E to generate a personalized mandala"""
    prompt = f"""Create a beautiful, intricate mandala design in black and white. The mandala should be inspired by and incorporate symbolic elements representing these three concepts: {word1}, {word2}, and {word3}.

The design should be:
- Perfectly circular and symmetrical
- Highly detailed with intricate patterns
- Black ink on white background
- Include geometric patterns, flowing lines, and symbolic elements
- Incorporate motifs that represent the essence of {word1} (such as relevant symbols, patterns, or abstract representations)
- Weave in elements that capture the spirit of {word2}
- Include design elements that reflect the energy of {word3}
- Professional mandala art style
- Suitable for meditation and coloring
- High contrast black and white only
- Clean, crisp lines

Include a subtle, tasteful nod to the Shiv Nadar School community spirit without using any text."""
    return prompt

def generate_mandala(prompt):
    """Generate mandala using OpenAI DALL-E API"""
    try:
        api_key = st.secrets["OPENAI_API_KEY"]
        client = openai.OpenAI(api_key=api_key)

        response = client.images.generate(
            model="dall-e-3",
            prompt=prompt,
            size="1024x1024",
            quality="standard",
            n=1,
        )

        image_url = response.data[0].url
        return image_url

    except KeyError:
        st.error("🚨 OpenAI API key not found in secrets. Please contact the administrator.")
        return None
    except Exception as e:
        st.error(f"Error generating mandala: {str(e)}")
        return None

def download_image(image_url, filename):
    """Download image from URL and return as bytes"""
    try:
        response = requests.get(image_url)
        return response.content
    except Exception as e:
        st.error(f"Error downloading image: {str(e)}")
        return None

# [NEW] Friendly explanation builder (no external API needed)
def build_explanation(w1, w2, w3):
    return (
        f"This mandala interprets your three words as guiding motifs. "
        f"‘{w1}’ shapes the core geometry and repeating rhythm. "
        f"‘{w2}’ informs the flow of lines and the sense of balance between layers. "
        f"‘{w3}’ appears in the bolder accents and radiating patterns, representing forward movement. "
        f"Together, these elements create a unified visual that reflects your presence in the Shiv Nadar School admin community."
    )

# [NEW] Gentle affirmation generator (templated, deterministic)
def build_affirmation(w1, w2, w3):
    return (
        f"May your {w1.lower()} guide your choices, your {w2.lower()} steady your teams, "
        f"and your {w3.lower()} open pathways for growth. You are enough. You are valued. You are making a difference."
    )

def main():
    # Header (branded)
    st.markdown('<h1 class="main-header">Shiv Nadar School — Personal Mandala Generator</h1>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">Starting activity for the Shiv Nadar School Admin Team session</p>', unsafe_allow_html=True)

    # Word inputs
    st.markdown("### ✨ Tell us about yourself")
    st.markdown("Enter three words that best describe your personality, interests, or essence:")

    col1, col2, col3 = st.columns(3)

    with col1:
        word1 = st.text_input("First word:", placeholder="e.g., Creative", key="word1")
    with col2:
        word2 = st.text_input("Second word:", placeholder="e.g., Peaceful", key="word2")
    with col3:
        word3 = st.text_input("Third word:", placeholder="e.g., Adventurous", key="word3")

    # Generate button
    if st.button("🎨 Generate My Mandala", key="generate", use_container_width=True):
        if word1 and word2 and word3:
            with st.spinner("Creating your personal mandala... ✨"):
                prompt = create_mandala_prompt(word1, word2, word3)
                image_url = generate_mandala(prompt)

                if image_url:
                    # Display the mandala
                    st.markdown("### 🌟 Your Personal Mandala")
                    st.markdown(f"*Inspired by: {word1}, {word2}, {word3}*")

                    st.session_state['mandala_url'] = image_url
                    st.session_state['words'] = f"{word1}_{word2}_{word3}"

                    # [FIX] Deprecation: use_container_width instead of use_column_width
                    st.image(image_url, use_container_width=True)

                    # Download button
                    image_data = download_image(image_url, f"mandala_{word1}_{word2}_{word3}.png")
                    if image_data:
                        st.download_button(
                            label="💾 Download Your Mandala",
                            data=image_data,
                            file_name=f"personal_mandala_{word1}_{word2}_{word3}.png",
                            mime="image/png",
                            use_container_width=True
                        )

                    # [NEW] Explanation + Affirmation blocks
                    st.markdown("#### Why this mandala?")
                    st.markdown(f"""
<div class="explain-box">
{build_explanation(word1, word2, word3)}
</div>
""", unsafe_allow_html=True)

                    st.markdown("#### A kind affirmation")
                    st.markdown(f"""
<div class="affirm-box">
{build_affirmation(word1, word2, word3)}
</div>
""", unsafe_allow_html=True)

                    st.success("✅ Mandala generated successfully!")
        else:
            st.warning("Please enter all three words to generate your mandala.")

    # Footer
    st.markdown("---")
    st.markdown(
        "<p style='text-align: center; color: #666; font-size: 0.9rem;'>"
        "Each mandala is uniquely created for you using AI ✨"
        "</p>",
        unsafe_allow_html=True
    )

if __name__ == "__main__":
    main()
