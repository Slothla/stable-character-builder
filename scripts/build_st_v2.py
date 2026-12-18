#!/usr/bin/env python3
"""Assemble a SillyTavern Character Card V2 JSON from plain-text card files.

Usage:
  python scripts/build_st_v2.py --dir <card_dir> --name "<Character Name>" --out <card.json>
  python scripts/build_st_v2.py --apd 01.txt --ed 02.txt --scenario 03.txt \
      --intro 04.txt --greeting 05.txt --name "<Character Name>" --out card.json

--dir picks files whose names contain 01..05 plus APD / ED / Scenario / Intro / Greeting
(case-insensitive), so both `01_APD.txt` and `Name_01_APD_v1.txt` work. Explicit file
arguments override --dir. Files named 05 ... Greeting with an extra suffix
(for example `_alt1`) become alternate greetings when passed with --alt-greeting.

Mapping (references/st-v2-adapter.md):
  APD -> description, ED -> system_prompt (after {{original}} unless --no-original),
  Scenario -> scenario, Greeting -> first_mes, Intro -> creator_notes,
  personality and mes_example stay empty. 06 Notes and 07 State are never included.

Standard library only. Exit code 1 on errors; warnings do not fail the build.
"""
import argparse
import json
import re
import sys
from pathlib import Path

SLOTS = {
    "apd": ("01", "apd"),
    "ed": ("02", "ed"),
    "scenario": ("03", "scenario"),
    "intro": ("04", "intro"),
    "greeting": ("05", "greeting"),
}
REQUIRED_DATA = [
    "name", "description", "personality", "scenario", "first_mes", "mes_example",
    "creator_notes", "system_prompt", "post_history_instructions",
    "alternate_greetings", "tags", "creator", "character_version", "extensions",
]
KNOWN_MACROS = {"user", "char", "original", "trim", "noop"}


def read_text(path):
    return Path(path).read_text(encoding="utf-8-sig").strip("\n").rstrip()


def find_in_dir(folder, number, word):
    hits = []
    for p in sorted(Path(folder).iterdir()):
        if not p.is_file() or p.suffix.lower() not in (".txt", ".md"):
            continue
        stem = p.stem.lower()
        tokens = re.split(r"[^0-9a-z]+", stem)
        if number in tokens and word in tokens:
            hits.append(p)
    return hits


def collect(args):
    paths, errors = {}, []
    for key, (number, word) in SLOTS.items():
        explicit = getattr(args, key)
        if explicit:
            paths[key] = Path(explicit)
            continue
        if args.dir:
            hits = find_in_dir(args.dir, number, word)
            # prefer the shortest name: the main file, not an _alt or _EN variant
            hits.sort(key=lambda p: len(p.name))
            if hits:
                paths[key] = hits[0]
                if len(hits) > 1:
                    print(f"note: several {number} {word} files; using {hits[0].name}", file=sys.stderr)
    for key in ("apd", "ed", "greeting"):
        if key not in paths:
            errors.append(f"missing {SLOTS[key][0]} {SLOTS[key][1]} file")
    for key, p in paths.items():
        if not p.is_file():
            errors.append(f"not a file: {p}")
    return paths, errors


def lint(fields):
    warnings = []
    for key in ("description", "system_prompt", "scenario", "first_mes"):
        text = fields.get(key, "")
        if "<!--" in text:
            warnings.append(f"{key}: HTML comment found; on SillyTavern carry hidden state in a "
                            f"<details data-sloth-state=\"1\"> block instead (st-v2-adapter.md §4)")
        if re.search(r"<!--\s*VISUAL", text):
            warnings.append(f"{key}: OurDream image footer found; drop it unless the user wants it")
        for macro in re.findall(r"\{\{\s*([A-Za-z_]+)", text):
            if macro.lower() not in KNOWN_MACROS:
                warnings.append(f"{key}: macro {{{{{macro}}}}} is not a plain SillyTavern name macro; check it")
    if not fields.get("scenario"):
        warnings.append("scenario is empty")
    if not fields.get("creator_notes"):
        warnings.append("creator_notes is empty (no Intro supplied)")
    return warnings


def build(args):
    paths, errors = collect(args)
    if errors:
        return None, errors, []
    text = {k: read_text(p) for k, p in paths.items()}
    ed = text["ed"]
    description = text["apd"]
    if args.ed_in_description:
        description = description + "\n\n" + ed
        system_prompt = ""
    else:
        system_prompt = ed if args.no_original else "{{original}}\n\n" + ed
    post_history = read_text(args.post_history) if args.post_history else ""
    alternates = [read_text(p) for p in (args.alt_greeting or [])]
    tags = [t.strip() for t in (args.tags or "").split(",") if t.strip()]
    data = {
        "name": args.name,
        "description": description,
        "personality": "",
        "scenario": text.get("scenario", ""),
        "first_mes": text["greeting"],
        "mes_example": "",
        "creator_notes": text.get("intro", ""),
        "system_prompt": system_prompt,
        "post_history_instructions": post_history,
        "alternate_greetings": alternates,
        "tags": tags,
        "creator": args.creator or "",
        "character_version": args.version or "",
        "extensions": {},
    }
    card = {
        "spec": "chara_card_v2",
        "spec_version": "2.0",
        "data": data,
        # V1 mirror fields: older importers read these; SillyTavern prefers `data`.
        "name": data["name"],
        "description": data["description"],
        "personality": data["personality"],
        "scenario": data["scenario"],
        "first_mes": data["first_mes"],
        "mes_example": data["mes_example"],
    }
    missing = [k for k in REQUIRED_DATA if k not in data]
    if missing:
        errors.append("missing V2 fields: " + ", ".join(missing))
    if not data["name"].strip():
        errors.append("--name is empty")
    warnings = lint(data)
    return card, errors, warnings


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dir")
    for key in SLOTS:
        ap.add_argument(f"--{key}")
    ap.add_argument("--alt-greeting", action="append")
    ap.add_argument("--post-history", help="short reminder text for post_history_instructions (optional)")
    ap.add_argument("--name", required=True)
    ap.add_argument("--creator")
    ap.add_argument("--version")
    ap.add_argument("--tags", help="comma-separated")
    ap.add_argument("--no-original", action="store_true", help="do not keep the user's main prompt via {{original}}")
    ap.add_argument("--ed-in-description", action="store_true",
                    help="fallback: append ED to description and leave system_prompt empty")
    ap.add_argument("--out", required=True)
    args = ap.parse_args(argv)

    card, errors, warnings = build(args)
    for w in warnings:
        print("warning: " + w, file=sys.stderr)
    if errors:
        for e in errors:
            print("error: " + e, file=sys.stderr)
        return 1
    out = json.dumps(card, ensure_ascii=False, indent=2)
    json.loads(out)  # round-trip check
    Path(args.out).write_text(out + "\n", encoding="utf-8")
    print(f"ok: wrote {args.out} ({len(out)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
