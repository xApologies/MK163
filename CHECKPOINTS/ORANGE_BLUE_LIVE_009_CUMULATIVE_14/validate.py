"""Check the revision 14 checkout using the revision 13 media, route and link checks."""
import argparse
import csv
import importlib.util
import io
import json
import re
import subprocess
import zipfile
from hashlib import sha1, sha256
from pathlib import Path
import os

ROOT = Path(__file__).resolve().parents[2]
BASE = "3625a35b84619e816a7f50998b3cb41dc4c72926"
NAME = "ORANGE_BLUE_LIVE_009_CUMULATIVE_14"
CP = "CHECKPOINTS/" + NAME + "/"
SRC = "PROVENANCE/WORKSHOP/" + NAME + "/ORIGINAL/"
PREVIOUS = CP.replace("_14/", "_13/") + "validate.py"
VIOLET = "BOOKS/ORANGE/ARCS/ARC_006/ARC.md"
VISITS = "52 70 50 69 49 42 67 37 66 35".split()
OUTBOUND = " → ".join(VISITS)
RETURN = "35 → 67 → 46 → 21"
NAV = ["AGENTS.md", "README.md", "WORLD_CLOCK/CURRENT_MODEL_INDEX.md",
       "WORLD_CLOCK/L2_WORLD_CIVILIZATION/README.md", "BOOKS/ORANGE/BOOK_OVERVIEW.md",
       "CONTINUITY/SERIES_STATE_AND_EVENT_LEDGER.md"]


def git(*args):
    return subprocess.check_output([os.environ.get("GIT_EXE", "git"), *args], cwd=ROOT)


def before(path):
    return git("show", BASE + ":" + path).decode("utf-8").replace("\r\n", "\n")


def check(ok, label):
    if not ok:
        raise ValueError(label)


def text(path):
    return (ROOT / path).read_text(encoding="utf-8-sig")


# Use only the earlier checks whose authority has not changed.
check(text(PREVIOUS) == before(PREVIOUS), PREVIOUS)
spec = importlib.util.spec_from_file_location("live009_r13", ROOT / PREVIOUS)
old = importlib.util.module_from_spec(spec)
spec.loader.exec_module(old)
contains = old.contains


def digest(path):
    return sha256((ROOT / path).read_bytes()).hexdigest()


def evidence(receipt, archive):
    manifest = json.loads(text(SRC + "MANIFEST.json"))
    prior = json.loads(text(old.SRC + "MANIFEST.json"))
    current = {f for f in manifest if not f.startswith("archive/")}
    changed = {f for f in current if manifest[f] != prior.get(f)}
    check(len(manifest) == 65 and len(current) == 25, "Manifest count")
    check(changed == {"README.md", "executable.md", "review/BLUE_VISITS.csv",
                      old.EVENTS + "CITY37.md", old.EVENTS + "BLUE_CLOSEOUT.md"}, "Unexpected delta")
    for name in current:
        if name in changed:
            target = SRC + name
        elif name.endswith((".pdf", ".png")):
            target = name
        else:
            target = old.SRC + name + (".txt" if name.startswith(old.MOUNTS) else "")
        check(digest(target) == manifest[name], target)
    check({p for p in receipt["files"] if p.startswith(SRC)} ==
          {SRC + p for p in changed | {"MANIFEST.json"}}, "Evidence file scope")
    city = old.EVENTS + "CITY37.md"
    check(text(SRC + city).split("## Second estate visit")[0] ==
          text(old.SRC + city).split("## Return to the estate")[0], "Earlier City 37 material")
    if archive:
        check(digest(archive) == receipt["archive_sha256"], "ZIP digest")
        with zipfile.ZipFile(archive) as z:
            check(len(z.namelist()) == 66 and set(z.namelist()) == set(manifest) | {"MANIFEST.json"},
                  "Archive inventory")
            check(z.read("MANIFEST.json") == (ROOT / SRC / "MANIFEST.json").read_bytes(), "Manifest bytes")
            for name, value in manifest.items():
                check(sha256(z.read(name)).hexdigest() == value, name)
        print("All 65 manifest SHA-256 entries and member CRCs passed")
    print("Five new or updated sources, 20 reused sources and the supplied manifest passed")


