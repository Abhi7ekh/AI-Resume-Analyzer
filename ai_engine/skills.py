"""Skill detection logic for AI Resume Analyzer MVP."""

from __future__ import annotations

from typing import List

# A starter skill list. Expand this list over time, or replace it with a more
# sophisticated model (LLM, embeddings, etc.) in later versions.
SKILL_KEYWORDS: List[str] = [
    "python",
    "javascript",
    "java",
    "c#",
    "c++",
    "go",
    "typescript",
    "react",
    "node",
    "docker",
    "kubernetes",
    "aws",
    "azure",
    "gcp",
    "sql",
    "nosql",
    "graphql",
    "django",
    "flask",
    "tensorflow",
    "pytorch",
    "ml",
    "machine learning",
    "data science",
    "git",
    "linux",
    "rest",
    "api",
    "html",
    "css",
    "bash",
    "ci/cd",
    "jenkins",
    "terraform",
    "ansible",
]


def detect_skills(text: str) -> List[str]:
    """Detect skills from raw resume text.

    This function currently uses a simple keyword scan. The MVP focuses on
    delivering a working pipeline; replace this with an LLM, embeddings, or
    a trained classifier in future versions.
    """

    normalized = text.lower()
    found: List[str] = []

    for keyword in SKILL_KEYWORDS:
        if keyword in normalized:
            found.append(keyword)

    # Deduplicate while preserving order
    seen = set()
    unique_skills = []
    for skill in found:
        if skill not in seen:
            seen.add(skill)
            unique_skills.append(skill)

    return unique_skills
