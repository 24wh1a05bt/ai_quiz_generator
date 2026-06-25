import time
import random
import streamlit as st
from components.styles import get_custom_css

st.set_page_config(
    page_title="Quiz – QuizAI",
    page_icon="📝",
    layout="wide"
)
st.markdown(get_custom_css(), unsafe_allow_html=True)

# ── Guard ─────────────────────────────────────────────────────────────────────
questions = st.session_state.get("quiz_questions", [])
if not questions:
    st.warning("⚠️ No quiz available. Please generate one first.")
    if st.button("⚙️ Go to Configuration"):
        st.switch_page("pages/_Quiz_Configuration.py")
    st.stop()

# ── Init session state ────────────────────────────────────────────────────────
if "current_question_index" not in st.session_state:
    st.session_state.current_question_index = 0
if "user_answers" not in st.session_state:
    st.session_state.user_answers = [None] * len(questions)
if "quiz_submitted" not in st.session_state:
    st.session_state.quiz_submitted = False
# Store shuffled option order per question (so it stays stable on reruns)
if "shuffled_options" not in st.session_state:
    shuffle = st.session_state.get("shuffle_options", True)
    st.session_state.shuffled_options = []
    for q in questions:
        opts = list(q["options"])
        if shuffle:
            random.shuffle(opts)
        st.session_state.shuffled_options.append(opts)
# Timer: record when each question was first shown
if "question_start_times" not in st.session_state:
    st.session_state.question_start_times = {}

idx   = st.session_state.current_question_index
total = len(questions)
q     = questions[idx]
opts  = st.session_state.shuffled_options[idx]
time_per_q = st.session_state.get("time_per_question", None)  # None = untimed

# Record start time for current question
if idx not in st.session_state.question_start_times:
    st.session_state.question_start_times[idx] = time.time()

# ── Header ────────────────────────────────────────────────────────────────────
progress = (idx + 1) / total
answered = sum(1 for a in st.session_state.user_answers if a is not None)

hcol1, hcol2 = st.columns([3, 1])
with hcol1:
    st.markdown(f"""
        <div style='padding:28px 0 12px;'>
            <p style='font-size:0.75rem; font-weight:700; color:#9CA3AF;
                      letter-spacing:0.1em; text-transform:uppercase; margin-bottom:4px;'>
                STEP 3 OF 4
            </p>
            <h1 style='font-size:1.9rem; font-weight:800; margin:0;'>Take the quiz</h1>
        </div>
    """, unsafe_allow_html=True)
with hcol2:
    # Timer display (updates on each rerun triggered by navigation)
    if time_per_q:
        elapsed = time.time() - st.session_state.question_start_times[idx]
        remaining = max(0, int(time_per_q - elapsed))
        badge_class = "urgent" if remaining <= 10 else ""
        st.markdown(f"""
            <div style='padding:28px 0 12px; text-align:right;'>
                <span class='timer-badge {badge_class}'>
                    ⏱️ {remaining}s remaining
                </span>
            </div>
        """, unsafe_allow_html=True)
        if remaining == 0:
            # Auto-advance: keep current answer (or None) and move on
            if idx < total - 1:
                st.session_state.current_question_index += 1
                st.session_state.question_start_times.pop(idx + 1, None)
                st.rerun()

st.markdown("<hr style='border-color:#E8EEFF; margin:0 0 20px;'>", unsafe_allow_html=True)

# ── Progress bar ──────────────────────────────────────────────────────────────
st.markdown(f"""
    <div class='progress-track'>
        <div class='progress-fill' style='width:{progress*100:.1f}%'></div>
    </div>
    <p style='font-size:0.82rem; color:#9CA3AF; margin:4px 0 20px;'>
        Question {idx+1} of {total} &nbsp;·&nbsp; {answered} answered
    </p>
""", unsafe_allow_html=True)

main_col, side_col = st.columns([3, 1], gap="large")

