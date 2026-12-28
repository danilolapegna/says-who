#!/usr/bin/env python3
"""Find the lines of a skill worth questioning, and check that the verdicts carry evidence.

    claims.py list  <skill folder or SKILL.md>     lines with numbers, limits, absolutes, causes, comparisons
    claims.py added <original> <improved>          changed lines with a number that was not there before
    claims.py check <evidence.md>                  the table of verdicts: does every verdict have its proof?

Standard library only. No network, no model calls, never writes a file.

`list` finds lines, not lies: a wrong rule written without numbers or signal words is found by reading.
`added` skips evidence.md, where the proofs are. Some of the lines it prints are only old rules in new words.
`check` sees that a proof is there and has the right shape. It cannot tell whether the proof is true.

Exit codes: 0 fine, 1 the table needs work, 2 file or table not found.
"""
import argparse
import json
import re
import sys
from difflib import SequenceMatcher
from pathlib import Path

NUMBER_WORDS = ("two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|dozen|half|twice|double|"
                "due|tre|quattro|cinque|sei|sette|otto|nove|dieci|dodici|metà|doppio")
SIGNALS = {  # English and Italian. In other languages only digits and symbols are found: read those skills line by line.
    "number": rf"\d|\b(?:{NUMBER_WORDS})\b",
    "limit": r"\b(?:at least|at most|minimum|maximum|more than|less than|fewer than|above|below|under|over|within|"
             r"up to|enough|threshold|almeno|al massimo|minimo|massimo|più di|meno di|sopra|sotto|oltre|entro|"
             r"fino a|basta|bastano|soglia)\b|[<>≤≥]",
    "absolute": r"\b(?:always|never|only|every|all|none|must|cannot|guarantee\w*|sempre|mai|solo|soltanto|ogni|"
                r"tutt[ie]|nessun\w*|garanti\w*)\b",
    "cause": r"\b(?:because|since|therefore|so that|which means|leads? to|makes?|improves?|increases?|reduces?|"
             r"works? better|works? best|represents?|proves?|perché|poiché|quindi|significa|migliora|aumenta|riduce|"
             r"funziona|dimostra)\b",
    "comparison": r"\b(?:more|less|fewer|better|worse|\w{3,}er)\b[^.;]{0,60}\bthan\b|"
                  r"\b(?:più|meno|meglio|peggio|maggiore|minore)\b[^.;]{0,60}\b(?:di|che|del|della|dei|delle|rispetto)\b",
    "authority": r"\b(?:best practices?|rule of thumb|studies|research|experts?|proven|well[- ]known|typically|usually|"
                 r"generally|industry standard|most (?:people|teams|companies|users|customers)|buon[ae] pratic\w+|"
                 r"studi|ricerche|esperti|di solito|in genere|generalmente)\b",
}
SIGNALS = {name: re.compile(pattern, re.I) for name, pattern in SIGNALS.items()}
SOURCED = re.compile(r"https?://|\b10\.\d{4,}/|\barxiv\b|\b(?:sources?|fonti?|fonte)\s*:", re.I)
CHOICE = re.compile(r"\b(?:our choice|house rule|by choice|we chose|preference|scelta nostra|scelta di|per scelta|preferenza)\b", re.I)

COLUMNS = ["where", "rule", "if wrong", "verdict", "proof", "change"]
VERDICTS = ["confirmed", "wrong", "depends", "no data", "choice", "not checked"]
EMPTY = {"", "-", "–", "none", "n/a"}
LINK = re.compile(r"https?://\S+|\b(?:doi:?\s*)?10\.\d{4,}/\S+", re.I)
WORKED = re.compile(r"\b(?:calculation|measurement|simulation)\s*:\s*\S.{7,}", re.I)
HOW = re.compile(r"\bhow to check\s*:\s*\S.{7,}", re.I)
YEAR = re.compile(r"\b(?:19|20)\d{2}\b")


