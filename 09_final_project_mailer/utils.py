import re
import os


def validate_email(email: str) -> bool:
    pattern = r"[^@]+@[^@]+\.[^@]+"
    return bool(re.match(pattern, email))


def get_project_root():
    return os.path.dirname(os.path.abspath(__file__))


def ensure_dir(path):
    if not os.path.exists(path):
        os.makedirs(path)
