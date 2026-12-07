#!/usr/bin/env python3
"""Static lint for OurDream 07 State import codes (not a runtime test).

Usage: python check_tracker_07.py 07_State.txt [--notes 06_Notes.txt] [--json]

07 holds only the import code (one line or pretty-printed JSON), so the user
can copy the whole file into the Import box. The installer instructions must be
included in the delivery chat message, with a matching backup in 06 Notes.
Pass --notes to compare the 06 field table with the JSON. Threshold bands are
not importable: set them in the OD UI.
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from typing import Any

TYPES = {"text", "enum", "multi_enum", "meter", "counter", "boolean", "time"}
KEY = re.compile(r"^[a-z][a-z0-9_]*$")
TIME = re.compile(r"^([01]\d|2[0-3]):[0-5]\d$")
LABEL = re.compile(r"\{([^{}]+)\}")
SECTION = re.compile(r"^(?:FIELD|字段)\s*(\d+)\s*$", re.I | re.M)
AFTER = re.compile(r"(?m)^\s*(?:After import|导入后)\s*[:：]")
SEVERITY = {"ERROR", "WARN", "INFO"}


def inspect_text(text: str, notes: str | None = None) -> list[dict[str, str]]:
    findings: list[dict[str, str]] = []

    def add(level: str, msg: str, where: str = "07") -> None:
        assert level in SEVERITY
        findings.append({"level": level, "where": where, "message": msg})

    # Parse the entire file as one JSON object. The key order is not a schema
    # constraint: `ourdreamTracker` may appear anywhere in the object.
    # UTF-8 BOM is tolerated by the linter, but the plain-text Import box may
    # behave differently when it receives a pasted BOM character.
    body = text.strip()
    if body.startswith("\ufeff"):
        body = body[1:].strip()
        add("WARN", "UTF-8 BOM was ignored by the checker; save 07 as UTF-8 without BOM for the safest copy-and-paste import")
    if not body.startswith("{"):
        add("ERROR", "07 must hold only the import code (the file starts with other text). Move setup instructions to the delivery chat and 06 Notes")
        return findings
    try:
        raw, end = json.JSONDecoder().raw_decode(body)
    except json.JSONDecodeError as exc:
        add("ERROR", f"Import JSON cannot parse: {exc.msg} (line {exc.lineno}, column {exc.colno})")
        return findings
    if body[end:].strip():
        add("ERROR", "07 must hold only the import code: text after the code would be copied with it and the Import box rejects anything but JSON")
    if not isinstance(raw, dict):
        add("ERROR", "Top-level payload must be an object")
        return findings
    if type(raw.get("ourdreamTracker")) is not int or raw.get("ourdreamTracker") != 1:
        add("ERROR", 'Top-level "ourdreamTracker" must be integer 1')
    fields = raw.get("fields")
    if not isinstance(fields, list) or not fields:
        add("ERROR", 'Top-level "fields" must be a nonempty array')
        return findings
    if "instructions" in raw and not isinstance(raw["instructions"], str):
        add("ERROR", '"instructions" must be a string')
    if "userEditable" in raw and type(raw["userEditable"]) is not bool:
        add("ERROR", '"userEditable" must be true/false')
    known = {}
    names = {}
    for n, field in enumerate(fields, 1):
        ref = f"field {n}"
        if not isinstance(field, dict):
            add("ERROR", "Field must be an object", ref)
            continue
        key, label, typ = field.get("key"), field.get("label"), field.get("type")
        if not isinstance(key, str) or not KEY.fullmatch(key):
            add("ERROR", f"Invalid key {key!r}; use lowercase letters, digits, underscores, starting with a letter", ref)
        elif key in known:
            add("ERROR", f"Duplicate key {key!r} (already in field {known[key]})", ref)
        else:
            known[key] = n
        if not isinstance(label, str) or not label.strip():
            add("ERROR", "Missing/non-text label", ref)
        elif label in names:
            add("ERROR", f"Duplicate label {label!r} prevents unambiguous {{Label}} interpolation", ref)
        else:
            names[label] = n
        if typ not in TYPES:
            add("ERROR", f"Unsupported type {typ!r}", ref)
            continue
        for flag in ("visible", "volatile"):
            if flag in field and type(field[flag]) is not bool:
                add("ERROR", f"{flag} must be true/false", ref)
        if "evidence" in field and field["evidence"] not in ("user", "character"):
            add("ERROR", "evidence must be 'user' or 'character' (omit for Both)", ref)
        if "guidance" in field:
            if not isinstance(field["guidance"], str):
                add("ERROR", "guidance must be text", ref)
            elif len(field["guidance"]) > 4000:
                add("ERROR", f"guidance exceeds 4000 chars: {len(field['guidance'])}", ref)
        if "initial" not in field:
            add("ERROR", "Missing initial value", ref)
            continue
        init = field["initial"]
        if typ == "text":
            if not isinstance(init, str):
                add("ERROR", "Text initial must be a string", ref)
            elif not init:
                add("WARN", "Blank initial may be injected as an empty line", ref)
            limit = field.get("maxLength", 100)
            if type(limit) is not int or not 1 <= limit <= 400:
                add("ERROR", "Text maxLength must be an integer between 1 and 400", ref)
            elif isinstance(init, str) and len(init) > limit:
                add("ERROR", f"Text initial exceeds maxLength {limit}", ref)
        elif typ in ("enum", "multi_enum"):
            options = field.get("options")
            if not isinstance(options, list) or not options or any(not isinstance(v, str) or not v for v in options):
                add("ERROR", "Options must be a nonempty list of text values", ref)
            elif len(set(options)) != len(options):
                add("ERROR", "Duplicate enum option", ref)
            if typ == "enum" and (not isinstance(init, str) or (isinstance(options, list) and init not in options)):
                add("ERROR", "Enum initial must be one of its options", ref)
            if typ == "multi_enum" and (not isinstance(init, list) or (isinstance(options, list) and any(x not in options for x in init))):
                add("ERROR", "Multi-enum initial must be an array of listed options", ref)
        elif typ in ("counter", "meter"):
            if type(init) not in (int, float) or init < 0:
                add("ERROR", "Number/Meter initial must be a nonnegative number", ref)
            if typ == "meter":
                lo, hi = field.get("min", 0), field.get("max")
                if type(lo) not in (int, float) or lo < 0 or type(hi) not in (int, float) or hi <= lo:
                    add("ERROR", "Meter needs nonnegative min and a greater max", ref)
                elif type(init) in (int, float) and not lo <= init <= hi:
                    add("ERROR", "Meter initial is outside min/max", ref)
                if field.get("color", "pink") not in ("pink", "red", "green", "purple"):
                    add("ERROR", "Meter color must be pink/red/green/purple (pink normally omitted)", ref)
            if typ == "counter" and "max" in field:
                mx = field["max"]
                if type(mx) not in (int, float) or mx < 0 or (type(init) in (int, float) and init > mx):
                    add("ERROR", "Counter max must be >= initial and nonnegative", ref)
        elif typ == "boolean" and type(init) is not bool:
            add("ERROR", "Yes/No initial must be true/false", ref)
        elif typ == "time" and (not isinstance(init, str) or not TIME.fullmatch(init)):
            add("ERROR", 'Time initial must be "HH:MM" on a 24-hour clock', ref)
        if "derived" not in field and ("guidance" not in field or not field.get("guidance")):
            add("WARN", "AI-updated field has no guidance; tracker model may invent a value", ref)
        if "derived" in field and "guidance" in field:
            add("WARN", "Computed field includes guidance; UI may ignore it", ref)

    # Resolve references after all fields and labels are indexed.
    field_by_key = {f.get("key"): f for f in fields if isinstance(f, dict) and isinstance(f.get("key"), str)}
    for n, field in enumerate(fields, 1):
        if not isinstance(field, dict):
            continue
        ref, own = f"field {n}", field.get("key")
        derived = field.get("derived")
        if derived is not None:
            if not isinstance(derived, dict):
                add("ERROR", "derived must be an object", ref)
            elif derived.get("kind") == "threshold":
                add("ERROR", '"kind":"threshold" is stripped by OD Import; import as plain Text and configure bands manually in After import', ref)
            elif derived.get("kind") == "template":
                if field.get("type") != "text":
                    add("ERROR", "Template-derived field must be Text", ref)
                pattern = derived.get("pattern")
                if not isinstance(pattern, str):
                    add("ERROR", "Template pattern must be a string", ref)
                else:
                    for label in LABEL.findall(pattern):
                        if label not in names:
                            add("ERROR", f"Template refers to missing label {{{label}}}", ref)
                        if label == field.get("label"):
                            add("ERROR", "Template refers to its own label", ref)
            elif derived.get("kind") == "accumulate":
                if field.get("type") not in ("counter", "meter"):
                    add("ERROR", "Accumulate target must be Number or Meter", ref)
                sources = derived.get("from")
                if not isinstance(sources, list) or not sources or any(not isinstance(v, str) for v in sources):
                    add("ERROR", "Accumulate from must be a nonempty array of source keys", ref)
                else:
                    for source in sources:
                        if source not in field_by_key:
                            add("ERROR", f"Accumulate source key {source!r} not found", ref)
                        elif field_by_key[source].get("type") not in ("counter", "meter"):
                            add("ERROR", f"Accumulate source {source!r} is not numeric", ref)
                        if source == own:
                            add("ERROR", "Accumulate field cannot source itself", ref)
            else:
                add("ERROR", f"Unsupported derived kind {derived.get('kind')!r}", ref)
        rollover = field.get("rollover")
        if rollover is not None:
            if field.get("type") not in ("counter", "meter") or not isinstance(rollover, dict):
                add("ERROR", "rollover belongs to a Number or Meter and must be an object", ref)
            elif "carryTo" in rollover:
                # Always validate the target, even if the source is a Meter.
                # The UI exposes this operation for Number fields; Meter
                # support is uncertain, but that cannot excuse a bad target.
                dest = rollover["carryTo"]
                if not isinstance(dest, str) or dest not in field_by_key or field_by_key[dest].get("type") != "counter":
                    add("ERROR", f"rollover carryTo {dest!r} must point to an existing Number", ref)
                if dest == own:
                    add("ERROR", "rollover carryTo must not point to itself", ref)
                if field.get("type") == "meter":
                    add("WARN", "carryTo on a Meter is untested; the editor offers 'add 1 to' on Number fields", ref)

    if notes is None:
        add("WARN", "No 06 Notes supplied: cannot verify the field table or After import setup; the delivery message must give installation steps and 06 must retain a copy")
        return findings
    notes_text = notes
    m_after = AFTER.search(notes_text)
    tail = notes_text[m_after.end():] if m_after else ""
    table = list(SECTION.finditer(notes_text))
    if table:
        if len(table) != len(fields):
            add("ERROR", f"Field table contains {len(table)} blocks; import code has {len(fields)} fields", "06 table")

        # A field block ends at the next FIELD heading or the setup section's
        # global settings. This avoids treating text in After import as field data.
        stops = [m.start() for m in re.finditer(
            r"(?im)^\s*(?:Tracking instructions|Reader can edit state|After import|导入后)\s*[:：]", notes_text)]

        def line_value(chunk: str, title: str) -> str | None:
            # Stay on the title's own line: '\s' would run into the next line
            # when the value is empty or written below the title.
            m = re.search(rf"(?im)^[ \t]*{re.escape(title)}[ \t]*[:：][ \t]*(.*?)[ \t]*$", chunk)
            return m.group(1).strip() if m else None

        def block_value(chunk: str, title: str) -> str | None:
            # A long value (Update rules) may continue over the following lines
            # until the next table setting such as 'Reads from:'.
            lines = chunk.splitlines()
            for i, line in enumerate(lines):
                m = re.match(rf"(?i)^[ \t]*{re.escape(title)}[ \t]*[:：][ \t]*(.*)$", line)
                if not m:
                    continue
                parts = [m.group(1)]
                for nxt in lines[i + 1:]:
                    if re.match(r"(?i)^[ \t]*(Reads from|Resets every turn|Reader sees value|Computed|Name|Key|Type|Start|Options|Allow multiple|Min|Max|Max chars|Color|When it fills up|Tracking instructions|Reader can edit state|After import|导入后)[ \t]*[:：]", nxt):
                        break
                    if re.match(r"(?i)^[ \t]*(FIELD|字段)[ \t]*\d+[ \t]*$", nxt):
                        break
                    parts.append(nxt)
                return "\n".join(parts).strip()
            return None

        def normalized_type(value: str) -> str | None:
            val = re.sub(r"[\s_\-/()]+", "", value.casefold())
            return {
                "text": "text", "number": "counter", "counter": "counter",
                "meter": "meter", "time": "time", "yesno": "boolean",
                "boolean": "boolean", "option": "option", "enum": "enum",
                "multienum": "multi_enum", "optionmultiple": "multi_enum",
                "multichoice": "multi_enum"
            }.get(val)

        def yes_no(value: str) -> bool | None:
            val = value.strip().casefold()
            if val in ("on", "true", "yes", "是", "开", "显示"):
                return True
            if val in ("off", "false", "no", "否", "关", "隐藏"):
                return False
            return None

        def start_matches(value: str, actual: Any) -> bool:
            value = value.strip()
            try:
                parsed = json.loads(value)
            except (ValueError, TypeError):
                parsed = value
            if parsed == actual and type(parsed) is type(actual):
                return True
            if isinstance(actual, str):
                return value.strip('\"\'') == actual
            if isinstance(actual, bool):
                v = yes_no(value)
                return v is not None and v is actual
            if isinstance(actual, (int, float)) and not isinstance(actual, bool):
                try:
                    return float(value) == actual
                except ValueError:
                    return False
            if isinstance(actual, list) and all(isinstance(v, str) for v in actual):
                return [v.strip() for v in value.split(",") if v.strip()] == actual
            return False

        for i, match in enumerate(table):
            index = i + 1
            if int(match.group(1)) != index:
                add("ERROR", f"FIELD block #{index} is numbered {match.group(1)}; table must follow JSON field order", "06 table")
            if i >= len(fields) or not isinstance(fields[i], dict):
                continue
            right = table[i + 1].start() if i + 1 < len(table) else len(notes_text)
            right = min([right, *(x for x in stops if match.end() < x < right)])
            chunk = notes_text[match.end():right]
            f = fields[i]
            for title, key in (("Name", "label"), ("Key", "key")):
                v = line_value(chunk, title)
                if v is None or not v:
                    add("ERROR", f"FIELD {index}: missing {title} in 06 table", "06 table")
                elif v != str(f.get(key, "")):
                    add("ERROR", f"FIELD {index}: {title} disagrees with JSON {key}", "06 table")
            v = line_value(chunk, "Type")
            if v is None:
                add("ERROR", f"FIELD {index}: missing Type in 06 table", "06 table")
            else:
                k = normalized_type(v)
                expected = f.get("type")
                if k is None or (k != expected and not (k == "option" and expected in ("enum", "multi_enum"))):
                    add("ERROR", f"FIELD {index}: Type {v!r} disagrees with JSON type {expected!r}", "06 table")
            v = line_value(chunk, "Start")
            if v is None or v == "":
                add("ERROR", f"FIELD {index}: missing Start in 06 table", "06 table")
            elif not start_matches(v, f.get("initial")):
                add("ERROR", f"FIELD {index}: Start {v!r} disagrees with JSON initial {f.get('initial')!r}", "06 table")

            # Verify optional UI settings when the author includes them.
            for name, expected in (("Resets every turn", f.get("volatile", False)),
                                   ("Reader sees value", f.get("visible"))):
                v = line_value(chunk, name)
                if v is not None and expected is not None:
                    parsed = yes_no(v)
                    if parsed is None or parsed is not expected:
                        add("ERROR", f"FIELD {index}: {name} {v!r} disagrees with JSON", "06 table")
            # Option lists and numerical bounds are not cosmetic: a wrong
            # option or bound changes the meaning of the imported state.
            if f.get("type") in ("enum", "multi_enum"):
                v_options = line_value(chunk, "Options")
                if v_options is None:
                    add("ERROR", f"FIELD {index}: missing Options in 06 table", "06 table")
                else:
                    try:
                        parsed_options = json.loads(v_options) if v_options.startswith("[") else [x.strip() for x in v_options.split(",") if x.strip()]
                    except ValueError:
                        parsed_options = None
                    if parsed_options != f.get("options"):
                        add("ERROR", f"FIELD {index}: Options disagree with JSON", "06 table")
            if f.get("type") == "meter":
                for k in ("Min", "Max"):
                    if line_value(chunk, k) is None:
                        add("ERROR", f"FIELD {index}: missing Meter {k} in 06 table", "06 table")
            if f.get("type") == "counter" and "max" in f and line_value(chunk, "Max") is None:
                add("ERROR", f"FIELD {index}: missing Number Max in 06 table", "06 table")
            if f.get("type") == "text" and "maxLength" in f and line_value(chunk, "Max chars") is None:
                add("ERROR", f"FIELD {index}: missing Max chars in 06 table", "06 table")
            v = line_value(chunk, "Allow multiple")
            if v is not None and f.get("type") in ("enum", "multi_enum"):
                parsed = yes_no(v)
                if parsed is None or parsed != (f["type"] == "multi_enum"):
                    add("ERROR", f"FIELD {index}: Allow multiple disagrees with JSON type", "06 table")
            v = line_value(chunk, "Reads from")
            if v is not None:
                actual = {"user": "user message", "character": "character reply", None: "both"}.get(f.get("evidence"))
                if v.casefold() not in ({"user message", "user"} if actual == "user message" else
                                         {"character reply", "character"} if actual == "character reply" else {"both"}):
                    add("ERROR", f"FIELD {index}: Reads from disagrees with JSON evidence", "06 table")
            v = line_value(chunk, "Max chars")
            if v is not None and f.get("type") == "text":
                if v != str(f.get("maxLength", 100)):
                    add("ERROR", f"FIELD {index}: Max chars disagrees with JSON maxLength", "06 table")
            for label, json_key in (("Min", "min"), ("Max", "max")):
                v = line_value(chunk, label)
                if v is not None and json_key in f and not start_matches(v, f[json_key]):
                    add("ERROR", f"FIELD {index}: {label} disagrees with JSON {json_key}", "06 table")
            v = block_value(chunk, "Update rules")
            if v is not None and isinstance(f.get("guidance"), str) and v:
                if re.sub(r"\s+", " ", v).strip() != re.sub(r"\s+", " ", f["guidance"]).strip():
                    add("ERROR", f"FIELD {index}: Update rules disagrees with JSON guidance", "06 table")
    else:
        add("WARN", "06 Notes has no FIELD 1/2 table for 07; keep a readable backup in 06", "06")

    # Import cannot restore OD's Set from a number threshold configuration.
    stage_fields = [f for f in fields if isinstance(f, dict) and f.get("type") == "text"
                    and str(f.get("guidance", "")).strip().casefold().rstrip(".") == "keep the current value"
                    and re.search(r"stage|phase|阶段|阶段名", str(f.get("label", "")), re.I)]
    for field in stage_fields:
        if not tail or field.get("label", "") not in tail:
            add("WARN", f"Possible manual threshold stage {field.get('label')!r}: After import should name it, its numeric source and bands")

    # Parse the source named in each manual threshold setup as a complete
    # field name; never infer source from substring matches. This both
    # rejects unknown sources and fixes Trust vs Trust Gain false positives.
    steps = re.split(r"(?m)(?=^\s*\d+[.)]\s+)", tail)
    by_label = {f.get("label"): f for f in fields if isinstance(f, dict) and isinstance(f.get("label"), str)}
    by_key = {f.get("key"): f for f in fields if isinstance(f, dict) and isinstance(f.get("key"), str)}
    for step in steps:
        if not re.search(r"(?i)\bSet\s+from\s+a\s+number\b", step):
            continue
        m = re.search(r"(?i)\b(?:Set\s+from|source(?:\s+field)?)\s*[:=]\s*([^;\r\n\u2192]+)", step)
        if m is None:
            m = re.search(r"(?i)\bfrom\s+(?!a\s+number\b)([^;\r\n\u2192]+)", step)
        if m is None:
            add("ERROR", "After import: Set from a number has no named source field", "06 After import")
            continue
        source = re.split(r"\s*(?:->|,|\(|\.|\s+with\s+bands?\b|\s+Add\s+band\b)", m.group(1).strip(), maxsplit=1, flags=re.I)[0].strip()
        if not source:
            add("ERROR", "After import: Set from a number has no named source field", "06 After import")
            continue
        field = by_label.get(source) or by_key.get(source)
        if field is None:
            add("ERROR", f"After import uses unknown Set from a number source {source!r}; no field has that exact label/key", "06 After import")
        elif field.get("derived") is not None:
            add("ERROR", f"After import sets a threshold from computed field {source!r}; the editor does not offer computed fields as a Set from a number source", "06 After import")
        elif field.get("type") not in ("counter", "meter"):
            add("ERROR", f"After import sets a threshold from nonnumeric field {source!r}", "06 After import")
    if not tail:
        add("WARN", "06 Notes has no After import steps: the user needs at least the save step (the panel does not save on its own)", "06")
    elif not re.search(r"(?i)save|保存", tail):
        add("WARN", "After import has no save step; the import is lost unless the card is saved", "06")
    if re.search(r"(?i)(?:Import with|导入方式)\s*[:：]\s*Add to existing fields", notes_text):
        if not tail or "Tracking instructions" not in tail:
            add("WARN", "Add to existing fields ignores global instructions; After import should mention setting them")
        if raw.get("userEditable") is True and (not tail or "Reader can edit state" not in tail):
            add("WARN", "Add import ignores userEditable; After import should mention reader-edit setting")
    return findings


def inspect_file(path: Path, notes: Path | None = None) -> list[dict[str, str]]:
    try:
        notes_text = notes.read_text(encoding="utf-8") if notes else None
        return inspect_text(path.read_text(encoding="utf-8"), notes_text)
    except OSError as exc:
        return [{"level": "ERROR", "where": "07", "message": str(exc)}]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("path", type=Path, help="07 State TXT holding only the import code (one line or pretty-printed)")
    ap.add_argument("--notes", type=Path, help="06 Notes TXT with the 07 field table and After import steps")
    ap.add_argument("--json", action="store_true", help="Print structured findings")
    args = ap.parse_args()
    findings = inspect_file(args.path, args.notes)
    errors = sum(x["level"] == "ERROR" for x in findings)
    if args.json:
        print(json.dumps({"errors": errors, "findings": findings}, ensure_ascii=False, indent=2))
    else:
        for finding in findings:
            print(f'[{finding["level"]}] {finding["where"]}: {finding["message"]}')
        print(f"07 static lint: {errors} error(s); {len(findings)-errors} other finding(s). Runtime/Import not tested.")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
