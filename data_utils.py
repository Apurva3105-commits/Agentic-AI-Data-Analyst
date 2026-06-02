FORBIDDEN_KEYWORDS = [
    "import os",
    "import sys",
    "subprocess",
    "eval(",
    "exec(",
    "open(",
    "__import__",
    "shutil",
    "pathlib"
]


def validate_code(code):

    code = code.lower()

    for keyword in FORBIDDEN_KEYWORDS:

        if keyword in code:
            return False

    return True