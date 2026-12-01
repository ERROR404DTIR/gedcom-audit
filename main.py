#!/usr/bin/env python3
"""Structural and cross-reference audit for GEDCOM family-tree exports."""
import argparse, json, re, sys
from pathlib import Path

LINE = re.compile(r"^(\d+)\s+(?:(@[^@]+@)\s+)?([A-Za-z0-9_]+)(?:\s+(.*))?$")

def parse_records(text):
    records, issues, current, seen = [], [], None, set()
    for number, line in enumerate(text.splitlines(), 1):
        if not line.strip():
            continue
        match = LINE.match(line)
        if not match:
            issues.append(f"line {number}: malformed record")
            continue
        level, xref, tag, value = int(match.group(1)), match.group(2), match.group(3), match.group(4) or ""
        if level == 0:
            current = {"xref": xref, "tag": tag, "value": value, "children": [], "line": number}
            records.append(current)
            if xref:
                if xref in seen:
                    issues.append(f"line {number}: duplicate record id {xref}")
                seen.add(xref)
        elif current is None:
            issues.append(f"line {number}: subordinate record before level 0")
        else:
            current["children"].append((level, tag, value, number))
    return records, issues

def audit_text(text):
    records, issues = parse_records(text)
    people = {r["xref"]: r for r in records if r["tag"] == "INDI" and r["xref"]}
    families = {r["xref"]: r for r in records if r["tag"] == "FAM" and r["xref"]}
    def refs(record, tag):
        return [value for level, name, value, line in record["children"] if level == 1 and name == tag]
    for xid, person in people.items():
        for tag in ("FAMC", "FAMS"):
            for target in refs(person, tag):
                if target not in families:
                    issues.append(f"{xid}: {tag} points to missing family {target}")
    for xid, family in families.items():
        for tag in ("HUSB", "WIFE", "CHIL"):
            for target in refs(family, tag):
                if target not in people:
                    issues.append(f"{xid}: {tag} points to missing individual {target}")
    return {"individuals": len(people), "families": len(families), "records": len(records), "valid": not issues, "issues": issues}

def self_test():
    good = "0 HEAD\n0 @I1@ INDI\n1 NAME Ada /Example/\n1 FAMS @F1@\n0 @I2@ INDI\n1 NAME Sam /Example/\n0 @F1@ FAM\n1 HUSB @I1@\n1 WIFE @I2@\n0 TRLR\n"
    assert audit_text(good)["valid"]
    assert not audit_text(good.replace("@I2@", "@I9@", 1))["valid"]
    print("GEDCOM Audit self-test: OK")

def main():
    ap = argparse.ArgumentParser(description="Audit GEDCOM record references.")
    ap.add_argument("file", nargs="?", type=Path)
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--self-test", action="store_true")
    args = ap.parse_args()
    if args.self_test:
        self_test()
        return 0
    if not args.file:
        ap.error("GEDCOM file is required")
    try:
        text = args.file.read_text(encoding="utf-8-sig")
    except (OSError, UnicodeError) as exc:
        print(exc, file=sys.stderr)
        return 2
    report = audit_text(text)
    print(json.dumps(report, indent=2) if args.json else f"{report['individuals']} individuals, {report['families']} families: {'valid' if report['valid'] else 'issues found'}")
    for issue in report["issues"]:
        print(f"- {issue}", file=sys.stderr)
    return 0 if report["valid"] else 1

if __name__ == "__main__":
    raise SystemExit(main())
