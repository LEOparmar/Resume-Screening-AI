# ⚡ ResumeAI Scanner

An AI-powered Resume Screening System built with Python, NLP, and Machine Learning.

## 🔍 What it does
- Upload your resume as PDF
- Select your target job role (50+ roles available)
- Get instant skill match score
- See which skills you have and which are missing
- Discover other job roles you qualify for

## 🛠️ Tech Stack
| Tool | Purpose |
|---|---|
| Python | Core language |
| NLTK | Text preprocessing |
| scikit-learn | TF-IDF, Cosine Similarity |
| pandas | Data handling |
| Streamlit | Web interface |
| pdfplumber | PDF text extraction |

## 📊 ML Models Used
- Logistic Regression → 99.48% accuracy
- Naive Bayes → 98.44% accuracy
- SVM (LinearSVC) → 99.48% accuracy

## 🚀 How to Run Locally
```bash
git clone https://github.com/LEOparmar/Resume-Screening-AI.git
cd resume-screening-ai
pip install -r requirements.txt
streamlit run app.py
```

## 📁 Project Structure

## 💡 Features
- 50+ job roles across 10 fields
- Real-time skill gap analysis
- Resume to job matching using Cosine Similarity
- Clean tech-themed UI
- PDF resume parsing

## 🎯 Dataset
- Kaggle: UpdatedResumeDataSet.csv
- 962 resumes across 25 categories

## 👨‍💻 Built By
- Passionate about Data Science and AI
- Background in Engineering with analytical skills

## 📈 Future Improvements
- BERT-based semantic resume matching
- Multi-resume batch upload and ranking
- Auto-generate interview questions based on skill gap
- LinkedIn job scraper for live job descriptions
- Resume scoring with weighted skill importance
- Exportable PDF report of analysis results