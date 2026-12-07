#!/usr/bin/env python3
"""Regression tests for the optional OurDream 07 TXT checker."""
import json
import unittest
from check_tracker_07 import inspect_text


def field(key, label, kind, initial, **kwargs):
    return {"key": key, "label": label, "type": kind, "initial": initial, **kwargs}


GAIN = field("trust_gain", "Trust Gain", "counter", 0, volatile=True,
             guidance="1 when a promise is kept, else 0.")
TOTAL = field("trust", "Trust", "meter", 0, min=0, max=10,
              derived={"kind": "accumulate", "from": ["trust_gain"]})
PLAIN = field("plain", "Plain", "counter", 0, guidance="Update only for events.")
STAGE = field("stage", "Stage", "text", "Wary", guidance="Keep the current value.")


def table(fields):
    def text_value(value):
        if isinstance(value, bool):
            return "On" if value else "Off"
        return json.dumps(value, ensure_ascii=False) if isinstance(value, list) else str(value)
    ui = {"text": "Text", "counter": "Number", "meter": "Meter",
          "boolean": "Yes/No", "enum": "Option", "multi_enum": "Option", "time": "Time"}
    def panel_specific(f):
        lines = []
        if f['type'] == "meter":
            lines += ["Min: " + str(f.get('min', 0)), "Max: " + str(f['max'])]
        if f['type'] == "counter" and 'max' in f:
            lines.append("Max: " + str(f['max']))
        if f['type'] == "text" and 'maxLength' in f:
            lines.append("Max chars: " + str(f['maxLength']))
        if f['type'] in ('enum', 'multi_enum'):
            lines.append("Options: " + json.dumps(f['options'], ensure_ascii=False))
            lines.append("Allow multiple: " + ('On' if f['type'] == 'multi_enum' else 'Off'))
        return ("\n".join(lines) + "\n") if lines else ""
    return "\n".join(
        f"FIELD {i}\nName: {f['label']}\nKey: {f['key']}\n"
        f"Type: {ui[f['type']]}\nStart: {text_value(f['initial'])}\n" + panel_specific(f)
        for i, f in enumerate(fields, 1))


def lint(fields, after="After import:\n1. Save changes."):
    code = json.dumps({"ourdreamTracker": 1, "fields": fields,
                       "instructions": "Keep values unless rules change them."},
                      ensure_ascii=False, separators=(",", ":"))
    notes = "## 07 Setup\nImport with: Replace current tracker\n\n" + table(fields) + "\n" + after
    return inspect_text(code + "\n", notes)


def errors(items):
    return [x["message"] for x in items if x["level"] == "ERROR"]