def prose_lines(text, everything=False):
    """Yield (line number, line), skipping front matter, code blocks, headings and table rules, or only blank lines."""
    lines = text.splitlines()
    if everything:
        yield from ((number, line.strip()) for number, line in enumerate(lines, 1) if line.strip())
        return
    start = 0
    if lines and lines[0].strip() == "---":
        closing = [i for i, line in enumerate(lines[1:], 1) if line.strip() == "---"]
        start = closing[0] + 1 if closing else 0
    in_code = False
    for number, line in enumerate(lines[start:], start + 1):
        if line.lstrip().startswith(("```", "~~~")):
            in_code = not in_code
        elif not in_code and line.strip() and not line.startswith("#") and not re.fullmatch(r"[\s|:\-]+", line):
            yield number, line.strip()


def without_numbering(line):
    line = re.sub(r"^(?:[-*+]\s+)?(?:\[[ xX]\]\s+)?(?:\d+[.)]\s+)?", "", line)
    line = re.sub(r"`[^`]*`|\]\([^)]*\)", " ", line)
    return re.sub(r"\b(?:step|section|phase)\s+\d+\b", " ", line, flags=re.I)


def find_lines(target):
    root = target if target.is_dir() else target.parent
    files = [target] if target.is_file() else sorted(target.rglob("*.md"), key=lambda p: (p.name != "SKILL.md", str(p)))
    for path in files:
        for number, line in prose_lines(path.read_text(encoding="utf-8")):
            signals = [name for name, pattern in SIGNALS.items() if pattern.search(without_numbering(line))]
            if signals:
                yield {"where": f"{path.relative_to(root)}:{number}", "signals": signals,
                       "has_source": bool(SOURCED.search(line)), "declared_choice": bool(CHOICE.search(line)), "text": line}


def run_list(target, as_json):
    if not target.exists():
        print(f"claims: not found: {target}", file=sys.stderr)
        return 2
    found = list(find_lines(target))
    if as_json:
        print(json.dumps(found, ensure_ascii=False, indent=1))
        return 0
    for item in found:
        notes = ", ".join(item["signals"]) + ("; has a source" if item["has_source"] else "") + ("; declared choice" if item["declared_choice"] else "")
        print(f"{item['where']} [{notes}] {item['text'][:240]}")
    print(f"\n{len(found)} lines to question, {sum(i['has_source'] for i in found)} with a source next to them. "
          "Rules written without numbers or signal words are not here: read the skill for those.")
    return 0


def numbers_in(line):
    """Each number with the word that follows it: "5 orders" is not "5 days"."""
    found = re.findall(rf"(\d+(?:[.,]\d+)*|\b(?:{NUMBER_WORDS})\b)(\s*%|[\s*_-]+[^\W\d]+)?", without_numbering(line).lower())
    return {(number + " " + re.sub(r"[\s*_-]", "", word)).strip() for number, word in found}


def added_numbers(original, improved):
    """Compare line by line, so "20 minutes" turned into "15 minutes" shows up even if "15 minutes" was elsewhere.
    Templates and headings count too: every line of the .md files is compared."""
    old = {path: [line for _, line in prose_lines(path.read_text(encoding="utf-8"), everything=True)]
           for path in (sorted(original.rglob("*.md")) if original.is_dir() else [original])}
    kept = {line for lines in old.values() for line in lines}
    root = improved if improved.is_dir() else improved.parent
    for path in sorted(improved.rglob("*.md")) if improved.is_dir() else [improved]:
        if path.name == "evidence.md":
            continue
        before = old.get(original / path.relative_to(root) if original.is_dir() else original, [])
        after = list(prose_lines(path.read_text(encoding="utf-8"), everything=True))
        for tag, i1, i2, j1, j2 in SequenceMatcher(None, before, [line for _, line in after], autojunk=False).get_opcodes():
            known = set().union(*(numbers_in(line) for line in before[i1:i2]))
            for number, line in after[j1:j2] if tag != "equal" else []:
                new = sorted(numbers_in(line) - known)
                if new and line not in kept:
                    yield f"{path.relative_to(root)}:{number}", new, line


