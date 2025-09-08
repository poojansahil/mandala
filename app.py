import streamlit as st
import openai
import requests
from PIL import Image
import io
import base64

# Page config for dark theme
st.set_page_config(
    page_title="Personal Mandala Generator",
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
    
    .word-input {
        background-color: #3d3d3d;
        border: 2px solid #555555;
        border-radius: 10px;
        color: white;
        padding: 0.75rem;
        font-size: 1.1rem;
    }
    
    .generate-btn {
        background: linear-gradient(45deg, #6b73ff, #9b59b6);
        color: white;
        border: none;
        padding: 0.75rem 2rem;
        border-radius: 25px;
        font-size: 1.1rem;
        font-weight: 500;
        cursor: pointer;
        transition: all 0.3s ease;
        width: 100%;
        margin: 1rem 0;
    }
    
    .mandala-container {
        display: flex;
        justify-content: center;
        margin: 2rem 0;
        padding: 1rem;
        background-color: #2a2a2a;
        border-radius: 15px;
        box-shadow: 0 8px 32px rgba(0,0,0,0.3);
    }
    
    .download-btn {
        background: linear-gradient(45deg, #4CAF50, #45a049);
        color: white;
        border: none;
        padding: 0.75rem 2rem;
        border-radius: 25px;
        font-size: 1rem;
        font-weight: 500;
        cursor: pointer;
        width: 100%;
        margin: 1rem 0;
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
- Clean, crisp lines"""
    
    return prompt

def generate_mandala(prompt):
    """Generate mandala using OpenAI DALL-E API"""
    try:
        # Get API key from Streamlit secrets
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

def main():
    # Header
    st.markdown('<h1 class="main-header">Personal Mandala Generator</h1>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">Enter three words that describe you, and receive a unique mandala designed just for you</p>', unsafe_allow_html=True)
    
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
                # Create the prompt
                prompt = create_mandala_prompt(word1, word2, word3)
                
                # Generate the mandala
                image_url = generate_mandala(prompt)
                
                if image_url:
                    # Display the mandala
                    st.markdown("### 🌟 Your Personal Mandala")
                    st.markdown(f"*Inspired by: {word1}, {word2}, {word3}*")
                    
                    # Store image URL in session state
                    st.session_state['mandala_url'] = image_url
                    st.session_state['words'] = f"{word1}_{word2}_{word3}"
                    
                    # Display image
                    st.image(image_url, use_column_width=True)
                    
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