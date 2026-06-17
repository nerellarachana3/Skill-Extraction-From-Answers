import json
import re
from difflib import get_close_matches

# Skill Database
SKILLS = {
    "python": "Python",
    "java": "Java",
    "javascript": "JavaScript",
    "c": "C",
    "c++": "C++",
    "sql": "SQL",
    "r": "R",
    "go": "Go",

    "django": "Django",
    "flask": "Flask",
    "react": "React",
    "angular": "Angular",
    "tensorflow": "TensorFlow",
    "pytorch": "PyTorch",
    "scikit-learn": "Scikit-Learn",
    "spring boot": "Spring Boot",
    "node.js": "Node.js",

    "docker": "Docker",
    "git": "Git",
    "github": "GitHub",
    "kubernetes": "Kubernetes",
    "jenkins": "Jenkins",
    "aws": "AWS",
    "azure": "Azure",
    "gcp": "Google Cloud Platform",
    "linux": "Linux",
    "vs code": "VS Code"
}

# Aliases
ALIASES = {
    "js": "JavaScript",
    "k8s": "Kubernetes",
    "node": "Node.js",
    "scikit learn": "Scikit-Learn",
    "google cloud": "Google Cloud Platform",
    "vscode": "VS Code"
}


def fuzzy_match(word):
    """
    Find the closest matching skill for misspelled words.
    """
    all_terms = list(SKILLS.keys()) + list(ALIASES.keys())

    match = get_close_matches(word, all_terms, n=1, cutoff=0.8)

    if match:
        matched = match[0]

        if matched in SKILLS:
            return SKILLS[matched]

        if matched in ALIASES:
            return ALIASES[matched]

    return None


def extract_skills(text):
    text = text.lower()
    found_skills = set()

    # Match multi-word skills and aliases exactly
    for skill, proper_name in SKILLS.items():
        if " " in skill:
            if re.search(r'\b' + re.escape(skill) + r'\b', text):
                found_skills.add(proper_name)

    for alias, proper_name in ALIASES.items():
        if " " in alias:
            if re.search(r'\b' + re.escape(alias) + r'\b', text):
                found_skills.add(proper_name)

    # Split text into words
    words = re.findall(r'\b[\w+.-]+\b', text)

    for word in words:

        # Exact skill match
        if word in SKILLS:
            found_skills.add(SKILLS[word])

        # Alias match
        elif word in ALIASES:
            found_skills.add(ALIASES[word])

        # Misspelling match
        else:
            fuzzy_result = fuzzy_match(word)

            if fuzzy_result:
                found_skills.add(fuzzy_result)

    return {
        "skills": sorted(list(found_skills))
    }


# ---------------- MAIN PROGRAM ----------------

answer = input("Enter the answer:\n")

result = extract_skills(answer)

print("\nExtracted Skills:")
print(json.dumps(result, indent=4))