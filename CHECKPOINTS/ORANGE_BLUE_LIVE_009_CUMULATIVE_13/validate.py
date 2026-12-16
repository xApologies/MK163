"""Verify the Live 009 integration at its matched checkout. Requires Git, Pillow and pypdf."""
import argparse
import csv
import hashlib
import io
import json
import os
import posixpath
import re
import subprocess
import zipfile
from decimal import Decimal
from pathlib import Path
from urllib.parse import unquote

from PIL import Image
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[2]
BASE = "52a4fafcabdbeade151dc321808e02e27a04cbfa"
NAME = "ORANGE_BLUE_LIVE_009_CUMULATIVE_13"
CP = "CHECKPOINTS/" + NAME + "/"
SRC = "PROVENANCE/WORKSHOP/" + NAME + "/ORIGINAL/"
L2 = "WORLD_CLOCK/L2_WORLD_CIVILIZATION/"
EVENTS = "WORLD_CLOCK/L3_CHARACTERS_EVENTS/EVENTS/"
MOUNTS = L2 + "ENVIRONMENT/PRESTIGE_MOUNTS/"
STORY = EVENTS + "ORANGE_BLUE_CITY_INVESTIGATION.md"
REGISTER = EVENTS + "ORANGE_BLUE_VIOLET_INVESTIGATIVE_AUDIT.md"
LEDGER = "CONTINUITY/BOOK_ORANGE_BLUE_RELATIVE_LEDGER.md"
MACRO = "BOOKS/ORANGE/BOOK_MACRO_OUTLINE.md"
ARC = "BOOKS/ORANGE/ARCS/ARC_005/ARC.md"


def check(ok, reason):
    if not ok:
        raise ValueError(reason)


def git(*args):
    return subprocess.check_output([os.environ.get("GIT_EXE", "git"), *args], cwd=ROOT)


def text(path):
    return (ROOT / path).read_text(encoding="utf-8-sig")


def before(path):
    return git("show", BASE + ":" + path).decode("utf-8").replace("\r\n", "\n")


def sha(data):
    return hashlib.sha256(data).hexdigest()


def contains(body, *terms):
    for term in terms:
        check(term in body, term)


def sources(receipt, archive):
    manifest = json.loads(text(SRC + "MANIFEST.json"))
    active = {k for k in manifest if not k.startswith("archive/")}
    check(len(manifest) == 55 and len(active) == 23, "Source counts")
    if archive:
        check(sha(archive.read_bytes()) == receipt["archive_sha256"], "Archive digest")
        with zipfile.ZipFile(archive) as z:
            names = z.namelist()
            check(len(names) == 56 and set(names) == set(manifest) | {"MANIFEST.json"}, "Archive inventory")
            check(z.read("MANIFEST.json") == (ROOT / SRC / "MANIFEST.json").read_bytes(), "Manifest")
            for name, digest in manifest.items():
                check(sha(z.read(name)) == digest, name)
        print("Local archive CRC, manifest and 55 SHA-256 checks passed")
    expected = {SRC + "MANIFEST.json"}
    for name in active:
        if name.endswith((".png", ".pdf")):
            target = name
        else:
            target = SRC + name + (".txt" if name.startswith(MOUNTS) else "")
        check(sha((ROOT / target).read_bytes()) == manifest[name], target)
        expected.add(target)
    check({p for p in receipt["files"] if p.startswith((SRC, MOUNTS))} ==
          expected | {MOUNTS + "README.md", MOUNTS + "GENESIS_ENHANCED/README.md"}, "Evidence and media")
    print("23 publishable source members verified plus original manifest")


def catalogues():
    collections = [
        ("", "MK163_Prestige_Mounts.pdf",
         "01_Vaerath 02_Aeloran 03_Theryx 04_Oryndal 06_Draveth 07_Elyrien"),
        ("GENESIS_ENHANCED/", "MK163_Genesis_Enhanced_Mounts.pdf",
         "01_Veyrion 02_Nocthyr 03_Auryth 05_Vaeloryn"),
    ]
    hashes = set()
    for directory, pdf, plates in collections:
        prefix = MOUNTS + directory
        body = text(prefix + "README.md")
        for line in text(SRC + prefix + "README.md.txt").splitlines():
            check(line in body, line)
        names = plates.split()
        pages = PdfReader(ROOT / prefix / pdf).pages
        check(len(pages) == len(names), pdf)
        check(re.findall(r"!\[.*?\]\(portraits/(.*?)\.png\)", body) == names, prefix)
        for page, stem in zip(pages, names):
            number, species = stem.split("_")
            check(re.search(r"PLATE\s+" + number + r"\s+" + species + r"\b", page.extract_text()), stem)
            contains(body, 'id="' + species.lower() + '"', "## " + number + " · " + species)
            path = ROOT / prefix / "portraits" / (stem + ".png")
            with Image.open(path) as im:
                check(im.format == "PNG" and im.size == (1536, 1024), path)
                im.verify()
            hashes.add(sha(path.read_bytes()))
        check(not re.search(r"Glassfin|Skyborne", body, re.I), "withdrawn design")
    check(len(hashes) == 10, "Portrait uniqueness")
    contains(text(MOUNTS + "README.md"), "hornless brow", "quadrupeds", "City 50")
    contains(text(MOUNTS + "GENESIS_ENHANCED/README.md"), "No conscious Shaping",
             "Gold refers to appearance only", "No particular chromatic expression")
    roads = text(L2 + "INFRASTRUCTURE/ROADS_WILDS_AND_SECURITY.md")
    contains(roads, "drivable floating vehicles", "Hand carts", "rickshaws", "Day 217", "freight provider")
    print("Ten distinct original portraits, two PDFs (6 + 4 pages), profiles and transport passed")


