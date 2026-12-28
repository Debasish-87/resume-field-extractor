
import re


SKILL_DICTIONARY = {
    "Python": ["python"],
    "Java": ["java"],
    "JavaScript": ["javascript", "js"],
    "TypeScript": ["typescript", "ts"],
    "C++": ["c++"],
    "C#": ["c#"],
    "Go": ["golang"],
    "Rust": ["rust"],

    "CUDA": ["cuda"],
    "Triton": ["triton"],
    "PyTorch": ["pytorch", "torch"],
    "TensorFlow": ["tensorflow"],
    "Keras": ["keras"],
    "vLLM": ["vllm"],
    "Hugging Face": ["hugging face", "huggingface"],
    "Transformers": ["transformers"],
    "ONNX": ["onnx"],

    "SQL": ["sql"],
    "PostgreSQL": ["postgresql", "postgres"],
    "MySQL": ["mysql"],
    "MongoDB": ["mongodb"],
    "Redis": ["redis"],

    "Docker": ["docker"],
    "Kubernetes": ["kubernetes", "k8s"],
    "AWS": ["aws", "amazon web services"],
    "Azure": ["azure"],
    "GCP": ["gcp", "google cloud platform"],
    "Linux": ["linux"],
    "Git": ["git"],
    "Jenkins": ["jenkins"],
    "Terraform": ["terraform"],

    "Django": ["django"],
    "Flask": ["flask"],
    "FastAPI": ["fastapi"],
    "React": ["react"],
    "Node.js": ["node.js", "nodejs"],
    "HTML": ["html"],
    "CSS": ["css"],

    "Machine Learning": ["machine learning", "ml"],
    "Deep Learning": ["deep learning"],
    "Natural Language Processing": [
        "natural language processing",
        "nlp"
    ],
    "LLM": ["llm", "large language model"],
    "MLOps": ["mlops"],
    "Apache Spark": ["apache spark", "spark"],
    "Airflow": ["airflow"],
}


def matches_skill(text: str, alias: str) -> bool:
    """
    Match a skill as a separate term rather than
    as a substring of another word.
    """
    pattern = (
        r"(?<!\w)"
        + re.escape(alias)
        + r"(?!\w)"
    )

    return bool(re.search(pattern, text, re.IGNORECASE))


def extract_skills(text: str) -> list[str]:
    """
    Extract skills in the order they appear in the resume.
    Remove duplicates and normalize aliases.
    """
    found = []

    for canonical_name, aliases in SKILL_DICTIONARY.items():
        positions = []

        for alias in aliases:
            pattern = (
                r"(?<!\w)"
                + re.escape(alias)
                + r"(?!\w)"
            )

            match = re.search(pattern, text, re.IGNORECASE)

            if match:
                positions.append(match.start())

        if positions:
            found.append((min(positions), canonical_name))

    found.sort(key=lambda item: item[0])

    return [skill for _, skill in found]
