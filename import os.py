import os
import re
import nltk
from pdfminer.high_level import extract_text
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

nltk.download('punkt')
nltk.download('stopwords')

from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

STOPWORDS = set(stopwords.words("english"))

# -------- TEXT CLEAN --------
def clean_text(text):
    tokens = word_tokenize(text.lower())
    words = [w for w in tokens if w.isalnum() and w not in STOPWORDS]
    return " ".join(words)

# -------- FILE READ --------
def read_resume(path):
    if path.endswith(".pdf"):
        return extract_text(path)
    elif path.endswith(".txt"):
        return open(path, encoding="utf-8").read()
    return ""

# -------- SKILL EXTRACT --------
SKILLS = ["python","java","ml","ai","flask","django","sql","nlp"]

def extract_skills(text):
    found = []
    for s in SKILLS:
        if s in text:
            found.append(s)
    return found

# -------- EXPERIENCE EXTRACT --------
def get_experience(text):
    exp = re.findall(r'(\d+)\+?\s*years', text)
    return max([int(x) for x in exp]) if exp else 0

# -------- DEGREE CHECK --------
def has_cs_degree(text):
    return any(x in text for x in ["computer science","cse","btech cs","cs degree"])

# -------- AI MATCH SCORE --------
def similarity_score(resume, jd):
    vec = TfidfVectorizer()
    tfidf = vec.fit_transform([resume, jd])
    score = cosine_similarity(tfidf[0:1], tfidf[1:2])[0][0]
    return round(score * 100, 2)

# -------- PREDICTION RULE ENGINE --------
def predict(resume_text, jd_text):

    text = resume_text.lower()

    score = 0

    if has_cs_degree(text):
        score += 30

    if "python" in text:
        score += 25

    years = get_experience(text)
    score += years * 10

    skill_count = len(extract_skills(text))
    score += skill_count * 5

    sim = similarity_score(resume_text, jd_text)
    score += sim * 0.3   # AI similarity weight

    if score >= 70:
        decision = "SELECT"
    elif score >= 50:
        decision = "HOLD"
    else:
        decision = "REJECT"

    return score, decision

# -------- MAIN --------
if __name__ == "__main__":

    resume_path = input("Resume file path: ")
    jd_path = input("Job description file path: ")

    resume = read_resume(resume_path)
    jd = read_resume(jd_path)

    score, result = predict(resume, jd)

    print("\nMatch Score:", round(score,2))
    print("Decision:", result)
    print("Skills Found:", extract_skills(resume))
    print("Experience:", get_experience(resume), "years")
