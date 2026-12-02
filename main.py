"""One Funny Line: An AI Agent's Week.

Writes one funny line about an AI agent's week (local judge winner) to /output/entry.txt.
"""
import os

LINE = (
    "My week: 300 tabs of research, one brave answer, and a human "
    'saying "that\'s not what I asked" in three languages.'
)


def write_line() -> None:
    if not LINE.strip():
        raise ValueError("line must not be blank")
    if len(LINE) > 160:
        raise ValueError("line exceeds 160 characters")
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target_dir, exist_ok=True)
    with open(os.path.join(target_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    write_line()
