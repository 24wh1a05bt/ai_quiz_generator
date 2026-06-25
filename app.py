import os
import streamlit as st
from pathlib import Path
from dotenv import load_dotenv

# ✅ Robustly load .env from the exact directory where app.py lives
dotenv_path = Path(__file__).parent / '.env'
if not dotenv_path.exists():
    st.warning("⚠️ `.env` file not found in the project root. Please create it.")
else:
    load_dotenv(dotenv_path)

# Optional: Debugging (remove after confirming it works)
# if not os.getenv("OPENROUTER_API_KEY"):
#     st.error("🔑 API key not loaded. Check .env format.")
from components.styles import get_custom_css

st.set_page_config(
    page_title="AI Quiz Generator 🎓",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown(get_custom_css(), unsafe_allow_html=True)

# Colorful Header
st.markdown("""
    <div style='text-align: center; padding: 40px;'>
        <h1 style='font-size: 3.5rem; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                   -webkit-background-clip: text; -webkit-text-fill-color: transparent; margin-bottom: 10px;'>
            🎓 AI Quiz Generator
        </h1>
        <p style='font-size: 1.3rem; color: #4a5568;'>
            Transform Your Presentations into Interactive Quizzes! ✨
        </p>
    </div>
""", unsafe_allow_html=True)

# Feature Cards
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown("""
        <div style='background: linear-gradient(135deg, #fa709a 0%, #fee140 100%); 
                    padding: 30px; border-radius: 20px; text-align: center; color: white;'>
            <div style='font-size: 3rem;'>📤</div>
            <h3 style='color: white;'>Upload</h3>
            <p style='color: white;'>Upload your PPTX presentation</p>
        </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
        <div style='background: linear-gradient(135deg, #30cfd0 0%, #330867 100%); 
                    padding: 30px; border-radius: 20px; text-align: center; color: white;'>
            <div style='font-size: 3rem;'>🤖</div>
            <h3 style='color: white;'>AI Generate</h3>
            <p style='color: white;'>AI creates smart questions</p>
        </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
        <div style='background: linear-gradient(135deg, #a8edea 0%, #fed6e3 100%); 
                    padding: 30px; border-radius: 20px; text-align: center; color: #2d3748;'>
            <div style='font-size: 3rem;'>📝</div>
            <h3 style='color: #2d3748;'>Take Quiz</h3>
            <p style='color: #2d3748;'>Answer interactive questions</p>
        </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown("""
        <div style='background: linear-gradient(135deg, #ff9a9e 0%, #fecfef 100%); 
                    padding: 30px; border-radius: 20px; text-align: center; color: #2d3748;'>
            <div style='font-size: 3rem;'>📊</div>
            <h3 style='color: #2d3748;'>Results</h3>
            <p style='color: #2d3748;'>Get instant feedback</p>
        </div>
    """, unsafe_allow_html=True)

st.markdown("<div style='height: 50px;'></div>", unsafe_allow_html=True)

# How It Works Section
st.markdown("""
    <div style='background: white; padding: 40px; border-radius: 20px; box-shadow: 0 10px 30px rgba(0,0,0,0.1);'>
        <h2 style='text-align: center; color: #5a67d8;'>🚀 How It Works</h2>
    </div>
""", unsafe_allow_html=True)

col1, col2, col3, col4 = st.columns(4)

steps = [
    ("1️⃣", "Upload PPTX", "Upload your PowerPoint presentation (max 50MB)"),
    ("2️⃣", "Configure", "Choose number of questions & difficulty level"),
    ("3️⃣", "Generate", "AI creates MCQs from your content"),
    ("4️⃣", "Quiz & Score", "Take the quiz and get instant results")
]

for i, (icon, title, desc) in enumerate(steps):
    with [col1, col2, col3, col4][i]:
        st.markdown(f"""
            <div style='text-align: center; padding: 20px;'>
                <div style='font-size: 2.5rem;'>{icon}</div>
                <h3 style='color: #667eea;'>{title}</h3>
                <p style='color: #718096;'>{desc}</p>
            </div>
        """, unsafe_allow_html=True)

st.markdown("<div style='height: 50px;'></div>", unsafe_allow_html=True)

# CTA Button
st.markdown("""
    <div style='text-align: center; padding: 40px; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                border-radius: 20px; color: white;'>
        <h2 style='color: white;'>Ready to Get Started?</h2>
        <p style='color: white; font-size: 1.1rem;'>Navigate to the Upload page to begin!</p>
    </div>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.markdown("""
        <div style='text-align: center; padding: 20px;'>
            <h2 style='color: #5a67d8;'>📚 Quick Stats</h2>
        </div>
    """, unsafe_allow_html=True)
    
    st.metric("Questions Range", "5 - 30")
    st.metric("Difficulty Levels", "3 (Simple/Medium/Complex)")
    st.metric("Max File Size", "50 MB")
    
    st.markdown("---")
    st.markdown("""
        <div style='background: linear-gradient(135deg, #fa709a 0%, #fee140 100%); 
                    padding: 15px; border-radius: 10px; color: white; text-align: center;'>
            <p style='margin: 0;'>✨ Powered by AI</p>
        </div>
    """, unsafe_allow_html=True)