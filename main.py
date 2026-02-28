import os
import pandas as pd
from similarity import calculate_similarity

RESUME_FOLDER = "resumes"
JOB_DESC_FILE = "job_description.txt"

def load_job_description():
    with open(JOB_DESC_FILE, "r", encoding="utf-8") as file:
        return file.read()

def load_resumes():
    resumes = []
    filenames = []

    for file in os.listdir(RESUME_FOLDER):
        if file.endswith(".txt"):
            with open(os.path.join(RESUME_FOLDER, file), "r", encoding="utf-8") as f:
                resumes.append(f.read())
                filenames.append(file)

    return resumes, filenames

def rank_resumes():
    job_description = load_job_description()
    resumes, filenames = load_resumes()

    scores = calculate_similarity(job_description, resumes)

    results = pd.DataFrame({
        "Resume": filenames,
        "Score": scores
    })

    results = results.sort_values(by="Score", ascending=False)

    print("\nResume Ranking:\n")
    print(results)

if __name__ == "__main__":
    rank_resumes()