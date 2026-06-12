import fitz
import pytesseract
from PIL import Image

def extract_text(file_path):
    text = ""

    try:
        with fitz.open(file_path) as doc:
            for page in doc:
                text += page.get_text()

        # If text is empty → use OCR
        if len(text.strip()) < 50:
            images = []
            with fitz.open(file_path) as doc:
                for page in doc:
                    pix = page.get_pixmap()
                    img = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)
                    text += pytesseract.image_to_string(img)

    except:
        text = ""

    return text.lower()


# -------------------------------
# Main Resume Analyzer Function
# -------------------------------
def analyze_resume(file_path):
    text = extract_text(file_path)

    # Debug (you can remove later)
    print("\n--- EXTRACTED TEXT ---\n")
    print(text[:1000])
    print("\n----------------------\n")

    # -------------------------------
    # Step 1: Detect Skills
    # -------------------------------
    ALL_SKILLS = [
    "python", "java", "c", "c++",
    "html", "css", "javascript", "react", "node",
    "sql", "mysql", "mongodb",
    "pandas", "numpy", "matplotlib",
    "machine learning", "deep learning", "nlp",
    "flask", "django", "api",
    "excel", "power bi", "tableau",
    "data analysis", "data science",
    "frontend", "backend", "full stack"
    ]

    found_skills = []

    for skill in ALL_SKILLS:
        if skill in text:
            found_skills.append(skill)

    # Remove duplicates
    found_skills = list(set(found_skills))

    # -------------------------------
    # Step 2: Role Mapping
    # -------------------------------
    ROLE_MAP = {
        "Python Developer": ["python", "flask", "django"],
        "Web Developer": ["html", "css", "javascript", "react"],
        "Data Analyst": ["python", "pandas", "numpy", "excel", "sql"],
        "ML Engineer": ["machine learning", "deep learning"]
    }

    best_role = None
    max_match = 0

    for role, skills in ROLE_MAP.items():
        match = len(set(skills) & set(found_skills))
        if match > max_match:
            max_match = match
            best_role = role

    # -------------------------------
    # Step 3: Score + Missing Skills
    # -------------------------------
    if best_role:
        total_skills = len(ROLE_MAP[best_role])
        missing_skills = list(set(ROLE_MAP[best_role]) - set(found_skills))
        score = int((max_match / total_skills) * 100)
    else:
        missing_skills = []
        score = 0

    # -------------------------------
    # Final Output
    # -------------------------------
    return {
        "skills": found_skills,
        "role": best_role if best_role else "Not Identified",
        "missing": missing_skills,
        "score": score
    }