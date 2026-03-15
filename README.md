# 🚀 AI Viral Crypto Content Generator

This is a Python-based Streamlit Web App built to automate research and generate viral crypto content ideas. 

It connects to **r/CryptoCurrency** to safely collect trending, high-engagement topics, analyzes the patterns using the latest **Llama 3.1 LLM** (via Groq), and automatically structures a content strategy for Instagram, YouTube, and Twitter.

---

## 🌟 Features
- **Data Scraping:** Uses the Reddit API to fetch trending discussions and engagement metrics.
- **AI Analytics:** Integrates the blazing-fast and **100% Free Groq API** to process narratives.
- **Automated Ideation:** Generates exactly:
  - 5 Instagram reel ideas
  - 3 YouTube video ideas
  - 3 Twitter thread ideas
- **Bonus:** Generates short script outlines and identifies trending Web3 topics!

---

## ⚙️ Setup Instructions

### 1. Prerequisites
Make sure you have Python 3.8+ installed on your system.

### 2. Create a Virtual Environment & Install Dependencies
Open your terminal in this repository's root directory and run:

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

*(Note for Mac users with Python 3.14+: If you encounter Protobuf errors, you may need to export `PROTOCOL_BUFFERS_PYTHON_IMPLEMENTATION=python` before running the app).*

### 3. Get Your Free Groq API Key
This app uses **Groq** by default because it is incredibly fast and **completely free** to use (no credit card required).
1. Go to [console.groq.com/keys](https://console.groq.com/keys)
2. Log in and click **"Create API Key"**.
3. Copy the generated key (it will start with `gsk_...`).

---

## 🏃‍♂️ How to Run the App

1. Ensure your virtual environment is still activated:
   ```bash
   source venv/bin/activate
   ```
2. Start the Streamlit server:
   ```bash
   streamlit run app.py
   ```
3. A beautiful web interface will open in your browser (usually at `http://localhost:8501`).
4. Paste your **Groq API Key** into the sidebar configuration.
5. Click **Fetch Data & Generate Viral Ideas 🚀**.
6. The app will fetch live Reddit posts, run inference, and generate your viral strategy! You can even download the final report directly as a Markdown file. 

---
*Built as a simple and elegant AI System to demonstrate problem-solving and system design ability.*