def run_added(original, improved):
    for target in (original, improved):
        if not target.exists():
            print(f"claims: not found: {target}", file=sys.stderr)
            return 2
    found = list(added_numbers(original, improved))
    for where, new, line in found:
        print(f"{where} [new: {', '.join(new)}{'; has a source' if SOURCED.search(line) else ''}] {line[:240]}")
    print(f"\n{len(found)} changed lines with a number that was not there before. "
          "Each one needs a proof in the table, or a label that says it is a choice.")
    return 0


def cells(row):
    return [c.replace("\\|", "|").strip() for c in re.split(r"(?<!\\)\|", row.strip().strip("|"))]


def problems_in(row):
    verdict, proof = re.sub(r"[*_`]", "", row["verdict"]).strip().lower(), row["proof"]
    if verdict not in VERDICTS:
        return verdict, [f"verdict '{row['verdict']}' is not one of: {', '.join(VERDICTS)}"]
    found = [f"'{name}' is empty" for name in ("where", "rule", "if wrong") if row[name].lower() in EMPTY]
    if verdict in ("confirmed", "wrong", "depends") and not WORKED.search(proof):
        if not LINK.search(proof):
            found.append(f"'{verdict}' needs a link to the source, or 'calculation:', 'measurement:', 'simulation:'")
        elif not YEAR.search(LINK.sub(" ", proof)):
            found.append("the source has no date")
    if verdict in ("wrong", "depends") and row["change"].lower() in EMPTY:
        found.append(f"'{verdict}' but nothing changed in the skill")
    if verdict in ("no data", "not checked") and not HOW.search(proof):
        found.append(f"'{verdict}' needs 'how to check: …'")
    if verdict == "choice" and proof.lower() in EMPTY:
        found.append("'choice' needs to say whose choice it is")
    return verdict, found


def run_check(path):
    if not path.is_file():
        print(f"claims: not found: {path}", file=sys.stderr)
        return 2
    rows = [r for r in path.read_text(encoding="utf-8").splitlines() if r.strip().startswith("|")]
    header = next((i for i, r in enumerate(rows) if [c.lower() for c in cells(r)] == COLUMNS), None)
    if header is None:
        print(f"claims: no table with the columns {' | '.join(COLUMNS)}", file=sys.stderr)
        return 2
    counts, errors = {}, []
    body = [r for r in rows[header + 1:] if not re.fullmatch(r"[\s|:\-]+", r)]
    for number, raw in enumerate(body, 1):
        values = cells(raw)
        if len(values) != len(COLUMNS):
            errors.append(f"row {number}: {len(values)} cells instead of {len(COLUMNS)}")
            continue
        verdict, found = problems_in(dict(zip(COLUMNS, values)))
        counts[verdict] = counts.get(verdict, 0) + 1
        errors += [f"row {number}: {problem}" for problem in found]
    if not body:
        errors.append("the table has no rows")
    if errors:
        print("claims: NEEDS WORK\n" + "\n".join(f"  - {e}" for e in errors))
        return 1
    print(f"claims: OK, {len(body)} rules: " + ", ".join(f"{counts[v]} {v}" for v in VERDICTS if v in counts))
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest="command", required=True)
    listing = commands.add_parser("list", help="lines of a skill worth questioning")
    listing.add_argument("skill", type=Path)
    listing.add_argument("--json", action="store_true")
    adding = commands.add_parser("added", help="numbers that the improvement brought in")
    adding.add_argument("original", type=Path)
    adding.add_argument("improved", type=Path)
    checking = commands.add_parser("check", help="check the table of verdicts")
    checking.add_argument("evidence", type=Path)
    args = parser.parse_args()
    if args.command == "list":
        return run_list(args.skill, args.json)
    return run_added(args.original, args.improved) if args.command == "added" else run_check(args.evidence)


if __name__ == "__main__":
    sys.exit(main())
