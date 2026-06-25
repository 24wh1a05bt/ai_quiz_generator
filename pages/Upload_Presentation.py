import streamlit as st
from components.styles import get_custom_css
from utils.ppt_parser import validate_pptx, extract_text_from_pptx

st.set_page_config(
    page_title="Upload – QuizAI",
    page_icon="📤",
    layout="wide"
)
st.markdown(get_custom_css(), unsafe_allow_html=True)

# ── Header ────────────────────────────────────────────────────────────────────
st.markdown("""
    <div style='padding:36px 0 20px;'>
        <p style='font-size:0.75rem; font-weight:700; color:#9CA3AF;
                  letter-spacing:0.1em; text-transform:uppercase; margin-bottom:6px;'>
            STEP 1 OF 4
        </p>
        <h1 style='font-size:2rem; font-weight:800; margin-bottom:6px;'>
            Upload your presentation
        </h1>
        <p style='color:#6B7280; font-size:0.95rem; margin:0;'>
            We'll extract the slide text and hand it to Claude.
        </p>
    </div>
""", unsafe_allow_html=True)

st.markdown("<hr style='border-color:#E8EEFF; margin-bottom:28px;'>", unsafe_allow_html=True)

left, right = st.columns([3, 2], gap="large")

# ── Upload zone ───────────────────────────────────────────────────────────────
with left:
    uploaded_file = st.file_uploader(
        "Choose a .pptx file",
        type=["pptx"],
        help="Maximum file size: 50 MB",
    )

    if uploaded_file is not None:
        try:
            with st.spinner("Validating file…"):
                validate_pptx(uploaded_file)

            with st.spinner("Extracting slide content…"):
                slides_data = extract_text_from_pptx(uploaded_file)

            st.session_state.pptx_file = uploaded_file
            st.session_state.slides_data = slides_data

            st.markdown(f"""
                <div class='success-box'>
                    <strong>✅ {uploaded_file.name}</strong> loaded successfully —
                    <strong>{len(slides_data)}</strong> slide(s) extracted.
                </div>
            """, unsafe_allow_html=True)

            # Slide preview
            with st.expander(f"Preview slides ({min(5, len(slides_data))} of {len(slides_data)} shown)"):
                for slide in slides_data[:5]:
                    preview_text = (slide['content'][:180] + "…") if len(slide['content']) > 180 else slide['content']
                    st.markdown(f"""
                        <div class='slide-preview'>
                            <p style='font-size:0.8rem; font-weight:700; color:#4F46E5;
                                      margin:0 0 4px;'>
                                Slide {slide['slide_number']} — {slide['title'] or "Untitled"}
                            </p>
                            <p style='font-size:0.88rem; color:#374151; margin:0;'>
                                {preview_text}
                            </p>
                        </div>
                    """, unsafe_allow_html=True)
                if len(slides_data) > 5:
                    st.caption(f"…and {len(slides_data) - 5} more slides not shown.")

            st.markdown("<div style='height:16px'></div>", unsafe_allow_html=True)
            if st.button("Continue to Configuration →", type="primary", use_container_width=True):
                st.switch_page("pages/Quiz_Configuration.py")

        except Exception as e:
            st.error(f"❌ {str(e)}")

    else:
        # Show any previously uploaded info
        if st.session_state.get("slides_data"):
            st.markdown(f"""
                <div class='info-box'>
                    📂 A presentation is already loaded
                    ({len(st.session_state.slides_data)} slides).
                    Upload a new file to replace it.
                </div>
            """, unsafe_allow_html=True)
            if st.button("Use existing presentation →", type="primary"):
                st.switch_page("pages/Quiz_Configuration.py")

# ── Guidelines panel ──────────────────────────────────────────────────────────
with right:
    st.markdown("""
        <div class='card'>
            <h4 style='font-weight:700; margin-bottom:12px;'>📋 Upload guidelines</h4>
            <ul style='padding-left:18px; color:#374151; font-size:0.9rem;
                       line-height:1.9; margin:0;'>
                <li>Only <code>.pptx</code> files are accepted</li>
                <li>Maximum file size: <strong>50 MB</strong></li>
                <li>Slides must contain readable text</li>
                <li>Avoid image-only or scanned slides</li>
                <li>More text = richer, more accurate questions</li>
            </ul>
        </div>
        <div class='card' style='margin-top:16px;'>
            <h4 style='font-weight:700; margin-bottom:12px;'>💡 Tips for best results</h4>
            <ul style='padding-left:18px; color:#374151; font-size:0.9rem;
                       line-height:1.9; margin:0;'>
                <li>Use clear, concise bullet points</li>
                <li>Include slide titles — they help Claude categorise content</li>
                <li>A 20–40 slide deck typically yields the best variety</li>
            </ul>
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
            <span style='color:#4F46E5; font-weight:600;'>Step 1 — Upload</span>
        </div>
        <hr style='border-color:#E8EEFF; margin:16px 0;'>
    """, unsafe_allow_html=True)
    st.markdown("**Navigation**")
    if st.button("🏠 Home", use_container_width=True):
        st.switch_page("app.py")
    if st.button("⚙️ Configuration", use_container_width=True, disabled=not st.session_state.get("slides_data")):
        st.switch_page("pages/Quiz_Configuration.py")