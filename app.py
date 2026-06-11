skills = [
    "Python",
    "Java",
    "JavaScript",
    "React",
    "Node.js",
    "SQL",
    "Machine Learning",
    "AI",
    "Git",
    "Docker"
]

with open("sample_resume.txt", "r") as file:
    resume = file.read()

found_skills = []

for skill in skills:
    if skill.lower() in resume.lower():
        found_skills.append(skill)

print("Skills Found:")
for skill in found_skills:
    print("-", skill)