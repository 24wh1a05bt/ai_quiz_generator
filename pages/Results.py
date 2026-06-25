import streamlit as st
from components.styles import get_custom_css
from utils.scoring import calculate_score

st.set_page_config(
    page_title="Results 📊",
    page_icon="📊",
    layout="wide"
)

st.markdown(get_custom_css(), unsafe_allow_html=True)

st.markdown("""
    <div style='text-align: center; padding: 30px;'>
        <h1 style='background: linear-gradient(135deg, #ff9a9e 0%, #fecfef 100%); 
                   -webkit-background-clip: text; -webkit-text-fill-color: transparent;'>
            📊 Quiz Results
        </h1>
    </div>
""", unsafe_allow_html=True)

questions = st.session_state.get("quiz_questions", [])
user_answers = st.session_state.get("user_answers", [])

if not questions:
    st.warning("⚠️ No results available.")
    if st.button("📝 Take a Quiz"):
        st.switch_page("pages/Take_Quiz.py")
    st.stop()

results = calculate_score(questions, user_answers)

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown(f"""
        <div style='background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                    padding: 30px; border-radius: 20px; text-align: center; color: white;'>
            <h3 style='color: white; margin: 0;'>Score</h3>
            <p style='font-size: 2.5rem; margin: 10px 0;'>{results['correct_count']}/{results['total']}</p>
        </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
        <div style='background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%); 
                    padding: 30px; border-radius: 20px; text-align: center; color: white;'>
            <h3 style='color: white; margin: 0;'>Percentage</h3>
            <p style='font-size: 2.5rem; margin: 10px 0;'>{results['percentage']}%</p>
        </div>
    """, unsafe_allow_html=True)

with col3:
    color = "#48bb78" if results['correct_count'] > results['incorrect_count'] else "#f56565"
    st.markdown(f"""
        <div style='background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%); 
                    padding: 30px; border-radius: 20px; text-align: center; color: white;'>
            <h3 style='color: white; margin: 0;'>Correct</h3>
            <p style='font-size: 2.5rem; margin: 10px 0;'>{results['correct_count']}</p>
        </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown(f"""
        <div style='background: linear-gradient(135deg, #fa709a 0%, #fee140 100%); 
                    padding: 30px; border-radius: 20px; text-align: center; color: white;'>
            <h3 style='color: white; margin: 0;'>Incorrect</h3>
            <p style='font-size: 2.5rem; margin: 10px 0;'>{results['incorrect_count']}</p>
        </div>
    """, unsafe_allow_html=True)

st.markdown("<div style='height: 30px;'></div>", unsafe_allow_html=True)

if results['percentage'] >= 70:
    st.balloons()
    st.success(f"🎉 Congratulations! You scored {results['percentage']}%!")
elif results['percentage'] >= 50:
    st.info("👍 Good effort! Keep practicing!")
else:
    st.warning("📚 Don't give up! Review and try again!")

st.markdown("---")
st.subheader("📋 Detailed Feedback")

for i, fb in enumerate(results['feedback'], 1):
    status = "✅" if fb['is_correct'] else "❌"
    status_color = "#48bb78" if fb['is_correct'] else "#f56565"
    
    with st.expander(f"{status} Question {i}", expanded=not fb['is_correct']):
        st.markdown(f"**Question:** {fb['question']}")
        st.markdown(f"**Your Answer:** `{fb['user_answer']}`")
        
        if not fb['is_correct']:
            st.markdown(f"**Correct Answer:** `{fb['correct_answer']}`")
        
        st.markdown(f"""
            <div class='explanation-box'>
                <strong>💡 Explanation:</strong><br>
                {fb['explanation']}
            </div>
        """, unsafe_allow_html=True)

st.markdown("---")

col1, col2, col3 = st.columns(3)

with col1:
    if st.button("🔄 Generate New Quiz", type="primary", use_container_width=True):
        for key in ["quiz_questions", "user_answers", "current_question_index", "quiz_submitted"]:
            st.session_state.pop(key, None)
        st.switch_page("pages/Quiz_Configuration.py")

with col2:
    if st.button("📤 New Presentation", use_container_width=True):
        for key in list(st.session_state.keys()):
            if key not in ["current_page"]:
                del st.session_state[key]
        st.switch_page("pages/Upload_Presentation.py")

with col3:
    if st.button("🏠 Home", use_container_width=True):
        st.switch_page("app.py")

with st.sidebar:
    performance = "Excellent! 🌟" if results['percentage'] >= 90 else \
                 "Great Job! 👏" if results['percentage'] >= 70 else \
                 "Good! 👍" if results['percentage'] >= 50 else "Keep Learning! 📚"
    
    st.markdown(f"""
        <div style='background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                    padding: 20px; border-radius: 15px; color: white; text-align: center;'>
            <h3 style='color: white; margin: 0;'>Performance</h3>
            <p style='font-size: 1.5rem; margin: 10px 0;'>{performance}</p>
        </div>
    """, unsafe_allow_html=True)