with main_col:
    # ── Question card ─────────────────────────────────────────────────────────
    difficulty_badge = st.session_state.get("quiz_difficulty", "")
    st.markdown(f"""
        <div class='quiz-card'>
            <div style='display:flex; justify-content:space-between; align-items:center;
                        margin-bottom:16px;'>
                <span style='font-size:0.8rem; font-weight:600; color:#9CA3AF;'>
                    Q{idx+1}
                </span>
                {'<span style="font-size:0.8rem; font-weight:600; color:#4F46E5; background:#EEF2FF; padding:2px 10px; border-radius:99px;">'+difficulty_badge+'</span>' if difficulty_badge else ''}
            </div>
            <h3 style='font-size:1.2rem; font-weight:700; color:#1A1D2E;
                       line-height:1.5; margin:0;'>
                {q['question']}
            </h3>
        </div>
    """, unsafe_allow_html=True)

    # ── Answer options ────────────────────────────────────────────────────────
    current_ans = st.session_state.user_answers[idx]
    safe_val    = current_ans if current_ans in opts else opts[0]

    selected = st.radio(
        "Choose your answer:",
        opts,
        index=opts.index(safe_val),
        key=f"radio_{idx}",
        label_visibility="collapsed"
    )
    st.session_state.user_answers[idx] = selected

    # ── Navigation buttons ────────────────────────────────────────────────────
    st.markdown("<div style='height:20px'></div>", unsafe_allow_html=True)
    nc1, nc2, nc3 = st.columns([1, 1, 1])
    with nc1:
        if st.button("← Previous", disabled=(idx == 0), use_container_width=True):
            st.session_state.current_question_index = idx - 1
            st.rerun()
    with nc2:
        if st.button("Next →", disabled=(idx == total - 1), use_container_width=True):
            st.session_state.current_question_index = idx + 1
            st.rerun()
    with nc3:
        if st.button("🏠 Home", use_container_width=True):
            st.switch_page("app.py")

    st.markdown("<div style='height:16px'></div>", unsafe_allow_html=True)
    st.markdown("<hr style='border-color:#E8EEFF;'>", unsafe_allow_html=True)

    # ── Submit ────────────────────────────────────────────────────────────────
    unanswered = st.session_state.user_answers.count(None)
    if unanswered > 0:
        st.markdown(f"""
            <div class='warning-box' style='font-size:0.88rem;'>
                ⚠️ You have <strong>{unanswered}</strong> unanswered question(s).
                You can still submit, but those will be marked incorrect.
            </div>
        """, unsafe_allow_html=True)

    if st.button("📤 Submit Quiz", type="primary", use_container_width=True):
        # Replace any None with first option (so scoring doesn't crash)
        for i, ans in enumerate(st.session_state.user_answers):
            if ans is None:
                st.session_state.user_answers[i] = st.session_state.shuffled_options[i][0]
        st.session_state.quiz_submitted = True
        st.switch_page("pages/Results.py")

with side_col:
    # ── Question navigator ────────────────────────────────────────────────────
    st.markdown("""
        <div class='card'>
            <h4 style='font-weight:700; font-size:0.9rem; margin-bottom:12px;'>
                📍 Question map
            </h4>
    """, unsafe_allow_html=True)

    dots_html = "<div class='q-nav'>"
    for i in range(total):
        if i == idx:
            cls = "current"
        elif st.session_state.user_answers[i] is not None:
            cls = "answered"
        else:
            cls = "unanswered"
        dots_html += f"<div class='q-dot {cls}'>{i+1}</div>"
    dots_html += "</div>"

    st.markdown(dots_html + """
        <div style='margin-top:10px; font-size:0.78rem; color:#9CA3AF; line-height:1.8;'>
            <span style='display:inline-block; width:12px; height:12px;
                         background:#4F46E5; border-radius:3px; vertical-align:middle;
                         margin-right:4px;'></span>Current &nbsp;
            <span style='display:inline-block; width:12px; height:12px;
                         background:#DCFCE7; border:1px solid #86EFAC; border-radius:3px;
                         vertical-align:middle; margin-right:4px;'></span>Answered &nbsp;
            <span style='display:inline-block; width:12px; height:12px;
                         background:#F1F5F9; border:1px solid #CBD5E1; border-radius:3px;
                         vertical-align:middle; margin-right:4px;'></span>Pending
        </div>
    """, unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
        <div style='padding:16px 0 8px;'>
            <h3 style='font-size:1rem; font-weight:700; margin-bottom:4px;'>🎓 QuizAI</h3>
        </div>
        <div style='background:#EEF2FF; border-radius:10px; padding:12px 14px;
                    font-size:0.85rem; margin-top:8px;'>
            <strong>You are on:</strong><br>
            <span style='color:#4F46E5; font-weight:600;'>Step 3 — Quiz</span>
        </div>
        <hr style='border-color:#E8EEFF; margin:16px 0;'>
    """, unsafe_allow_html=True)
    st.metric("Answered", f"{answered}/{total}")
    st.metric("Remaining", unanswered if 'unanswered' in dir() else total - answered)
    st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)
    if st.button("🏠 Home", use_container_width=True):
        st.switch_page("app.py")

# ── Auto-refresh for timer ────────────────────────────────────────────────────
if time_per_q:
    elapsed = time.time() - st.session_state.question_start_times.get(idx, time.time())
    remaining = max(0, time_per_q - elapsed)
    if remaining > 0:
        time.sleep(1)
        st.rerun()