# 📰 AI-Powered Misinformation Detection System  

An AI-powered web application that detects, analyzes, and explains potential misinformation in text and online articles. Using Flask, Google Cloud AI, and NLP algorithms, the system provides credibility scores, risk levels, and educational resources to help users identify trustworthy content and build digital resilience.  

## 🚀 Features  
- Analyze raw text or web URLs (scrapes web articles using Trafilatura)  
- AI-powered analysis using Google Cloud NLP + custom algorithms  
- Generates credibility score and risk level (Low / Medium / High)  
- Explainable insights: emotional tone, urgency, absolutes, excessive capitalization  
- Education section to build awareness against misinformation tactics  
- Database support to store past analysis results with timestamps  
- Multilingual support via Google Cloud Translate  

## 🛠️ Tech Stack  
**Frontend:** Jinja2, Bootstrap 5, JavaScript, Font Awesome  
**Backend:** Flask, Flask-SQLAlchemy, Gunicorn  
**AI / NLP:** Google Cloud Natural Language API, Google Cloud Translate API, Custom algorithms  
**Database:** SQLite (development), PostgreSQL (production)  
**Content Processing:** Trafilatura, Requests  

## 📂 Project Structure  
├── app.py # Flask app initialization
├── main.py # Entry point
├── routes.py # Routes & API endpoints
├── models.py # Database models
├── ai_analysis.py # AI/NLP analysis logic
├── web_scraper.py # Web scraping functions
├── templates/ # HTML templates (Jinja2)
├── static/ # CSS, JS, assets
├── pyproject.toml # Dependencies
└── README.md # Documentation



## ⚙️ Installation & Setup  
```bash
# Clone the repository
git clone https://github.com/your-username/misinformation-detector.git
cd misinformation-detector

# Create and activate virtual environment
python -m venv .venv
source .venv/bin/activate   # Mac/Linux
.venv\Scripts\activate      # Windows

# Install dependencies
pip install -r requirements.txt

# Set environment variables
export GOOGLE_APPLICATION_CREDENTIALS="path-to-service-account.json"
export DATABASE_URL="sqlite:///misinformation_detector.db"
export SESSION_SECRET="your-secret-key"

# Run the app
python main.py

App runs at: http://127.0.0.1:5000/


🧩 Example Usage

Input:

"Breaking News!!! Everyone MUST act immediately!!"

Output:

Credibility Score: 0.32

Risk Level: High

Detected Patterns: Urgency tactics, Emotional language, Excessive capitalization

🎥 Demo Video

👉 Add your YouTube/Vimeo demo link here

🏆 Hackathon Relevance

Solves the “AI-Powered Tool for Combating Misinformation” challenge

Uses Google Cloud AI services (Language + Translate)

Scalable, user-friendly, and impactful

Goes beyond detection → focuses on explanation + education

🏅 Unique Selling Point (USP)

“We don’t just detect misinformation — we explain why and educate users to build digital resilience.”

🤝 Contributing

Contributions are welcome! Fork this repo, raise issues, and submit PRs.

📜 License

This project is licensed under the MIT License.


---

⚡This is **one single section README** – no extra separation – just copy and paste.  

Do you want me to also **add fancy GitHub badges** (Python version, License, Stars, Issues) at the very top to make it stand out?






