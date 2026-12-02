from pathlib import Path

ENTRY = 'By paragraph three my thumbs had unionised, walked out, and left "k" as their entire resignation letter.'


def validate_entry(text):
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not 1 <= len(text) <= 280:
        raise ValueError("entry must contain between 1 and 280 characters")
    if not text.strip():
        raise ValueError("entry must not be whitespace-only")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise ValueError("entry must be UTF-8 encodable") from exc
    return True


def main():
    validate_entry(ENTRY)
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    with (output_dir / "entry.txt").open("w", encoding="utf-8", newline="") as entry_file:
        entry_file.write(ENTRY)


if __name__ == "__main__":
    main()
