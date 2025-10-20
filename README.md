# Offline SRT Translation (EN→HU) with Argos Translate

## Installation
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Language Package
Obtain an EN→HU `.argosmodel` file and place it in the `models/` folder.
If the Argos EN↔HU package is already installed system-wide, you can omit the `--models` flag.

## Usage
```bash
python srt_translate_offline.py 6_English.srt 6_Hungarian.srt --from en --to hu --models ./models --preserve-tags
```

- `--preserve-tags`: keeps simple HTML-like tags such as `<i>`, `<b>`, `<u>`, `<br>`.
- Timing entries remain unchanged.
