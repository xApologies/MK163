"""Recheck the Master 43 integration against the published pre-integration baseline."""
import argparse
import csv
import hashlib
import io
import json
import math
import posixpath
import re
import subprocess
import zipfile
from pathlib import Path
from urllib.parse import unquote
from xml.etree import ElementTree

root = Path(__file__).resolve().parents[2]
cp = Path(__file__).resolve().parent
base = "5812281129851edf8bd3b16cea6a8617465102ea"
l2 = "WORLD_CLOCK/L2_WORLD_CIVILIZATION/"
events = "WORLD_CLOCK/L3_CHARACTERS_EVENTS/EVENTS/"
macro = "BOOKS/ORANGE/BOOK_MACRO_OUTLINE.md"
blue = "CONTINUITY/BOOK_ORANGE_BLUE_RELATIVE_LEDGER.md"
orange = "CONTINUITY/BOOK_ORANGE_RUNNING_DAY_LEDGER.md"
red = "CONTINUITY/RED_RUNNING_DAY_LEDGER.md"
arc = "BOOKS/ORANGE/ARCS/ARC_005/ARC.md"


def check(condition, detail):
    if not condition:
        raise ValueError(detail)


def read(path):
    return (root / path).read_text(encoding="utf-8")


def git(*args):
    return subprocess.check_output([options.git, *args], cwd=root)


def old(path):
    return git("show", base + ":" + path).decode().replace("\r\n", "\n")


def need(path, *terms):
    doc = read(path)
    for term in terms:
        check(term in doc, (path, term))


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def archive_check(z, files):
    check(z.testzip() is None, "CRC")
    check(len(z.namelist()) == len(set(z.namelist())), "duplicate ZIP member")
    check(set(z.namelist()) == set(files) | {"MANIFEST.json"}, "ZIP path set")
    for name, expected in files.items():
        check(digest(z.read(name)) == expected, name)


def sources():
    data = json.loads(read(cp / "SOURCE_MAP.json"))
    master = data["verification"]
    files = data["files"]
    check(len(files) == 36 == len({info["path"] for info in files.values()}), "source count")
    check(len({info["sha256"] for info in files.values()}) == len(files), "duplicate content")
    for name, info in files.items():
        check(name in ("executable.md", "CONTINUITY.md", "README.md") or name.startswith("MK163/"), name)
        check(digest((root / info["path"]).read_bytes()) == info["sha256"], name)
        if options.index:
            check(digest(git("show", ":" + info["path"])) == info["sha256"], name)
    for n in ("Live005", "Live006"):
        prefix = "MK163/" + n + "/"
        manifest = json.loads(read(files[prefix + "MANIFEST.json"]["path"]))
        items = manifest.get("sha256", manifest)
        check(len(items) == master["nested"][n]["hashes_verified"], n)
        for name, sha in items.items():
            check(files[prefix + name]["sha256"] == sha, name)
    need(files["MK163/Live006/README.md"]["path"], master["nested"]["Live005"]["sha256"])
    if options.archive:
        check(digest(options.archive.read_bytes()) == master["archive_sha256"], "archive hash")
        with zipfile.ZipFile(options.archive) as z:
            check(digest(z.read("MANIFEST.json")) == master["root_manifest_sha256"], "root manifest")
            manifest = json.loads(z.read("MANIFEST.json"))
            check(len(manifest) == master["root_verified"] == 145, "manifest count")
            archive_check(z, manifest)
            for k, info in files.items():
                check(manifest[k] == info["sha256"], k)
            for n, info in master["nested"].items():
                raw = z.read("sources/" + n + "_original.zip")
                check(digest(raw) == info["sha256"], n)
                with zipfile.ZipFile(io.BytesIO(raw)) as sub:
                    child = json.loads(sub.read("MANIFEST.json"))
                    archive_check(sub, child.get("sha256", child))
                    for name in sub.namelist():
                        check(sub.read(name) == z.read(f"MK163/{n}/{name}"), name)
    upstream = json.loads(read(cp / "UPSTREAM_REFERENCE.json"))
    check(upstream["commit"] == "d4eb1809a99bb99b79e540c65ccbddf50336c505" and
          len(upstream["files"]) == 7, "AERA pin")
    if options.aera:
        for path, item in upstream["files"].items():
            check(digest(git("-C", str(options.aera), "show", upstream["commit"] + ":" + path))
                  == item["sha256"], path)
    return files


