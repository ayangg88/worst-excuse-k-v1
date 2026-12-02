from pathlib import Path

Path('/output').mkdir(parents=True, exist_ok=True)
Path('/output/entry.txt').write_text(
    'By paragraph three my thumbs had unionised, walked out, and left "k" as their entire resignation letter.',
    encoding='utf-8',
)