def cases():
    body = text(old.REGISTER)
    def table(doc, pattern):
        return [[cell.strip() for cell in row.strip("|").split("|")] for row in doc.splitlines()
                if re.match(pattern, row)]
    pattern = r"^\| (?:I{1,3}|Additional) \|"
    base_rows = table(body, pattern)
    check(base_rows == table(before(old.REGISTER), pattern), "Original registry")
    victims = {row[1]: int(row[3]) + int(row[4]) for row in base_rows}
    check(len(victims) == 15 and sum(victims.values()) == 17, "Shared cases")
    check([sum(int(row[i]) for row in base_rows) for i in (3, 4)] == [11, 6], "Registry totals")
    visits = table(body, r"^\| [0-9]+ \|")
    fixture = list(csv.reader(io.StringIO(text(SRC + "review/BLUE_VISITS.csv"))))[1:]
    check([v[0] for v in visits] == VISITS and len(fixture) == 10, "Personal order")
    clues = ["fireworks", "ocean scent", "guards", "no actionable testimony", "no interview",
             "abecca roasting", "no survivor interview", "hardwood floor", "ornamental flower",
             "insufficient awareness"]
    for actual, wanted, clue in zip(visits, fixture, clues):
        check(len(actual) == 7 and actual[:6] == wanted[:6], (actual, wanted))
        check(int(actual[1]) == victims[actual[0]] and clue in actual[6].lower(), actual)
        check(not re.search(r"collaborat|escape attempt|cartel base", actual[6], re.I), actual)
    check(sum(victims[n] for n in VISITS) == 11, "Personal victim count")
    check([v[0] for v in visits if v[5] == "lead"] == "52 70 50 42 37 66".split(), "Six leads")
    check([v[0] for v in visits if v[5] == "none"] == "69 49 67 35".split(), "Four dead ends")
    check(set(victims) - set(VISITS) == {"26", "64", "27", "54", "55"}, "Outstanding cities")
    contains(body, "1 kg White Genesis Crystal plus money", "Author knowledge only", "Violet’s informant",
             "26, 64 and 27", "54 and 55", "City 67 remains the author-only base")
    print("15 cities / 17 victims, personal 10 / 11, six leads, four dead ends, five locations retained")


def continuity():
    rows = r"^\| OB-(\d{3}A?) \| .+$"
    def beats(doc):
        return [(m[1], m[0]) for m in re.finditer(rows, doc, re.M)]
    previous, current = beats(before(old.LEDGER)), beats(text(old.LEDGER))
    check(len(previous) == 42 and current[:41] == previous[:41], "OB-001 through OB-039")
    check([r[0] for r in current[41:]] == [f"{n:03}" for n in range(40, 47)], "OB-040 to OB-046")
    expected = [
        ("second time", "family is home", "Arrival precedes the interview"),
        ("hardwood floor", "father", "Yellow holdings", "Import records"),
        ("City 66", "Red-ranked man", "scent", "Orange estates", "City 39"),
        ("Bandits", "between Cities 66 and 35", "one third", "no death toll", "OPEN"),
        ("City 35", "Violet-ranked", "No flower clue", "Yellow territory"),
        (RETURN, "King’s Highway", "transit", "Hub III"),
        ("report to the King in City 21", "10 cities and 11 victims", "four dead ends", "unfinished"),
    ]
    for (_, row), terms in zip(current[41:], expected):
        contains(row, *terms)
    story = text(old.STORY)
    sections = ["city-37-return", "city-37-interview", "city-66", "interception", "city-35",
                "return-to-city-21", "blue-report"]
    offsets = [story.index('id="' + part + '"') for part in sections]
    check(offsets == sorted(offsets), "City account order")
    contains(story, "17 days after the first estate visit", "17 days underground",
             "begin later, on dungeon entry", "City 42 is a transit stop between hubs",
             "formal dinner", "secondary estates", "rare imported ornamental flower",
             "No individual conviction", "coordinated access", "Violet’s informant")
    for p in [old.MACRO, old.ARC, old.LEDGER, old.STORY, old.L2 + "GEOGRAPHY/KINGDOM_CITY_CROSSWALK.md"]:
        contains(text(p), OUTBOUND, RETURN, "City 21")
    contains(text(VIOLET), "consequences", "26, 64 and 27", "54 and 55", "City 70", "White",
             "Yellow-ranked", "four-Card Amplification System remains unfinished")
    contains(text(old.L2 + "INFRASTRUCTURE/ROADS_WILDS_AND_SECURITY.md"), "flies ahead",
             "paired Genesis Card", "connecting key", "no compromise")
    contains(text(old.L2 + "GEOGRAPHY/KINGDOM_CITY_CROSSWALK.md"), "OPEN urban geography",
             "City 69’s triage station", "City 70’s Raeon store")
    for p in NAV:
        contains(text(p).split("---", 1)[0], "Resume with Violet", OUTBOUND, RETURN, "King in City 21")
    for p, marker in [(old.MACRO, '<a id="green-arc-current">'), (old.ARC, "## Previous Blue contract"),
                      ("PROVENANCE/OPEN_QUESTIONS_CURRENT.md", "# Violet Genesis Robe"),
                      *((p, "# Orange Blue Live 004" if p in NAV[:3] else "# Current certification correction")
                        for p in NAV)]:
        check(marker in text(p) and text(p).split(marker, 1)[1] == before(p).split(marker, 1)[1], p)
    print("48 ordered ledger rows through OB-046, historical sections, route and Violet handoff passed")