def economy():
    price = l2 + "ECONOMY/GENESIS_CRYSTAL_MARKET_PRICES.md"
    rows = [list(map(str.strip, line.strip("|").split("|")))
            for line in read(price).splitlines() if line.startswith("| ")][1:8]
    colors = "Red Orange Yellow Green Blue Violet White".split()
    check([r[0] for r in rows] == colors, "price order")
    for row, kg in zip(rows, (200, 350, 600, 1100, 2300, 5000, 73000)):
        check([float(s.replace(",", "")) for s in row[1:4]] == [kg, kg / 10, kg / 1000], row)
        if row[0] == "White":
            check(row[4:] == ["excluded", "excluded"], row)
        else:
            check([int(s.replace(",", "")) for s in row[4:]] == [kg * 2 // 5, kg // 25], row)
    check(73000 * 7 == 511000 and 73000 * (6 + 1 + 1) == 584000, "raw inputs")
    check(math.ceil(584000 / (100 * 2000 / 7)) == 21, "illustrative full shares")
    need(l2 + "ECONOMY/CURRENCY_AND_COMMODITY_EXCHANGE.md", "87–90% of harvesting", "70–80%",
         "ownership", "outside ordinary exchange inventory", "specialty broker")
    need(l2 + "TECHNOLOGY/ALCHEMY_AND_MATERIAL_SCIENCE.md", "6 × 1 kg", "511,000",
         "1 kg of White Dust", "584,000", "No fixed finished price", "AERA-S-0347")
    need(l2 + "TECHNOLOGY/ALCHEMICAL_TABLES_AND_HOUSES.md", "six table-owned White",
         "one central slab-owned White", "24 configurable")
    need(l2 + "BIOLOGY/LONGEVITY.md", "150 years", "250–270", "400–500", "700")
    need(l2 + "BIOLOGY/NEUROGENESIS_AND_CHROMATIC_POTIONS.md", " → ".join(colors[:6]),
         "mutually exclusive", "circulation")
    need(l2 + "TECHNOLOGY/GENESIS_CRYSTALS_DUST_AND_VAEN.md", "150 g was never approved", "7 mm")
    need(l2 + "TECHNOLOGY/CARDSMITHING_AND_FABRICATION.md", "24 configurable Genesis Crystal anchors",
         "six per side", "Spatial locking sigils", "unfired", "two projection styluses", "Day 1013",
         "3,100 eln", "60 eln", "50 eln", "3,210 eln", "15 eln each", "Four by six feet")
    check(3100 + 4 * 15 + 50 == 3210, "desk and tools")


def cases(files):
    source = files["MK163/Live006/AUDIT_REGISTRY.csv"]["path"]
    rows = list(csv.reader(io.StringIO(read(source))))[1:]
    reg = events + "ORANGE_BLUE_VIOLET_INVESTIGATIVE_AUDIT.md"
    published = [[s.strip() for s in line.split("|")[1:-1]] for line in read(reg).splitlines()
                 if line.startswith("| ")][2:]
    check(published == rows and len(set(r[1] for r in rows)) == len(rows) == 15, "registry mismatch")
    check([sum(int(r[k]) for r in rows) for k in (3, 4)] == [11, 6], "victim counts")
    for hub, cities, count in (("I", [52, 70, 49, 50, 69], 6), ("II", [37, 67, 66, 35], 4),
                               ("III", [26, 64, 27], 3), ("Additional", [42, 54, 55], 4)):
        members = [r for r in rows if r[0] == hub]
        check([int(r[1]) for r in members] == cities and
              sum(int(r[3]) + int(r[4]) for r in members) == count, hub)
    need(reg, "two sisters; children", "brother and sister", "joint versus separate", "73,000")
    green = events + "ORANGE_GREEN_RANSOM_EVIDENCE.md"
    for path in (reg, macro, arc, green, blue, "BOOKS/ORANGE/ARCS/ARC_004/ARC.md",
                 "CONTINUITY/BOOK_ORANGE_GREEN_RELATIVE_LEDGER.md", "BOOKS/ORANGE/ARCS/ARC_006/ARC.md"):
        need(path, "1 kg White Genesis Crystal plus money")
    need(green, "recurring Genesis suppression", "Crown vaults")
    check(read(green).split("## City44")[1:] == old(green).split("## City44")[1:], "Green testimony")
    svg = files["MK163/CITY49_ANCHORS.svg"]["path"]
    doc = ElementTree.parse(root / svg)
    check([g.get("transform") for g in doc.iter() if g.get("transform", "").startswith("rotate")]
          == [f"rotate({i})" for i in range(0, 360, 45)], "schematic")


def continuity():
    def rows(doc):
        return re.findall(r"^\| (\d+) \| ([^|]+ \| [^|]+ \| [^|]+ \| [^|]+) \| (.+) \|$", doc, re.M)
    a, b = rows(old(red)), rows(read(red))
    check([int(t[0]) for t in b] == list(range(1638)), "Red day count")
    check([t[:2] for t in a] == [t[:2] for t in b], "Red coordinates")
    check([int(x[0]) for x, y in zip(a, b) if x != y] == [899, 901], "Red events")
    check(sum(x != y for x, y in zip(old(red).splitlines(), read(red).splitlines())) == 2 and
          len(old(red).splitlines()) == len(read(red).splitlines()), "Red scope")
    for day, terms in ((899, ["50 eln", "3,210 eln", "precision engraving stylus", "Genesis Chalk",
                              "four blank gold plates", "two reference/hybrid pairs"]),
                       (900, ["plates", "installs"]), (901, ["dissolves", "gold", "recessed channel"]),
                       (902, ["inspects", "preparatory engraving"]), (1013, ["two additional"])):
        check(all(t in b[day][2] for t in terms), day)
    check(read(orange) == old(orange), "Orange daily ledger")
    check([int(d) for d in re.findall(r"^\| (\d+) \|", read(orange), re.M)] ==
          list(range(1637, 1801)), "Orange dates")
    check([int(n) for n in re.findall(r"^\| OB-(\d+)", read(blue), re.M)] == list(range(1, 24)), "OB rows")
    cert = events + "KAIRA_ORANGE_GREEN_CERTIFICATIONS.md"
    scores = re.findall(r"^\|\d\d\|[^|]+\|(\d)\|[^|]+\|(\d)\|$", read(cert), re.M)
    check(len(scores) == 13 and [sum(int(r[k]) for r in scores) for k in (0, 1)] == [77, 76]
          and scores[5][1] == scores[6][1] == "5", "Registry")
    need(cert, "carried most", "no healer education")
    need(macro, "54/77/76", "80 hours", "Day 1801", "palace shrug", "60–70%", "72 Chainmail Robes",
         "temporary luxury lodging", "Yellow restoration/Binding", "three days", "unbuilt")
    story = events + "ORANGE_BLUE_CITY_INVESTIGATION.md"
    for path in (story, macro, blue):
        need(path, "52 → 70 → 49 → 69 → 50", "abecca", "fireworks", "Raeon",
             "Coherence", "Resolution", "Genesis Link", "eight-spoke" if path == macro else "eight spokes")
    need(story, "21 → 46 → 49 → 52", "exactly three recollections", "affluent", "meals were good",
         "six ordinary Genesis Cards", "ocean", "Blue overall", "Red versus Yellow remains OPEN",
         "Neither received", "no actionable clue", "both companions", "on foot", "City 50 is next")
    need(l2 + "BIOLOGY/AFFLICTED.md", "13–17 local years", "thirties", "cannot be caught", "self-inheritance")
    need(l2 + "CIVILIZATION/CHROMATIC_DISTRICTS.md", "City 70", "Green District", "OPEN")
    need(l2 + "GEOGRAPHY/RED_VIOLET_DUNGEON_CITY.md", "Red-ranked", "Violet-ranked", "borders")
    need(l2 + "PROFESSIONS/ARCHITECTS_AND_VELIS.md", "concurrently", "four cardinal", "four diagonal")
    for path in ("AGENTS.md", "README.md", "WORLD_CLOCK/CURRENT_MODEL_INDEX.md",
                 "BOOKS/ORANGE/BOOK_OVERVIEW.md", "CONTINUITY/SERIES_STATE_AND_EVENT_LEDGER.md",
                 l2 + "README.md", story, macro, arc, blue, events + "CHAINMAIL_ROBE_AND_AGE_OF_KNOWLEDGE.md",
                 "WORLD_CLOCK/L3_CHARACTERS_EVENTS/CHARACTERS/KAIRA.md"):
        need(path, "City 69", "on foot", "outside", "City 50", "lockdown")
    check(old(arc).split("## Previous Blue contract")[1] ==
          read(arc).split("## Previous Blue contract")[1], "archived contract")


def links(paths):
    checked, anchors, defects = 0, {}, []
    for path in paths:
        if not path.endswith(".md") or "/ORIGINAL/" in path:
            continue
        for dest in re.findall(r"\]\(([^)\n]+)\)", read(path)):
            if re.match(r"^[a-zA-Z]+:", dest):
                continue
            href, _, frag = unquote(dest.strip("<>")).partition("#")
            ref = posixpath.normpath(posixpath.join(posixpath.dirname(path), href)) if href else path
            checked += 1
            if not (root / ref).exists():
                defects.append((path, dest))
            elif frag and ref.endswith(".md"):
                if ref not in anchors:
                    doc = read(ref)
                    anchors[ref] = set(re.findall(r'(?:id|name)="([^"]+)"', doc))
                    for h in re.findall(r"^#+\s+(.+)$", doc, re.M):
                        h = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", h)
                        anchors[ref].add(re.sub(r"[^\w -]", "", h.strip().lower()).replace(" ", "-"))
                if frag not in anchors[ref]:
                    defects.append((path, dest))
    check(not defects, (len(defects), defects[:15]))
    return checked


def verify():
    paths = json.loads(read(cp / "CHANGES.json"))
    allowed = set(paths["added"] + paths["modified"])
    check(len(allowed) == sum(len(v) for v in paths.values()) and not paths.get("deleted"), "scope")
    if options.index:
        names = git("diff", "--cached", "--name-status", "--no-renames", base).decode().splitlines()
        check(set(names) == {"A\t" + p for p in paths["added"]} |
              {"M\t" + p for p in paths["modified"]}, "index mismatch")
        git("diff", "--check", "--cached", base)
        git("diff", "--exit-code", "--", *sorted(allowed))
    for p in allowed:
        check((root / p).is_file() and not p.startswith("_") and not p.endswith(".zip"), p)
    for p in paths["modified"]:
        check(not p.startswith(("PROVENANCE/", "CHECKPOINTS/")), "changed historical receipt")
        if p.endswith(".md"):
            check([s for s in old(p).splitlines() if s.startswith(">")] ==
                  [s for s in read(p).splitlines() if s.startswith(">")], p)
    files = sources()
    check({p for p in allowed if p.startswith("PROVENANCE/")} ==
          {v["path"] for v in files.values()}, "unexpected source copy")
    economy()
    cases(files)
    continuity()
    count = links(allowed)
    print(json.dumps(dict(status="PASS", baseline=base, added=len(paths["added"]),
                          modified=len(paths["modified"]), deleted=0, preserved_sources=len(files),
                          local_links=count, red_days=1638, red_event_changes=[899, 901],
                          orange_daily_rows=164, blue_relative_rows=23, cities=15, victims=17,
                          female=11, male=6, archive_checked=bool(options.archive),
                          upstream_checked=bool(options.aera), index_checked=options.index), indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archive", type=Path)
    parser.add_argument("--aera", type=Path)
    parser.add_argument("--git", default="git")
    parser.add_argument("--index", action="store_true")
    options = parser.parse_args()
    verify()
