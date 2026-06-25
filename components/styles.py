def get_custom_css():
    return """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&family=Space+Grotesk:wght@400;500;600;700&display=swap');

    *, *::before, *::after {
        font-family: 'Inter', sans-serif;
        box-sizing: border-box;
    }

    /* ── App background ── */
    .stApp {
        background: #F0F4FF;
    }

    /* ── Headings font ── */
    h1, h2, h3, h4 {
        font-family: 'Space Grotesk', sans-serif !important;
        color: #1A1D2E !important;
    }

    /* ── Buttons ── */
    .stButton > button {
        background: #4F46E5;
        color: #ffffff !important;
        border: none;
        border-radius: 8px;
        padding: 10px 20px;
        font-weight: 600;
        font-size: 0.9rem;
        letter-spacing: 0.01em;
        transition: background 0.2s ease, transform 0.15s ease, box-shadow 0.2s ease;
        box-shadow: 0 2px 8px rgba(79, 70, 229, 0.25);
    }

    .stButton > button:hover {
        background: #4338CA;
        transform: translateY(-1px);
        box-shadow: 0 6px 20px rgba(79, 70, 229, 0.35);
    }

    .stButton > button:active {
        transform: translateY(0);
    }

    /* Primary outlined style for secondary actions */
    .stButton > button[kind="secondary"] {
        background: transparent;
        color: #4F46E5 !important;
        border: 1.5px solid #4F46E5;
        box-shadow: none;
    }

    .stButton > button[kind="secondary"]:hover {
        background: #EEF2FF;
        box-shadow: none;
    }

    /* ── Card container ── */
    .card {
        background: #FFFFFF;
        border-radius: 16px;
        padding: 28px 32px;
        box-shadow: 0 1px 4px rgba(0,0,0,0.06), 0 4px 16px rgba(0,0,0,0.04);
        margin-bottom: 20px;
        border: 1px solid #E8EEFF;
    }

    /* ── Feature pill cards ── */
    .feature-card {
        background: #FFFFFF;
        border-radius: 14px;
        padding: 28px 20px;
        text-align: center;
        border: 1px solid #E8EEFF;
        box-shadow: 0 2px 8px rgba(0,0,0,0.04);
        transition: transform 0.2s ease, box-shadow 0.2s ease;
        height: 100%;
    }
    .feature-card:hover {
        transform: translateY(-3px);
        box-shadow: 0 8px 24px rgba(79, 70, 229, 0.12);
    }

    /* ── Status message boxes ── */
    .success-box {
        background: #F0FDF4;
        padding: 18px 22px;
        border-radius: 12px;
        border-left: 4px solid #22C55E;
        margin: 16px 0;
    }
    .info-box {
        background: #EFF6FF;
        padding: 18px 22px;
        border-radius: 12px;
        border-left: 4px solid #3B82F6;
        margin: 16px 0;
    }
    .warning-box {
        background: #FFFBEB;
        padding: 18px 22px;
        border-radius: 12px;
        border-left: 4px solid #F59E0B;
        margin: 16px 0;
    }

    /* ── Quiz question card ── */
    .quiz-card {
        background: #FFFFFF;
        padding: 32px 36px;
        border-radius: 16px;
        box-shadow: 0 2px 12px rgba(0,0,0,0.07);
        margin: 20px 0;
        border: 1px solid #E8EEFF;
    }

    /* ── Slide preview ── */
    .slide-preview {
        background: #F8F9FF;
        padding: 16px 20px;
        border-radius: 10px;
        margin: 10px 0;
        border-left: 3px solid #4F46E5;
        transition: background 0.2s;
    }
    .slide-preview:hover {
        background: #EEF2FF;
    }

    /* ── Answer feedback ── */
    .correct-answer {
        background: #F0FDF4;
        border: 1.5px solid #22C55E;
        padding: 14px 18px;
        border-radius: 10px;
        margin: 10px 0;
    }
    .incorrect-answer {
        background: #FFF1F2;
        border: 1.5px solid #F43F5E;
        padding: 14px 18px;
        border-radius: 10px;
        margin: 10px 0;
    }
    .explanation-box {
        background: #EEF2FF;
        padding: 14px 18px;
        border-radius: 10px;
        margin: 10px 0;
        border-left: 3px solid #818CF8;
    }

    /* ── Score/stats pill ── */
    .stat-pill {
        background: #4F46E5;
        color: white;
        border-radius: 12px;
        padding: 24px 20px;
        text-align: center;
    }

    /* ── Sidebar styling ── */
    section[data-testid="stSidebar"] {
        background: #FFFFFF;
        border-right: 1px solid #E8EEFF;
    }
    section[data-testid="stSidebar"] .stMarkdown {
        color: #374151;
    }

    /* ── Progress bar track ── */
    .progress-track {
        background: #E0E7FF;
        height: 8px;
        border-radius: 999px;
        overflow: hidden;
        margin: 8px 0;
    }
    .progress-fill {
        background: linear-gradient(90deg, #4F46E5 0%, #818CF8 100%);
        height: 100%;
        border-radius: 999px;
        transition: width 0.4s cubic-bezier(0.4, 0, 0.2, 1);
    }

    /* ── Radio options ── */
    div[data-testid="stRadio"] > label {
        display: block;
        background: #F8F9FF;
        padding: 12px 16px;
        border-radius: 8px;
        margin: 6px 0;
        border: 1.5px solid #E0E7FF;
        cursor: pointer;
        transition: border-color 0.2s, background 0.2s;
    }
    div[data-testid="stRadio"] > label:hover {
        border-color: #818CF8;
        background: #EEF2FF;
    }

    /* ── Metrics ── */
    div[data-testid="stMetricValue"] {
        color: #4F46E5 !important;
        font-family: 'Space Grotesk', sans-serif !important;
        font-size: 1.9rem !important;
        font-weight: 700 !important;
    }
    div[data-testid="stMetricLabel"] {
        font-size: 0.82rem !important;
        color: #6B7280 !important;
        text-transform: uppercase;
        letter-spacing: 0.05em;
    }

    /* ── File uploader ── */
    div.stFileUploader {
        background: white;
        padding: 16px;
        border-radius: 12px;
        border: 2px dashed #C7D2FE;
        transition: border-color 0.2s;
    }
    div.stFileUploader:hover {
        border-color: #818CF8;
    }

    /* ── Select box ── */
    div[data-baseweb="select"] > div {
        border-radius: 8px !important;
        border-color: #C7D2FE !important;
    }

    /* ── Slider ── */
    div[data-testid="stSlider"] div[role="slider"] {
        background: #4F46E5 !important;
    }

    /* ── Alerts ── */
    div[data-testid="stAlert"] {
        border-radius: 10px !important;
    }

    /* ── Timer badge ── */
    .timer-badge {
        display: inline-block;
        background: #FEF3C7;
        color: #92400E;
        border-radius: 20px;
        padding: 4px 14px;
        font-size: 0.85rem;
        font-weight: 600;
        border: 1px solid #FCD34D;
    }
    .timer-badge.urgent {
        background: #FEE2E2;
        color: #991B1B;
        border-color: #FCA5A5;
        animation: pulse 1s infinite;
    }
    @keyframes pulse {
        0%, 100% { opacity: 1; }
        50%       { opacity: 0.65; }
    }

    /* ── Question navigator dots ── */
    .q-nav {
        display: flex;
        flex-wrap: wrap;
        gap: 8px;
        padding: 12px 0;
    }
    .q-dot {
        width: 34px;
        height: 34px;
        border-radius: 8px;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 0.78rem;
        font-weight: 600;
        cursor: pointer;
        border: 1.5px solid transparent;
        transition: all 0.15s;
    }
    .q-dot.answered  { background: #DCFCE7; color: #166534; border-color: #86EFAC; }
    .q-dot.current   { background: #4F46E5; color: #ffffff; border-color: #4F46E5; }
    .q-dot.unanswered{ background: #F1F5F9; color: #64748B; border-color: #CBD5E1; }

    /* ── Expander styling ── */
    div[data-testid="stExpander"] {
        border-radius: 10px !important;
        border: 1px solid #E0E7FF !important;
        overflow: hidden;
    }
    </style>
    """