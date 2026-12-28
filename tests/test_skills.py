
from src.skills import extract_skills


def test_basic_skills():
    text = "Experienced in Python, Django, SQL and AWS."

    assert extract_skills(text) == [
        "Python",
        "Django",
        "SQL",
        "AWS"
    ]


def test_case_insensitive_matching():
    text = "PYTHON, pytorch, KUBERNETES"

    assert extract_skills(text) == [
        "Python",
        "PyTorch",
        "Kubernetes"
    ]


def test_skill_aliases():
    text = "Worked with k8s, postgres and nodejs."

    assert extract_skills(text) == [
        "Kubernetes",
        "PostgreSQL",
        "Node.js"
    ]
    

def test_no_duplicate_skills():
    text = "Python Python python and PYTHON."

    assert extract_skills(text) == ["Python"]


def test_no_substring_false_positive():
    text = "I have experience with JavaScript."

    assert extract_skills(text) == ["JavaScript"]


def test_no_skills():
    text = "I enjoy reading books and travelling."

    assert extract_skills(text) == []
