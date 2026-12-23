COURSES = {
    "Machine Learning": {"ai", "python", "maths"},
    "Web Development": {"web", "design", "javascript"},
    "Cyber Security": {"networks", "security", "linux"},
    "Data Science": {"python", "data", "statistics"},
}

def recommend(interests):
    scores = {c: len(tags & interests) for c, tags in COURSES.items()}
    return sorted([(c, s) for c, s in scores.items() if s], key=lambda x: -x[1])

text = input("Interests/skills (comma separated): ") or "python, ai, data"
result = recommend({w.strip().lower() for w in text.split(",")})
for course, score in result:
    print(f"{course}: {score} match(es)")
if not result:
    print("No matching elective")
