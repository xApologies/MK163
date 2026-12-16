"""Check the Live 008 route, register, preserved source and changed Markdown links."""
import argparse
import csv
import hashlib
import io
import json
import posixpath
import re
import subprocess
from pathlib import Path
from urllib.parse import unquote
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[2]
CP = Path(__file__).resolve().parent.relative_to(ROOT).as_posix()
BASE = "8e0a708db86a1898849a861a81159d98ccab18cf"
SRC = "PROVENANCE/WORKSHOP/ORANGE_BLUE_LIVE_008_CUMULATIVE_03/ORIGINAL/"
PREV = "PROVENANCE/WORKSHOP/ORANGE_BLUE_LIVE_007_MASTER_43/ORIGINAL/MK163/"
L2 = "WORLD_CLOCK/L2_WORLD_CIVILIZATION/"
L3 = "WORLD_CLOCK/L3_CHARACTERS_EVENTS/"
STORY = L3 + "EVENTS/ORANGE_BLUE_CITY_INVESTIGATION.md"
REGISTER = L3 + "EVENTS/ORANGE_BLUE_VIOLET_INVESTIGATIVE_AUDIT.md"
LEDGER = "CONTINUITY/BOOK_ORANGE_BLUE_RELATIVE_LEDGER.md"
BOOK = "BOOKS/ORANGE/BOOK_MACRO_OUTLINE.md"
ARC = "BOOKS/ORANGE/ARCS/ARC_005/ARC.md"
CROSS = L2 + "GEOGRAPHY/KINGDOM_CITY_CROSSWALK.md"
SVG = L2 + "PROFESSIONS/CITY69_ANCHORS.svg"
ROUTE = "52 → 70 → 50 → 69 → 49"
TRANSIT = "21 → 46 → 49 → 52"
NAV = ["AGENTS.md", "README.md", "WORLD_CLOCK/CURRENT_MODEL_INDEX.md", L2 + "README.md",
       "BOOKS/ORANGE/BOOK_OVERVIEW.md", "CONTINUITY/SERIES_STATE_AND_EVENT_LEDGER.md"]


def require(value, error):
    if not value:
        raise ValueError(error)


def git(*args):
    return subprocess.check_output([options.git, *args], cwd=ROOT)


def text(path):
    return (ROOT / path).read_text(encoding="utf-8")


def baseline(path):
    return git("show", BASE + ":" + path).decode().replace("\r\n", "\n")


def contains(doc, *terms):
    for term in terms:
        require(term in doc, f"Missing {term!r} in {doc[:75]}")


def by_city(rows):
    by_id = {}
    for hub, city, case, female, male in rows:
        require(int(city) not in by_id, f"Duplicate city {city}")
        by_id[int(city)] = (hub, case, int(female), int(male))
    require(len(by_id) == 15, "Expected fifteen distinct cities")
    return by_id


def cases():
    rows = list(csv.reader(io.StringIO(text(SRC + "EXPECTED_REGISTRY.csv"))))[1:]
    published = [[s.strip() for s in row.strip("|").split("|")] for row in text(REGISTER).splitlines()
                 if re.match(r"^\| (?:I{1,3}|Additional) \|", row)]
    observed = by_city(published)
    require(observed == by_city(rows), "Registry differs from fixture")
    before = by_city(list(csv.reader(io.StringIO(text(
        "PROVENANCE/WORKSHOP/MK163_BLUE_VIOLET_LIVE_006/ORIGINAL/AUDIT_REGISTRY.csv"))))[1:])
    require({city for city in observed if observed[city] != before.get(city)} == {49, 69},
            "Unexpected case reassignment")
    require(observed[49] == before[69] and observed[69] == before[49], "Sibling transfer")
    require([sum(row[i] for row in observed.values()) for i in (2, 3)] == [11, 6], "Victim totals")
    hub = {n: row for n, row in observed.items() if row[0] == "I"}
    require(set(hub) == {52, 70, 50, 69, 49} and sum(f+m for _, _, f, m in hub.values()) == 6,
            "Hub I membership")
    for path in (REGISTER, BOOK, ARC, ARC.replace("005", "006"), LEDGER):
        contains(text(path), "1 kg White Genesis Crystal plus money", "Cities 69 and 55")
    contains(text(REGISTER), "no approved aggregate mass", "actual payment", "birth order OPEN",
             "eleven and thirteen", "City 49 has one female victim", "City 69 has a brother and sister")


def beats(doc):
    return re.findall(r"^\| (OB-\d{3}A?) \| (.+)$", doc, re.M)