def investigation():
    fixture = "PROVENANCE/WORKSHOP/ORANGE_BLUE_LIVE_008_CUMULATIVE_03/ORIGINAL/EXPECTED_REGISTRY.csv"
    expected = list(csv.reader(io.StringIO(text(fixture))))[1:]
    rows = [[s.strip() for s in line.strip("|").split("|")] for line in text(REGISTER).splitlines()
            if re.match(r"^\| (I{1,3}|Additional) \|", line)]
    check(len(rows) == 15 and sorted(rows) == sorted(expected), "Case register")
    check([sum(int(row[i]) for row in rows) for i in (3, 4)] == [11, 6], "Victim totals")
    contains(text(REGISTER), "1 kg White Genesis Crystal plus money", "Author knowledge only",
             "City 42 remains outside", "Yellow-ranked noble", "escape attempt", "Violet’s informant")
    pattern = r"^\| OB-(\d{3}A?) \| .+$"
    ordered = re.findall(pattern, text(LEDGER), re.M)
    check(ordered == sorted([f"{n:03}" for n in range(1, 41)] + ["018A", "022A"]), "Ledger order")
    old = dict((m[1], m[0]) for m in re.finditer(pattern, before(LEDGER), re.M))
    beats = dict((m[1], m[0]) for m in re.finditer(pattern, text(LEDGER), re.M))
    check(len(old) == 24 and {k for k in old if old[k] != beats[k]} ==
          {"018A", "020", "021", "023"}, "Unexpected change to prior relative rows")
    for key, terms in {
        "018A": ["31-year-old", "guards", "Vaerath", "neither sees nor smells"],
        "020": ["audit", "two days", "Green District", "exhausted", "eight spokes"],
        "021": ["Neither sibling", "no actionable clue"], "022A": ["mass healing", "gates"],
        "023": ["on foot", "camps outside"], "024": ["civic center", "rejoin"],
        "025": ["maintenance crew", "No interview or lead"], "026": ["Genesis Veil", "Link", "velis"],
        "027": ["coma", "Duration OPEN"], "028": ["Kaira unconscious"],
        "029": ["scattered cases", "abecca roasting"], "030": ["escape attempt", "Red noble"],
        "031": ["wakes", "67 → 37"], "032": ["80%", "three-day"], "033": ["second", "stylus"],
        "034": ["17 days", "leave"], "035": ["Orange or Yellow", "second dungeon expedition"],
        "036": ["five adventurers", "three bonded companions"], "037": ["1–7", "17 days underground"],
        "038": ["8–10", "Y007"], "039": ["11–17", "already home"],
        "040": ["before the interview", "separate Yellow noble", "Violet’s informant"],
    }.items():
        contains(beats[key], *terms)
    story = text(STORY)
    contains(story, "21 → 46 → 49 → 52", "52 → 70 → 50 → 69 → 49", "49 → 42 → 67 → 37",
             "Orange Genesis Crystals exclusively", "Green lead", "Both are small cities",
             "no citywide cure in City 69", "existing velis network", "AERA-S-0423",
             "Optical Veiling", "little structural damage", "no survivor interview",
             "directly from City 67 to City 37", "three-day public Crown audit",
             "precision engraving stylus", "second dungeon expedition", "Genesis Shields",
             "already home", "No proposed clue", "Violet’s informant")
    for path in [MACRO, ARC, LEDGER, STORY]:
        contains(text(path), "before the interview", "City 37", "D14", "Genesis Veil", "Vaerath", "abecca")
    for path in ["AGENTS.md", "README.md", "WORLD_CLOCK/CURRENT_MODEL_INDEX.md",
                 "BOOKS/ORANGE/BOOK_OVERVIEW.md", "CONTINUITY/SERIES_STATE_AND_EVENT_LEDGER.md", L2 + "README.md"]:
        contains(text(path).split("---")[0], "second City 37", "before the interview", "Live 009", "D14")
        check(text(path).split("## Earlier records and their scope", 1)[1].split("\n\n", 2)[-1] ==
              before(path).split("## Earlier records and their scope", 1)[1].split("\n\n", 2)[-1], path)
    for path, marker in [(MACRO, '<a id="green-arc-current">'), (ARC, "## Previous Blue contract"),
                         (L2 + "TECHNOLOGY/CARDSMITHING_AND_FABRICATION.md", "### Workstation at the Green")]:
        check(marker in text(path) and text(path).split(marker)[1:] == before(path).split(marker)[1:], path)
    print("15 cities, 17 victims (11 female, 6 male), 42 ordered relative entries and prior history passed")