def scope(args):
    path = CP + "CHANGES.json"
    receipt = json.loads(text(path))
    check(receipt["base"] == BASE, "Incorrect baseline")
    changes = {p: item["operation"] for p, item in receipt["files"].items()}
    changes[path] = "A"
    check(len(changes) == 31 and list(changes.values()).count("M") == 21, "Change count")
    stale = re.compile(r"before the interview|66 and 35 (?:remain|are) pending|"
                       r"resume.{0,35}City 37|Blue remains in progress|No proposed clue is adopted|"
                       r"testimony and clue remain OPEN|No specific encounter or uniform bandit leader|"
                       r"\b(?:Kira|Kyria)\b", re.I)
    blobs = {}
    for p, op in changes.items():
        if p.startswith((CP, SRC)):
            check(op == "A", p)
        else:
            check(op == "M" and p.endswith((".md", ".gitattributes")), p)
            check(not p.startswith(("BOOKS/RED/", "CHECKPOINTS/", "PROVENANCE/WORKSHOP/", old.MOUNTS)), p)
            plus = set(text(p).splitlines()) - set(before(p).splitlines())
            check(not any(stale.search(line) for line in plus), "New stale wording in " + p)
            check(not re.search(r"before the interview|66 and 35 (?:remain|are) pending|"
                                r"testimony and clue remain OPEN|Blue remains in progress",
                                text(p), re.I), "Former endpoint in " + p)
            check(not any(re.search(r"\bDay\s+\d+\b", line) for line in plus), "New date in " + p)
        raw = (ROOT / p).read_bytes()
        if not p.startswith(SRC):
            raw = raw.replace(b"\r\n", b"\n")
        if p != path:
            check(sha256(raw).hexdigest() == receipt["files"][p]["sha256"], p)
        blobs[p] = sha1(b"blob %d\0" % len(raw) + raw).hexdigest()
    if args.staged or args.revision:
        refs = ["--cached", BASE] if args.staged else [BASE, args.revision]
        actual = git("diff", "--name-status", "--no-renames", *refs).decode().splitlines()
        check({p: op for op, p in (line.split("\t") for line in actual)} == changes, "Scope mismatch")
        git("diff", "--check", *refs)
        git("diff", "--exit-code", *([] if args.staged else [args.revision]), "--", *changes)
        entries = git("ls-files", "-s", "-z") if args.staged else git("ls-tree", "-rz", args.revision)
        index = {}
        for entry in entries.decode().split("\0"):
            if entry:
                meta, p = entry.split("\t", 1)
                index[p] = meta.split()[1 if args.staged else 2]
        check(all(index.get(p) == blob for p, blob in blobs.items()), "Git blob mismatch")
        print("Exact 31-file Git delta, unchanged history and check for whitespace passed")
    return receipt, changes


def main():
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--staged", action="store_true")
    mode.add_argument("--revision", help="Check the committed tree against the matched checkout")
    parser.add_argument("--archive", type=Path, help="Verify the complete local package including recovery data")
    args = parser.parse_args()
    receipt, paths = scope(args)
    evidence(receipt, args.archive)
    old.catalogues()
    old.route()
    cases()
    continuity()
    count, fragments = old.links(paths)
    print(f"PASS. {count} local links including {fragments} fragments")


if __name__ == "__main__":
    main()