def chronology():
    old, new = beats(baseline(LEDGER)), beats(text(LEDGER))
    ids = [f"OB-{n:03d}" for n in range(1, 24)]
    require([r[0] for r in new] == ids[:18] + ["OB-018A"] + ids[18:], "Beat order")
    now = dict(new)
    require([k for k, v in old if v != now[k]] == [ids[1], *ids[17:]], "Unexpected beat edit")
    contains(now["OB-002"], ROUTE, "dungeon", "King facepalms", "37, 67, 66 and 35")
    contains(now["OB-003"], "City 21 → City 46 → City 49 → City 52", "three days")
    contains(now["OB-018"], "Another couple", "departure for City 50", "ocean scent")
    contains(now["OB-018A"], "City 50", "Orange Genesis mine", "male case", "next episode")
    contains(now["OB-019"], "After City 50", "rumors precede arrival in City 69",
             "spread from City 49 to City 69")
    contains(now["OB-020"], "City 69", "eight spokes", "White District", "triage", "Helkir")
    contains(now["OB-021"], "No formal audit in City 69", "White noble", "Yellow family",
             "Neither sibling", "eleven and thirteen", "no actionable clue")
    contains(now["OB-022"], "father", "female case in City 49", "Black Vaelith", "Black Sprite")
    contains(now["OB-023"], "City 49 is under quarantine", "only illi and Kaira enter on foot",
             "delegation camps outside")
    for path in [*NAV, BOOK, ARC, STORY, LEDGER, CROSS, REGISTER]:
        doc = text(path)
        contains(doc, ROUTE, "City 50", "City 49")
        contains(doc.lower(), "next episode to develop", "furthest outlined event")
        contains(doc, "on foot", "outside", "quarantine")
        if path != REGISTER:
            contains(doc.replace("City ", ""), TRANSIT)
    for path in (BOOK, ARC, CROSS, STORY):
        contains(text(path), "Orange Genesis mine", "orange circle", "Kingdom 1",
                 "Red, Orange, Yellow, Green, Blue and Violet", "Mine ownership remains OPEN")
    contains(text(CROSS), "City 49 is transit only", "| 69 | Small city", "| 49 | Small city",
             "Red, Orange and Yellow landed ranks", "general Crown control")
    contains(text("PROVENANCE/OPEN_QUESTIONS_CURRENT.md"), "hub-i-suspicion", "OPEN for author review",
             "by City 50", "No deadline", "City 42")
    story = text(STORY)
    require(re.findall(r"^## City (\d+) ·", story, re.M)[-4:] == ["50", "69", "69", "49"], "Headings")
    contains(story, "then leave for City 50", "City 42 is the onward direction outside Hub I",
             "No leg, duration, stop or arrival", "on the approach to City 69",
             "from City 49 to City 69", "No link to the kidnapping is established")
    siblings = story.split('id="city-69-family"')[1].split('id="city-49-entry"')[0]
    contains(siblings, "no formal audit in City 69", "White noble", "Yellow-ranked", "eleven and thirteen",
             "Neither received", "Bored", "optional detail", "no actionable clue", "frustrated")
    contains(story.split('id="city-49-entry"')[1], "female abductee", "house is unassigned",
             "only illi and Kaira enter on foot", "delegation camps outside", "lockdown remains")
    for path in (L2 + "BIOLOGY/AFFLICTED.md", L2 + "PROFESSIONS/ARCHITECTS_AND_VELIS.md"):
        contains(text(path), "from City 49 to City 69", "city-69-containment")
    contains(text(L2 + "PROFESSIONS/HELKIR.md"), "City 69 triage")
    contains(text(L3 + "EVENTS/KAIRA_ORANGE_GREEN_CERTIFICATIONS.md"), "City 69 triage", "76/91")
    contains(text(L3 + "CHARACTERS/KAIRA.md"), "in City 69 and on the way to City 49")
    contains(text(L3 + "CHARACTERS/ILLI_NATIVE_GENESIS_EXPRESSION.md"), "Yellow siblings outside City 69",
             "remaining female case in City 49")
    for path in (BOOK, ARC, LEDGER, STORY, REGISTER):
        contains(text(path), "#hub-i-suspicion")


def diagram():
    raw = text(SVG)
    doc = ET.fromstring(raw)
    require(doc.findtext("{*}title").startswith("City 69 containment."), "Accessible title")
    require(any((node.text or "").startswith("City 69 ") for node in doc.findall("{*}text")), "Caption")
    require(raw.count("City 69") == 2 and raw.replace("City 69", "City 49") ==
            baseline(PREV + "CITY49_ANCHORS.svg"), "Only two schematic labels may differ")
    for path in (STORY, L2 + "PROFESSIONS/ARCHITECTS_AND_VELIS.md"):
        contains(text(path), "CITY69_ANCHORS.svg", "City 69 schematic", "eight spokes")


