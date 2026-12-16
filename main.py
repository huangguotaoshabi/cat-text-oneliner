import os
from pathlib import Path


LINE = "I put one damp sock inside your left work shoe. By 8:10, both feet will know what I did."


def main():
    if not 1 <= len(LINE) <= 120:
        raise ValueError("LINE must be between 1 and 120 characters")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)

    output_path = output_dir / "entry.txt"
    output_path.write_text(LINE, encoding="utf-8")
    os.chmod(output_path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
