# 🎓 AI Quiz Generator

A production-ready Streamlit application that converts PowerPoint presentations into interactive, AI-generated multiple-choice quizzes.

## 🚀 Features
- 📤 Upload & validate `.pptx` files (max 50MB)
- 🔍 Automatic slide text extraction & preview
- ⚙️ Configure question count (5–30) & difficulty (Simple/Medium/Complex)
- 🤖 AI-powered MCQ generation via OpenRouter/OpenAI-compatible APIs
- 📝 Interactive quiz interface with progress tracking & navigation
- 📊 Instant scoring, percentage breakdown, and detailed explanations

## 🛠️ Tech Stack
- **Frontend:** Streamlit
- **Backend:** Python
- **LLM Integration:** OpenAI SDK (OpenRouter compatible)
- **Document Parsing:** `python-pptx`
- **State Management:** Streamlit Session State

## 📦 Installation & Setup

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd ai_quiz_generator