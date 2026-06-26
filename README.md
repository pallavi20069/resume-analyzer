# 🚀 AI Resume Analyzer

An intelligent web application that analyzes resumes, identifies skills, and suggests suitable job roles with a scoring system.

---

## 📌 Features

* 📄 Upload resume (PDF)
* 🧠 Extracts and analyzes skills
* 🎯 Recommends best job role
* 📊 Provides resume score
* ⚡ Identifies missing skills
* 📈 Visual skill analysis using charts
* 🌙 Dark/Light mode UI

---

## 🛠️ Tech Stack

* **Backend:** Python, Flask
* **Frontend:** HTML, CSS, JavaScript
* **Libraries:** PyMuPDF, Chart.js
* **Version Control:** Git & GitHub

---

## 📂 Project Structure

```
resume-analyzer/
│
├── app.py
├── utils.py
├── requirements.txt
├── templates/
│   ├── index.html
│   └── result.html
├── static/
│   └── style.css
└── uploads/
```

---

## ⚙️ How to Run Locally

1. Clone the repository:

```
git clone https://github.com/pallavi20069/resume-analyzer.git
```

2. Navigate to project folder:

```
cd resume-analyzer
```

3. Install dependencies:

```
pip install -r requirements.txt
```

4. Run the app:

```
python app.py
```

5. Open in browser:

```
http://127.0.0.1:5000
```

---

## 📊 How It Works

1. User uploads a resume
2. System extracts text from PDF
3. Matches skills with predefined database
4. Calculates score based on skill match
5. Displays:

   * Recommended Role
   * Resume Score
   * Skills Found
   * Missing Skills

---

## 🚀 Future Enhancements

* 🤖 AI-based skill matching (TF-IDF / NLP)
* 🔐 User login system
* 📁 Resume history tracking
* 🌐 Deployment on cloud (Render)

- Implement advanced NLP techniques for intelligent resume parsing and semantic skill matching.
- Add ATS (Applicant Tracking System) compatibility analysis.
- Integrate job description matching with resume similarity scoring.
- Provide personalized recommendations for improving resumes.
- Support multiple document formats such as DOCX and image-based resumes.
- Add user authentication and resume history management.
- Generate downloadable PDF analysis reports.
- Integrate cloud storage for uploaded resumes.
- Build a recruiter dashboard to compare multiple candidates.
- Enhance the UI with advanced analytics and interactive visualizations.
- Deploy the application using cloud platforms with automated CI/CD pipelines.

---

## 👩‍💻 Author

**Pallavi Perakam**

---

## ⭐ If you like this project

Give it a ⭐ on GitHub!