class TrackerLintTests(unittest.TestCase):
    def test_clean_accumulate(self):
        self.assertFalse(errors(lint([GAIN, TOTAL])))

    def test_threshold_import_disallowed(self):
        invalid = dict(STAGE, derived={"kind": "threshold", "from": "plain",
                                       "bands": [{"upTo": 3, "value": "Wary"}],
                                       "above": "Warm"})
        self.assertTrue(any("stripped" in e for e in errors(lint([PLAIN, invalid]))))

    def test_plain_source_for_manual_threshold_is_valid(self):
        after = "After import:\n1. Stage: How this field is set: Set from a number -> Set from: Plain. Save changes."
        self.assertFalse(errors(lint([PLAIN, STAGE], after)))

    def test_computed_source_colon_same_line(self):
        after = "After import:\n1. Stage: How this field is set -> Set from a number -> Set from: Trust -> bands. Save changes."
        self.assertTrue(any("computed field 'Trust'" in e for e in errors(lint([GAIN, TOTAL, STAGE], after))))

    def test_computed_source_split_line(self):
        after = "After import:\n1. Stage: Set from a number\n   Set from:\n   Trust\n   Add band. Save changes."
        self.assertTrue(any("computed field 'Trust'" in e for e in errors(lint([GAIN, TOTAL, STAGE], after))))

    def test_computed_source_from_without_colon(self):
        after = "After import:\n1. Stage: Set from a number, from Trust, with bands. Save changes."
        self.assertTrue(any("computed field 'Trust'" in e for e in errors(lint([GAIN, TOTAL, STAGE], after))))

    def test_longer_plain_label_is_not_read_as_computed_prefix(self):
        gain_total = field("gain_total", "Trust Gain", "counter", 0, guidance="1 per kept promise.")
        total = field("trust", "Trust", "meter", 0, min=0, max=10,
                      derived={"kind": "accumulate", "from": ["gain_total"]})
        after = "After import:\n1. Stage: Set from a number -> Set from: Trust Gain -> bands. Save changes."
        self.assertFalse(errors(lint([gain_total, total, STAGE], after)))

    def test_pretty_printed_code_is_valid(self):
        code = json.dumps({"ourdreamTracker": 1, "fields": [GAIN, TOTAL],
                           "instructions": "Keep values."}, indent=2)
        self.assertFalse(errors(inspect_text(code + "\n", "After import:\n1. Save changes.")))

    def test_broken_pretty_printed_code_errors(self):
        code = json.dumps({"ourdreamTracker": 1, "fields": [GAIN, TOTAL],
                           "instructions": "Keep values."}, indent=2).replace('"trust_gain",', '"trust_gain"', 1)
        self.assertTrue(any("cannot parse" in e for e in errors(inspect_text(code + "\n"))))

    def test_text_glued_after_code_errors(self):
        code = json.dumps({"ourdreamTracker": 1, "fields": [GAIN, TOTAL],
                           "instructions": "Keep values."}, separators=(",", ":"))
        self.assertTrue(any("copied with it" in e for e in errors(inspect_text(code + "  <- copy this\n"))))

    def test_header_before_code_errors(self):
        code = json.dumps({"ourdreamTracker": 1, "fields": [GAIN, TOTAL]}, separators=(",", ":"))
        self.assertTrue(any("only the import code" in e for e in errors(inspect_text("[07 State | X | v1]\n\n" + code + "\n"))))

    def test_table_after_code_errors(self):
        code = json.dumps({"ourdreamTracker": 1, "fields": [GAIN, TOTAL]}, indent=2)
        self.assertTrue(any("only the import code" in e for e in errors(inspect_text(code + "\n\nFIELD 1\nName: Trust Gain\n"))))

    def test_code_only_without_notes_is_clean(self):
        code = json.dumps({"ourdreamTracker": 1, "fields": [GAIN, TOTAL]}, indent=2)
        found = inspect_text(code)
        self.assertFalse(errors(found))
        self.assertTrue(any("06 Notes" in x["message"] for x in found))

    def test_notes_table_mismatch_errors(self):
        code = json.dumps({"ourdreamTracker": 1, "fields": [GAIN, TOTAL]}, indent=2)
        notes = "FIELD 1\nName: Trust Gain\nKey: trust_gain\n\nFIELD 2\nName: Trust Total\nKey: trust\n\nAfter import:\n1. Save changes."
        self.assertTrue(any("disagrees" in e for e in errors(inspect_text(code, notes))))

    def test_chinese_notes_markers(self):
        code = json.dumps({"ourdreamTracker": 1, "fields": [PLAIN]}, indent=2)
        notes = "## 07 字段表\n字段 1\nName: Plain\nKey: plain\nType: Number\nStart: 0\n\n导入后：\n1. 关闭面板，点 Save changes 保存。"
        found = inspect_text(code, notes)
        self.assertFalse(errors(found))
        self.assertFalse([x for x in found if x["level"] == "WARN"])

    def test_number_rollover_empty_is_valid(self):
        roll = dict(PLAIN, max=3, rollover={})
        self.assertFalse(errors(lint([roll])))

    def test_number_rollover_carry_target_valid(self):
        roll = dict(PLAIN, max=3, rollover={"carryTo": "laps"})
        laps = field("laps", "Laps", "counter", 0, guidance="Count carry events.")
        self.assertFalse(errors(lint([roll, laps])))

    def test_missing_carry_on_number_rejected(self):
        roll = dict(PLAIN, max=3, rollover={"carryTo": "missing"})
        self.assertTrue(any("must point to an existing Number" in e for e in errors(lint([roll]))))

    def test_missing_carry_on_meter_rejected_even_with_warning(self):
        roll = dict(TOTAL, rollover={"carryTo": "missing"})
        self.assertTrue(any("must point to an existing Number" in e for e in errors(lint([GAIN, roll]))))

    def test_carry_target_cannot_be_itself(self):
        roll = dict(PLAIN, max=3, rollover={"carryTo": "plain"})
        self.assertTrue(any("must not point to itself" in e for e in errors(lint([roll]))))

    def test_ourdreamtracker_key_last_is_valid(self):
        code = json.dumps({"fields": [PLAIN], "instructions": "Keep.", "ourdreamTracker": 1}, indent=2)
        self.assertFalse(errors(inspect_text(code, "## 07 Setup\n" + table([PLAIN]) + "\nAfter import:\n1. Save changes.")))

    def test_bom_is_not_an_error(self):
        code = json.dumps({"fields": [PLAIN], "ourdreamTracker": 1}, indent=2)
        self.assertFalse(errors(inspect_text("\ufeff" + code, "## 07 Setup\n" + table([PLAIN]) + "\nAfter import:\n1. Save changes.")))

    def test_table_type_mismatch_rejected(self):
        notes = "## 07 Setup\n" + table([PLAIN]).replace("Type: Number", "Type: Text") + "\nAfter import:\n1. Save changes."
        code = json.dumps({"ourdreamTracker": 1, "fields": [PLAIN]})
        self.assertTrue(any("Type" in e and "disagrees" in e for e in errors(inspect_text(code, notes))))

    def test_table_start_mismatch_rejected(self):
        notes = "## 07 Setup\n" + table([PLAIN]).replace("Start: 0", "Start: 12") + "\nAfter import:\n1. Save changes."
        code = json.dumps({"ourdreamTracker": 1, "fields": [PLAIN]})
        self.assertTrue(any("Start" in e and "disagrees" in e for e in errors(inspect_text(code, notes))))

    def test_table_missing_name_rejected(self):
        notes = "## 07 Setup\n" + table([PLAIN]).replace("Name: Plain\n", "") + "\nAfter import:\n1. Save changes."
        code = json.dumps({"ourdreamTracker": 1, "fields": [PLAIN]})
        self.assertTrue(any("missing Name" in e for e in errors(inspect_text(code, notes))))

    def test_table_missing_type_or_start_rejected(self):
        notes = "## 07 Setup\nFIELD 1\nName: Plain\nKey: plain\nAfter import:\n1. Save changes."
        code = json.dumps({"ourdreamTracker": 1, "fields": [PLAIN]})
        got = errors(inspect_text(code, notes))
        self.assertTrue(any("missing Type" in e for e in got))
        self.assertTrue(any("missing Start" in e for e in got))

    def test_unknown_threshold_source_rejected(self):
        after = "After import:\n1. Stage: How this field is set: Set from a number -> Set from: NotAField -> bands. Save changes."
        self.assertTrue(any("unknown" in e and "NotAField" in e for e in errors(lint([PLAIN, STAGE], after))))

    def test_nonnumeric_threshold_source_rejected(self):
        after = "After import:\n1. Stage: Set from a number -> Set from: Stage -> bands. Save changes."
        self.assertTrue(any("nonnumeric" in e and "Stage" in e for e in errors(lint([PLAIN, STAGE], after))))

    def test_threshold_source_label_exact_longest_match(self):
        first = field("total_number", "Score", "counter", 0, guidance="One per event.")
        second = field("score_gain", "Score Gain", "counter", 0, guidance="One when confirmed.")
        after = "After import:\n1. Stage: Set from a number -> Set from: Score Gain -> bands. Save changes."
        self.assertFalse(errors(lint([first, second, STAGE], after)))

    def test_table_reads_from_mismatch_rejected(self):
        f = field("manual", "Manual", "counter", 0, guidance="Only when user says.", evidence="user")
        notes = "## 07 Setup\n" + table([f]) + "Reads from: Both\n\nAfter import:\n1. Save changes."
        code = json.dumps({"ourdreamTracker": 1, "fields": [f]})
        self.assertTrue(any("Reads from" in e for e in errors(inspect_text(code, notes))))

    def test_table_bool_initial_valid(self):
        f = field("ready", "Ready", "boolean", False, guidance="Update on a clear event.")
        self.assertFalse(errors(lint([f])))

    def test_two_json_objects_rejected(self):
        code = json.dumps({"ourdreamTracker": 1, "fields": [PLAIN]})
        self.assertTrue(any("only the import code" in e for e in errors(inspect_text(code + "\n" + code))))

    def test_missing_option_list_rejected(self):
        f = field('mode', 'Mode', 'enum', 'A', options=['A','B'], guidance='Update on choice.')
        code = json.dumps({'ourdreamTracker':1,'fields':[f]})
        notes = 'FIELD 1\nName: Mode\nKey: mode\nType: Option\nStart: A\nAfter import:\n1. Save changes.'
        self.assertTrue(any('missing Options' in e for e in errors(inspect_text(code, notes))))

    def test_option_list_mismatch_rejected(self):
        f = field('mode', 'Mode', 'enum', 'A', options=['A','B'], guidance='Update on choice.')
        code = json.dumps({'ourdreamTracker':1,'fields':[f]})
        notes = '## 07 Setup\n' + table([f]).replace('"B"','"C"') + '\nAfter import:\n1. Save changes.'
        self.assertTrue(any('Options disagree' in e for e in errors(inspect_text(code, notes))))

    def test_missing_meter_bound_rejected(self):
        code = json.dumps({'ourdreamTracker':1,'fields':[TOTAL]})
        notes = '## 07 Setup\n' + table([TOTAL]).replace('Max: 10\n','') + '\nAfter import:\n1. Save changes.'
        self.assertTrue(any('missing Meter Max' in e for e in errors(inspect_text(code, notes))))

    def test_table_full_meter_valid(self):
        self.assertFalse(errors(lint([GAIN, TOTAL])))

    def test_duplicate_key_rejected(self):
        self.assertTrue(any("Duplicate key" in e for e in errors(lint([PLAIN, dict(PLAIN, label="Other")]))))


class MultiLineTableTests(unittest.TestCase):
    def test_update_rules_below_title_match(self):
        rule = "Line one of the rule.\n1. Second line.\n2. Third line."
        f = field("note", "Note", "text", "none yet", guidance=rule)
        code = json.dumps({"ourdreamTracker": 1, "fields": [f]}, indent=2)
        notes = ("FIELD 1\nName: Note\nKey: note\nType: Text\nStart: none yet\nUpdate rules:\n"
                 + rule + "\nReads from: Both\n\nAfter import:\n1. Save changes.")
        self.assertFalse(errors(inspect_text(code, notes)))

    def test_update_rules_below_title_mismatch(self):
        f = field("note", "Note", "text", "none yet", guidance="Keep it.\n1. Change on events.")
        code = json.dumps({"ourdreamTracker": 1, "fields": [f]}, indent=2)
        notes = ("FIELD 1\nName: Note\nKey: note\nType: Text\nStart: none yet\nUpdate rules:\n"
                 "Keep it.\n1. Change on other events.\nReads from: Both\n\nAfter import:\n1. Save changes.")
        self.assertTrue(any("Update rules disagrees" in e for e in errors(inspect_text(code, notes))))


if __name__ == "__main__":
    unittest.main()
