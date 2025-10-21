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
Download language packages from the [Argos Translate Package Index](https://www.argosopentech.com/argospm/index/).

### Available Language Pairs (from ArgosPM index)
- Albanian (sq) → English (en)
- Arabic (ar) → English (en)
- Azerbaijani (az) → English (en)
- Basque (eu) → English (en)
- Bengali (bn) → English (en)
- Bulgarian (bg) → English (en)
- Catalan (ca) → English (en)
- Chinese (traditional) (zt) → English (en)
- Chinese (zh) → English (en)
- Czech (cs) → English (en)
- Danish (da) → English (en)
- Dutch (nl) → English (en)
- English (en) → Albanian (sq)
- English (en) → Arabic (ar)
- English (en) → Azerbaijani (az)
- English (en) → Basque (eu)
- English (en) → Bengali (bn)
- English (en) → Bulgarian (bg)
- English (en) → Catalan (ca)
- English (en) → Chinese (traditional) (zt)
- English (en) → Chinese (zh)
- English (en) → Czech (cs)
- English (en) → Danish (da)
- English (en) → Dutch (nl)
- English (en) → Esperanto (eo)
- English (en) → Estonian (et)
- English (en) → Finnish (fi)
- English (en) → French (fr)
- English (en) → Galician (gl)
- English (en) → German (de)
- English (en) → Greek (el)
- English (en) → Hebrew (he)
- English (en) → Hindi (hi)
- English (en) → Hungarian (hu)
- English (en) → Indonesian (id)
- English (en) → Irish (ga)
- English (en) → Italian (it)
- English (en) → Japanese (ja)
- English (en) → Korean (ko)
- English (en) → Kyrgyz (ky)
- English (en) → Latvian (lv)
- English (en) → Lithuanian (lt)
- English (en) → Malay (ms)
- English (en) → Norwegian (nb)
- English (en) → Persian (fa)
- English (en) → Polish (pl)
- English (en) → Portuguese (Brazil) (pb)
- English (en) → Portuguese (pt)
- English (en) → Romanian (ro)
- English (en) → Russian (ru)
- English (en) → Slovak (sk)
- English (en) → Slovenian (sl)
- English (en) → Spanish (es)
- English (en) → Swedish (sv)
- English (en) → Tagalog (tl)
- English (en) → Thai (th)
- English (en) → Turkish (tr)
- English (en) → Ukranian (uk)
- English (en) → Urdu (ur)
- Esperanto (eo) → English (en)
- Estonian (et) → English (en)
- Finnish (fi) → English (en)
- French (fr) → English (en)
- Galician (gl) → English (en)
- German (de) → English (en)
- Greek (el) → English (en)
- Hebrew (he) → English (en)
- Hindi (hi) → English (en)
- Hungarian (hu) → English (en)
- Indonesian (id) → English (en)
- Irish (ga) → English (en)
- Italian (it) → English (en)
- Japanese (ja) → English (en)
- Korean (ko) → English (en)
- Kyrgyz (ky) → English (en)
- Latvian (lv) → English (en)
- Lithuanian (lt) → English (en)
- Malay (ms) → English (en)
- Norwegian (nb) → English (en)
- Persian (fa) → English (en)
- Polish (pl) → English (en)
- Portuguese (Brazil) (pb) → English (en)
- Portuguese (pt) → English (en)
- Portuguese (pt) → Spanish (es)
- Romanian (ro) → English (en)
- Russian (ru) → English (en)
- Slovak (sk) → English (en)
- Slovenian (sl) → English (en)
- Spanish (es) → English (en)
- Spanish (es) → Portuguese (pt)
- Swedish (sv) → English (en)
- Tagalog (tl) → English (en)
- Thai (th) → English (en)
- Turkish (tr) → English (en)
- Ukrainian (uk) → English (en)
- Urdu (ur) → English (en)
- Total pairs listed: 96

## Usage
```bash
python srt_translate_offline.py 6_English.srt 6_Hungarian.srt --from en --to hu --models ./models --preserve-tags
```

- `--preserve-tags`: keeps simple HTML-like tags such as `<i>`, `<b>`, `<u>`, `<br>`.
- Timing entries remain unchanged.

## Glossary Support
- Optional enforced translations can be listed in a UTF-8 text file using `source=target` pairs, one per line (see `glossary.txt` for an example).
- Pass the file path via `--glossary`. If omitted, the script automatically looks for `glossary.txt` in the working directory.
- Empty lines and lines starting with `#` are ignored. Longer source phrases are matched before shorter ones.
