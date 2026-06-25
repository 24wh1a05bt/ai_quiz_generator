import streamlit as st
from components.styles import get_custom_css
from utils.quiz_generator import generate_quiz

st.set_page_config(
    page_title="Configure – QuizAI",
    page_icon="⚙️",
    layout="wide"
)
st.markdown(get_custom_css(), unsafe_allow_html=True)

# ── Guard ─────────────────────────────────────────────────────────────────────
slides_data = st.session_state.get("slides_data", [])
if not slides_data:
    st.warning("⚠️ No presentation uploaded yet.")
    if st.button("📤 Go to Upload"):
        st.switch_page("pages/Upload_Presentation.py")
    st.stop()

# ── Header ────────────────────────────────────────────────────────────────────
st.markdown("""
    <div style='padding:36px 0 20px;'>
        <p style='font-size:0.75rem; font-weight:700; color:#9CA3AF;
                  letter-spacing:0.1em; text-transform:uppercase; margin-bottom:6px;'>
            STEP 2 OF 4
        </p>
        <h1 style='font-size:2rem; font-weight:800; margin-bottom:6px;'>
            Configure your quiz
        </h1>
        <p style='color:#6B7280; font-size:0.95rem; margin:0;'>
            Choose how many questions, the difficulty, and optional extras.
        </p>
    </div>
""", unsafe_allow_html=True)
st.markdown("<hr style='border-color:#E8EEFF; margin-bottom:28px;'>", unsafe_allow_html=True)

full_content = "\n\n".join(
    [f"[Slide {s['slide_number']}: {s['title']}]\n{s['content']}" for s in slides_data]
)
st.session_state.ppt_content = full_content

left, right = st.columns([2, 1], gap="large")

with left:
    # ── Core settings ─────────────────────────────────────────────────────────
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.markdown("### 🎯 Quiz settings")

    num_questions = st.slider(
        "Number of questions",
        min_value=5, max_value=30, value=10, step=1,
        help="5–30 questions"
    )

    difficulty = st.selectbox(
        "Difficulty level",
        ["Simple", "Medium", "Complex"],
        index=1,
        help="Simple = recall facts · Medium = understand concepts · Complex = apply and analyse"
    )

    diff_info = {
        "Simple":  ("🟢", "#22C55E", "Recall-based. Straight facts and definitions."),
        "Medium":  ("🟡", "#F59E0B", "Concept understanding. Comparisons and summaries."),
        "Complex": ("🔴", "#EF4444", "Reasoning and application. Analysis and synthesis."),
    }
    icon, color, desc = diff_info[difficulty]
    st.markdown(f"""
        <div style='background:#F8F9FF; border-radius:10px; padding:14px 18px;
                    border-left:4px solid {color}; margin-top:8px; font-size:0.9rem;'>
            {icon} <strong>{difficulty}:</strong> {desc}
        </div>
    """, unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

    # ── Extra options ─────────────────────────────────────────────────────────
    st.markdown("<div class='card' style='margin-top:4px;'>", unsafe_allow_html=True)
    st.markdown("### ✨ Extra options")

    col_a, col_b = st.columns(2)
    with col_a:
        shuffle_options = st.toggle(
            "🔀 Shuffle answer options",
            value=True,
            help="Randomise the A/B/C/D order for each question."
        )
    with col_b:
        timed_mode = st.toggle(
            "⏱️ Timed mode",
            value=False,
            help="Add a countdown timer per question."
        )

    if timed_mode:
        time_per_q = st.slider(
            "Seconds per question",
            min_value=15, max_value=120, value=30, step=5
        )
        st.session_state.time_per_question = time_per_q
    else:
        st.session_state.time_per_question = None

    st.session_state.shuffle_options = shuffle_options
    st.markdown("</div>", unsafe_allow_html=True)

    # ── Generate button ───────────────────────────────────────────────────────
    st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)
    c1, c2 = st.columns([1, 1])
    with c1:
        if st.button("← Back to Upload", use_container_width=True):
            st.switch_page("pages/Upload_Presentation.py")
    with c2:
        if st.button("🚀 Generate Quiz", type="primary", use_container_width=True):
            with st.spinner("Reading your slides and writing questions…"):
                try:
                    questions = generate_quiz(full_content, num_questions, difficulty)
                    st.session_state.quiz_questions = questions
                    st.session_state.current_question_index = 0
                    st.session_state.user_answers = [None] * len(questions)
                    st.session_state.quiz_submitted = False
                    st.session_state.quiz_difficulty = difficulty
                    st.session_state.quiz_num_questions = num_questions
                    st.success(f"✅ {len(questions)} questions generated!")
                    st.switch_page("pages/Take_Quiz.py")
                except Exception as e:
                    st.error(f"Generation failed: {str(e)}")

with right:
    # ── Presentation summary ──────────────────────────────────────────────────
    st.markdown("""
        <div class='card'>
            <h4 style='font-weight:700; margin-bottom:16px;'>📂 Loaded presentation</h4>
    """, unsafe_allow_html=True)
    st.metric("Slides", len(slides_data))
    st.metric("Characters", f"{len(full_content):,}")
    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("""
        <div class='card' style='margin-top:4px;'>
            <h4 style='font-weight:700; margin-bottom:10px;'>🗺️ Difficulty guide</h4>
            <table style='width:100%; font-size:0.85rem; border-collapse:collapse;'>
                <tr>
                    <td style='padding:6px 0; vertical-align:top;'>🟢&nbsp;<strong>Simple</strong></td>
                    <td style='padding:6px 0; color:#6B7280;'>Recall, define, list</td>
                </tr>
                <tr>
                    <td style='padding:6px 0; vertical-align:top;'>🟡&nbsp;<strong>Medium</strong></td>
                    <td style='padding:6px 0; color:#6B7280;'>Compare, summarise, explain</td>
                </tr>
                <tr>
                    <td style='padding:6px 0; vertical-align:top;'>🔴&nbsp;<strong>Complex</strong></td>
                    <td style='padding:6px 0; color:#6B7280;'>Apply, analyse, evaluate</td>
                </tr>
            </table>
        </div>
    """, unsafe_allow_html=True)

# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
        <div style='padding:16px 0 8px;'>
            <h3 style='font-size:1rem; font-weight:700; margin-bottom:4px;'>🎓 QuizAI</h3>
        </div>
        <div style='background:#EEF2FF; border-radius:10px; padding:12px 14px;
                    font-size:0.85rem; margin-top:8px;'>
            <strong>You are on:</strong><br>
            <span style='color:#4F46E5; font-weight:600;'>Step 2 — Configuration</span>
        </div>
        <hr style='border-color:#E8EEFF; margin:16px 0;'>
    """, unsafe_allow_html=True)
    if st.button("🏠 Home", use_container_width=True):
        st.switch_page("app.py")
    if st.button("📤 Upload", use_container_width=True):
        st.switch_page("pages/Upload_Presentation.py")