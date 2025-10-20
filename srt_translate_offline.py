#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import argparse
import re
import sys
from pathlib import Path

def parse_args():
    p = argparse.ArgumentParser(description="Offline SRT translator with Argos Translate")
    p.add_argument("input", type=Path, help="Input .srt")
    p.add_argument("output", type=Path, help="Output .srt (Hungarian)")
    p.add_argument("--from", dest="lang_from", default="en", help="Source language code (e.g. en)")
    p.add_argument("--to", dest="lang_to", default="hu", help="Target language code (e.g. hu)")
    p.add_argument("--models", type=Path, default=None, help="Directory with local .argosmodel files (optional)")
    p.add_argument("--preserve-tags", action="store_true", help="Preserve HTML-like tags (e.g. <i>)")
    return p.parse_args()

def ensure_argos():
    try:
        import argostranslate.package  # noqa: F401
        import argostranslate.translate  # noqa: F401
    except Exception:
        print("Error: 'argostranslate' is not installed. Install with: pip install argostranslate", file=sys.stderr)
        raise

def install_local_models(models_dir: Path):
    if not models_dir or not models_dir.exists():
        return
    import argostranslate.package as argos_package
    for pkg in sorted(models_dir.glob("*.argosmodel")):
        try:
            print(f"Installing: {pkg.name}")
            argos_package.install_from_path(str(pkg))
        except Exception as e:
            print(f"Warning: Failed to install {pkg.name}: {e}", file=sys.stderr)

def get_translator(src: str, dst: str):
    import argostranslate.translate as argos_translate
    argos_translate.load_installed_languages()
    installed = argos_translate.get_installed_languages()
    lang_from = next((l for l in installed if l.code == src), None)
    lang_to = next((l for l in installed if l.code == dst), None)
    if not lang_from or not lang_to:
        raise RuntimeError(f"Missing language package. Install the {src}->{dst} Argos Translate model.")
    translator = lang_from.get_translation(lang_to)
    if translator is None:
        raise RuntimeError(f"No {src}->{dst} translator available. Install the appropriate model.")
    return translator

def iter_srt_blocks(srt_text: str):
    pattern = re.compile(r"(\d+)\s*\n([\d:,]+\s*-->\s*[\d:,]+)\s*\n(.*?)(?=\n\d+\s*\n|$)", re.DOTALL)
    for m in pattern.finditer(srt_text):
        idx = m.group(1).strip()
        timing = m.group(2).strip()
        text = m.group(3).strip()
        yield idx, timing, text

def preserve_inline_tags(s: str) -> str:
    replacements = {
        "<i>": "⟨I_OPEN⟩",
        "</i>": "⟨I_CLOSE⟩",
        "<b>": "⟨B_OPEN⟩",
        "</b>": "⟨B_CLOSE⟩",
        "<u>": "⟨U_OPEN⟩",
        "</u>": "⟨U_CLOSE⟩",
        "<br>": "⟨BR⟩",
        "<br/>": "⟨BR⟩",
        "<br />": "⟨BR⟩",
    }
    for k, v in replacements.items():
        s = s.replace(k, v)
    return s

def restore_inline_tags(s: str) -> str:
    replacements = {
        "⟨I_OPEN⟩": "<i>",
        "⟨I_CLOSE⟩": "</i>",
        "⟨B_OPEN⟩": "<b>",
        "⟨B_CLOSE⟩": "</b>",
        "⟨U_OPEN⟩": "<u>",
        "⟨U_CLOSE⟩": "</u>",
        "⟨BR⟩": "<br />",
    }
    for k, v in replacements.items():
        s = s.replace(k, v)
    return s

def translate_block_text(translator, text: str, keep_tags: bool) -> str:
    lines = text.splitlines()
    out_lines = []
    for line in lines:
        src_line = line.strip()
        if not src_line:
            out_lines.append("")
            continue
        if keep_tags:
            pre = preserve_inline_tags(src_line)
            translated = translator.translate(pre)
            out_lines.append(restore_inline_tags(translated))
        else:
            out_lines.append(translator.translate(src_line))
    return "\n".join(out_lines)

def main():
    args = parse_args()
    ensure_argos()
    if args.models:
        install_local_models(args.models)
    translator = get_translator(args.lang_from, args.lang_to)
    srt_text = args.input.read_text(encoding="utf-8", errors="ignore")
    out_blocks = []
    for idx, timing, text in iter_srt_blocks(srt_text):
        hu_text = translate_block_text(translator, text, keep_tags=args.preserve_tags)
        out_blocks.append(f"{idx}\n{timing}\n{hu_text}\n")
    args.output.write_text("\n".join(out_blocks), encoding="utf-8")
    print(f"Done: {args.output}")

if __name__ == "__main__":
    main()