def route():
    rows = list(csv.DictReader(io.StringIO(text(SRC + "review/D14_ROUTE.csv"))))
    nodes = "R001 R030 R040 O030 Y014 Y015 Y025 Y007".split()
    edges = "E0003 E0037 E0711 E0733 E0310 E0212 E0209".split()
    check(len(rows) == 7, "D14 length")
    total = Decimal(0)
    for i, row in enumerate(rows):
        check((row["from"], row["to"], row["edge"]) == (nodes[i], nodes[i + 1], edges[i]), row)
        total += Decimal(row["passage_mi"])
        check(total == Decimal(row["cumulative_mi"]), row)
    check(total == Decimal("9.336167"), total)
    contains(text(STORY), " → ".join(nodes[:5]), " → ".join(nodes[4:7]),
             "then visit Y007", "6.405297 miles", "9.336167 miles", "17 days after the first estate visit")
    print("D14 extract passed all seven edges and cumulative distances through Y007")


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
                check((ROOT / dest).exists(), (path, url))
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
                check(tag in anchors[dest], (path, url))
    return count, fragments


def main():
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--staged", action="store_true")
    mode.add_argument("--revision", help="Verify a commit against a matching checkout")
    parser.add_argument("--archive", type=Path, help="Also verify all local recovery members")
    args = parser.parse_args()
    manifest = CP + "CHANGES.json"
    receipt = json.loads(text(manifest))
    check(receipt["base"] == BASE, "Baseline")
    expected = {p: item["operation"] for p, item in receipt["files"].items()}
    expected[manifest] = "A"
    check(list(expected.values()).count("A") == 30 and list(expected.values()).count("M") == 33
          and len(expected) == 63, "Scope counts")
    for path, item in receipt["files"].items():
        check(not path.startswith(("_art/", "_inbox/", "archive/", "BOOKS/RED/", "VISUALS/")), path)
        check(not path.endswith((".zip", ".svg")) and "DUNGEON_ATLAS/" not in path, path)
        raw = (ROOT / path).read_bytes()
        if not path.startswith(SRC) and path.endswith((".md", ".py", ".gitattributes")):
            raw = raw.replace(b"\r\n", b"\n")
        check(sha(raw) == item["sha256"], path)
        if path.endswith(".md") and not path.startswith((SRC, CP)):
            check(not re.search(r"next episode to develop|furthest outlined event|no formal audit in City 69"
                                r"|11[–-]13 days|52 → 70 → 49 → 69 → 50|City 42 is the onward direction"
                                r"|No purchase or transport of the new table|she has yet to purchase, receive",
                                text(path), re.I), "Stale wording in " + path)
    if args.staged or args.revision:
        refs = ["--cached", BASE] if args.staged else [BASE, args.revision]
        diff = git("diff", "--name-status", "--no-renames", *refs).decode().splitlines()
        check({p: op for op, p in (line.split("\t") for line in diff)} == expected, "Scope mismatch")
        git("diff", "--check", *refs)
        git("diff", "--exit-code", *([] if args.staged else [args.revision]), "--", *expected)
        # Compare the actual indexed or fetched blobs with the hashes, independently of the checkout.
        blobs = git("ls-files", "-s", "-z") if args.staged else git("ls-tree", "-rz", args.revision)
        index = {}
        for record in blobs.decode().split("\0"):
            if record:
                meta, path = record.split("\t", 1)
                index[path] = meta.split()[1 if args.staged else 2]
        for path in expected:
            raw = (ROOT / path).read_bytes()
            if not path.startswith(SRC) and path.endswith((".md", ".py", ".gitattributes")):
                raw = raw.replace(b"\r\n", b"\n")
            blob = hashlib.sha1(b"blob %d\0" % len(raw) + raw).hexdigest()
            check(index.get(path) == blob, "Git blob " + path)
            if path.endswith((".png", ".pdf")):
                check(list(index.values()).count(blob) == 1, "Duplicate media " + path)
        print("Exact Git scope and 63 blobs passed")
    sources(receipt, args.archive)
    catalogues()
    investigation()
    route()
    local, fragments = links(expected)
    print(f"PASS. {local} local links, including {fragments} fragments")


if __name__ == "__main__":
    main()