def preservation():
    before, after = baseline(STORY), text(STORY)
    start = "## City 52 · Friends"
    stop = "then leave for City"
    require(before.split(start)[1].split(stop)[0] == after.split(start)[1].split(stop)[0],
            "Unexpected change in City 52 or 70")
    for source, target in ((before, after), (baseline(BOOK), text(BOOK))):
        require(re.findall(r"Day \d+", source) == re.findall(r"Day \d+", target), "Absolute dates")
    for marker in ("The brother and sister are children", "- **Triage is operating.",
                   "- **Distributed construction is underway concurrently."):
        require(next(row for row in before.splitlines() if row.startswith(marker)) in after, marker)
    for path in (BOOK, ARC, *NAV):
        boundary = "The earlier discussion milestone" if path in NAV else "\n---\n"
        require(text(path).split(boundary, 1)[1] == baseline(path).split(boundary, 1)[1],
                ("Retained history", path))
    require(text("PROVENANCE/OPEN_QUESTIONS_CURRENT.md").endswith(
        baseline("PROVENANCE/OPEN_QUESTIONS_CURRENT.md")), "Earlier open register")
    contains(text(ARC), "traveling workstation remain unbuilt")
    contains(text(BOOK), "Red versus Yellow OPEN", "City 50", "Violet informant")


def links(paths):
    targets, anchors, count, fragments = set(), {}, 0, 0
    for path in paths:
        if not path.endswith(".md") or path.startswith(SRC):
            continue
        for url in re.findall(r"\]\(([^)\n]+)\)", text(path)):
            if re.match(r"^[a-zA-Z]+:", url):
                continue
            name, _, tag = unquote(url.strip("<>")).partition("#")
            dest = posixpath.normpath(posixpath.join(posixpath.dirname(path), name)) if name else path
            if dest not in targets:
                require((ROOT / dest).exists(), (path, url))
                targets.add(dest)
            count += 1
            if tag and dest.endswith(".md"):
                fragments += 1
                if dest not in anchors:
                    body = text(dest)
                    anchors[dest] = set(re.findall(r'(?:id|name)="([^"]+)"', body))
                    for heading in re.findall(r"^#+ +(.+)$", body, re.M):
                        heading = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", heading)
                        anchors[dest].add(re.sub(r"[^\w -]", "", heading.strip().lower()).replace(" ", "-"))
                require(tag in anchors[dest], (path, url))
    return count, fragments


def check_scope():
    receipt = CP + "/CHANGES.json"
    scope = json.loads(text(receipt))
    manifest = json.loads(text(SRC + "MANIFEST.json"))
    require(len(manifest) == 6, "Source count")
    for name, digest in manifest.items():
        require(hashlib.sha256((ROOT / SRC / name).read_bytes()).hexdigest() == digest, name)
    expected = {path: item["operation"] for path, item in scope["files"].items()}
    expected[receipt] = "A"
    require({p for p in expected if p.startswith(SRC)} ==
            {SRC + name for name in [*manifest, "MANIFEST.json"]}, "Originals")
    for path, item in scope["files"].items():
        raw = (ROOT / path).read_bytes()
        if not path.startswith(SRC):
            raw = raw.replace(b"\r\n", b"\n")
        require(hashlib.sha256(raw).hexdigest() == item["sha256"], path)
    if options.staged or options.revision:
        refs = ["--cached", BASE] if options.staged else [BASE, options.revision]
        diff = git("diff", "--name-status", "--no-renames", *refs).decode().splitlines()
        require({p: op for op, p in (line.split("\t") for line in diff)} == expected, "Scope mismatch")
        git("diff", "--check", *refs)
        git("diff", "--exit-code", *([] if options.staged else [options.revision]), "--", *expected)
        for name in [*manifest, "MANIFEST.json"]:
            p = SRC + name
            require(git("show", (options.revision or "") + ":" + p) == (ROOT / p).read_bytes(), p)
    return expected


def main():
    paths = check_scope()
    cases()
    chronology()
    diagram()
    preservation()
    stale = re.compile(
        r"52\s*(?:→|,)\s*70\s*(?:→|,)\s*49|Cities 49 and 55|City 49(?:’s)? (?:Yellow |unsuppressed )?siblings"
        r"|City 69 (?:entry|under lockdown|under quarantine)|(?:inside|enter(?:ed)?) City 69"
        r"|City 50 (?:is |remains )?(?:still |the )?(?:prospective|ahead|last stop|final stop)"
        r"|(?:leave|departure) for City 49|(?:spread|spreads) from (?:City )?69 to (?:City )?49"
        r"|CITY49_(?:FAMILY|CONTAINMENT|ANCHORS|ARRIVAL)|CITY69_ARRIVAL|CITY70_TO_49|HUB_I_ROUTE\.md"
        r"|Master 43 governs the current frontier", re.I)
    for path in paths:
        if path.endswith(".md") and not path.startswith(("PROVENANCE/", "CHECKPOINTS/")):
            match = stale.search(text(path))
            require(not match, (path, match))
    count, fragments = links(paths)
    print(json.dumps(dict(status="PASS", cities=15, female=11, male=6, hub_I_victims=6, beats=24,
                          changed_cases=[49, 69], links=count, fragments=fragments,
                          added=list(paths.values()).count("A"), modified=list(paths.values()).count("M"),
                          checked=options.revision or ("index" if options.staged else "workspace"))))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--git", default="git")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--staged", action="store_true")
    group.add_argument("--revision", help="Check a commit or fetched ref that matches the checkout")
    options = parser.parse_args()
    main()
