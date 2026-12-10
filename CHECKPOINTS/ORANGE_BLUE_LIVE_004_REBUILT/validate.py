#!/usr/bin/env python3
"""Scoped Live 004 acceptance gate; standard library only, no source execution.

Reads either working files or the Git index (--staged). Earlier release
validators and their receipts remain frozen. This checks supplied coverage and
the explicit amendment, not the unavailable original workshop transcript.
"""
from __future__ import annotations

import argparse
from collections import Counter
import csv
import hashlib
import io
import json
import os
from pathlib import Path, PurePosixPath
import posixpath
import re
import shutil
import stat
import subprocess
import sys
import unicodedata
from urllib.parse import unquote, urlsplit
import zipfile

BASELINE = "a57c497b11a86531aaeff5f44c2f72559d697c2c"
CP = "CHECKPOINTS/ORANGE_BLUE_LIVE_004_REBUILT"
PV = "PROVENANCE/WORKSHOP/ORANGE_BLUE_LIVE_004_REBUILT"
RECEIPT = CP + "/VALIDATION.json"
CERT = "WORLD_CLOCK/L3_CHARACTERS_EVENTS/EVENTS/KAIRA_ORANGE_GREEN_CERTIFICATIONS.md"
KAIRA = "WORLD_CLOCK/L3_CHARACTERS_EVENTS/CHARACTERS/KAIRA.md"
MACRO = "BOOKS/ORANGE/BOOK_MACRO_OUTLINE.md"
BLUE = "BOOKS/ORANGE/ARCS/ARC_005/ARC.md"
BLUE_LEDGER = "CONTINUITY/BOOK_ORANGE_BLUE_RELATIVE_LEDGER.md"
GREEN = "BOOKS/ORANGE/ARCS/ARC_004/ARC.md"
GREEN_LEDGER = "CONTINUITY/BOOK_ORANGE_GREEN_RELATIVE_LEDGER.md"
D06 = "WORLD_CLOCK/L3_CHARACTERS_EVENTS/EVENTS/ORANGE_GREEN_D06_EXPEDITION.md"
NAV = ["AGENTS.md", "README.md", "WORLD_CLOCK/CURRENT_MODEL_INDEX.md"]
CERT_REFERENCES = NAV + [CERT, KAIRA, MACRO, BLUE, BLUE_LEDGER, GREEN,
    GREEN_LEDGER, "BOOKS/ORANGE/BOOK_OVERVIEW.md",
    "CONTINUITY/SERIES_STATE_AND_EVENT_LEDGER.md",
    "WORLD_CLOCK/L2_WORLD_CIVILIZATION/README.md"]


def git_executable():
    bundled = Path.home() / ".cache/codex-runtimes/codex-primary-runtime/dependencies/native/git/cmd/git.exe"
    if bundled.is_file():
        return str(bundled)
    found = shutil.which("git")
    if found:
        return found
    raise RuntimeError("Git is required on PATH (or in the Codex bundled runtime)")


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def plain(text):
    return re.sub(r"[*_`]", "", text).replace("\r\n", "\n")


def table_rows(text):
    return [[c.strip() for c in line.strip().strip("|").split("|")]
            for line in text.splitlines() if line.lstrip().startswith("|")]


def certification_rows(text):
    return [row for row in table_rows(text)
            if len(row) == 5 and re.fullmatch(r"\d{2}", row[0])]


def active(text):
    markers = ["## Retained preceding record", "## Previous Blue contract",
               "## Previous record — retained", "## Earlier record",
               "## Previous record — historical", "## Historical record",
               "## Retained earlier record", "## Prior record"]
    positions = [text.find(m) for m in markers if m in text]
    return text[:min(positions)] if positions else text


class Gate:
    def __init__(self, root, staged):
        self.root = root
        self.staged = staged
        self.git = git_executable()
        self.env = os.environ.copy()
        git_root = Path(self.git).parent.parent
        helpers = [Path(self.git).parent, git_root / "ucrt64/libexec/git-core",
                   git_root / "mingw64/libexec/git-core", git_root / "ucrt64/bin"]
        self.env["PATH"] = os.pathsep.join(str(p) for p in helpers if p.is_dir()) + os.pathsep + self.env.get("PATH", "")
        self.cache = {}
        self.checks = 0
        self.categories = Counter()
        self.failures = []
        self.notes = []
        self.metrics = {}

    def command(self, args, root=None, check=True):
        proc = subprocess.run([self.git, "-C", str(root or self.root), *args],
                              stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=self.env)
        if check and proc.returncode:
            raise RuntimeError(proc.stderr.decode("utf-8", "replace").strip())
        return proc

    def check(self, category, label, condition, detail=None):
        self.checks += 1
        self.categories[category] += 1
        if not condition:
            self.failures.append({"category": category, "check": label,
                                  "detail": detail})

    def read(self, path, baseline=False):
        key = (path, baseline, self.staged)
        if key not in self.cache:
            if baseline or self.staged:
                ref = BASELINE + ":" + path if baseline else ":" + path
                self.cache[key] = self.command(["show", ref]).stdout
            else:
                self.cache[key] = (self.root / path).read_bytes()
        return self.cache[key]

    def text(self, path, baseline=False):
        return self.read(path, baseline).decode("utf-8-sig").replace("\r\n", "\n")

    def obj(self, path):
        return json.loads(self.text(path))

    def exists(self, path):
        if self.staged:
            return self.command(["cat-file", "-e", ":" + path], check=False).returncode == 0
        return (self.root / path).is_file()

    def names(self, args):
        return set(filter(None, self.command(args).stdout.decode("utf-8").split("\0")))

    def contains(self, category, label, text, patterns):
        cleaned = plain(text)
        missing = [p for p in patterns if not re.search(p, cleaned, re.I | re.S)]
        self.check(category, label, not missing, missing or None)

    def sources(self):
        source_map = self.obj(PV + "/SOURCE_MAP.json")
        members = source_map["members"]
        self.check("source", "24 archive members accounted for", len(members) == 24)
        self.check("source", "Unique archive paths", len({m["archive_path"].casefold() for m in members}) == 24)
        self.check("source", "Eight new and sixteen reused sources", Counter(m["disposition"] for m in members) ==
                   {"NEW_EXACT_SOURCE": 8, "REUSED_EXACT_PRIOR_SOURCE": 16})
        by_name = {m["archive_path"]: m for m in members}
        for m in members:
            data = self.read(m["repository_path"])
            self.check("source", "Source hash " + m["archive_path"], sha256(data) == m["sha256"])
            self.check("source", "Source size " + m["archive_path"], len(data) == m["size_bytes"])
            if m["disposition"] == "REUSED_EXACT_PRIOR_SOURCE":
                self.check("source", "Reused baseline bytes " + m["archive_path"],
                           data == self.read(m["repository_path"], baseline=True))
                self.check("source", "No duplicate carried source " + m["archive_path"],
                           not self.exists(PV + "/ORIGINAL/" + m["archive_path"]))
        supplied = self.obj(PV + "/ORIGINAL/MANIFEST.json")["files"]
        self.check("source", "Supplied manifest has 23 entries", len(supplied) == 23)
        self.check("source", "Manifest covers all except itself", {x["path"] for x in supplied} == set(by_name) - {"MANIFEST.json"})
        for entry in supplied:
            data = self.read(by_name[entry["path"]]["repository_path"])
            self.check("source", "Supplied SHA-256 " + entry["path"], sha256(data) == entry["sha256"])
        self.check("source", "Manifest self hash", sha256(self.read(PV + "/ORIGINAL/MANIFEST.json")) == source_map["manifest_self_hash_recorded"])
        for flag in ["zip_crc_passed", "safe_paths_case_unique_no_symlinks"]:
            self.check("source", "Recorded intake " + flag, source_map[flag] is True)
        archive = self.root / "_inbox" / source_map["archive_filename"]
        if not archive.is_file() and (self.root / "_inbox").is_dir():
            matches = list((self.root / "_inbox").rglob(source_map["archive_filename"]))
            if len(matches) == 1:
                archive = matches[0]
        if archive.is_file():
            self.check("archive", "Original archive hash", sha256(archive.read_bytes()) == source_map["archive_sha256"])
            with zipfile.ZipFile(archive) as zf:
                files = [i for i in zf.infolist() if not i.is_dir()]
                self.check("archive", "ZIP CRC", zf.testzip() is None)
                self.check("archive", "ZIP member inventory", {i.filename for i in files} == set(by_name))
                self.check("archive", "ZIP case-unique paths", len({i.filename.casefold() for i in files}) == len(files))
                for entry in files:
                    path = PurePosixPath(entry.filename)
                    safe = not path.is_absolute() and ".." not in path.parts and "\\" not in entry.filename and ":" not in entry.filename
                    self.check("archive", "Safe ZIP member " + entry.filename, safe and not stat.S_ISLNK(entry.external_attr >> 16))
                    self.check("archive", "ZIP source bytes " + entry.filename,
                               sha256(zf.read(entry)) == by_name[entry.filename]["sha256"])
        else:
            self.notes.append("Original ignored ZIP unavailable at this checkout; all preserved member hashes and intake safety receipt checked.")
        self.metrics.update(source_members=24, supplied_manifest_hashes=23, reused_sources=16, new_sources=8)

    def certification(self):
        rows = list(csv.DictReader(io.StringIO(self.text(PV + "/ORIGINAL/Book_Orange/HELKIR_SCORES.csv"))))
        current = certification_rows(self.text(CERT))
        previous = certification_rows(self.text(CERT, baseline=True))
        self.check("certification", "13 source, old and current stations", len(rows) == len(current) == len(previous) == 13)
        self.check("certification", "Sequential source station IDs", [int(r["station"]) for r in rows] == list(range(1, 14)))
        if len(current) != 13 or len(previous) != 13:
            return
        changed = []
        for source, before, after in zip(rows, previous, current):
            number = int(source["station"])
            self.check("certification", f"Station {number:02} identity and test",
                       int(after[0]) == number and after[3] == source["test"] == before[3])
            self.check("certification", f"Station {number:02} old source score", int(before[4]) == int(source["previous"]))
            self.check("certification", f"Station {number:02} revised score", int(after[4]) == int(source["revised"]))
            self.check("certification", f"Station {number:02} Support preserved", after[:4] == before[:4])
            if after[4] != before[4]:
                changed.append(number)
                self.check("certification", f"Station {number:02} only 7 to 5", (before[4], after[4]) == ("7", "5"))
        total = sum(int(r[4]) for r in current)
        self.check("certification", "Only stations 06 and 07 change", changed == [6, 7])
        self.check("certification", "Helkir 76 of 91, Blue floor rank 5", total == 76 and total // 13 == 5)
        self.check("certification", "Support unchanged at 77", sum(int(r[2]) for r in current) == 77)
        self.contains("certification", "Formula, bands, source attribution and retrospective boundary", self.text(CERT),
                      [r"floor\(76/13\)\s*=\s*5.*?Blue", r"Blue 65[–-]77", r"Violet 78[–-]90", r"White 91",
                       r"assistant", r"author", r"retrospective", r"not a new exam", r"demotion", r"no automatic promotion",
                       r"illi.*?Green Offensive 54/91", r"Kaira.*?personally performs none", r"anatomical knowledge", r"independent agency"])
        rules = "WORLD_CLOCK/L2_WORLD_CIVILIZATION/INSTITUTIONS/ACCORD_REGISTRY_EXAMINATIONS.md"
        self.check("certification", "General Registry examination rules unchanged", self.text(rules) == self.text(rules, True))
        self.check("certification", "D06 complete owner unchanged", self.text(D06) == self.text(D06, True))
        self.contains("certification", "D06 remains 80 hours over three 31-hour days", self.text(D06), [r"80", r"31", r"three|3"])
        self.metrics.update(Helkir_stations=13, Helkir_total=total, Helkir_rank="Blue", Support_total=77, illi_Offensive_total=54, D06_hours=80)

    def current_references(self):
        stale = re.compile(r"Violet\s+Helkir\s*(?:\(?80|80/91)|Helkir\s+80(?:/91)?\s*[/,]\s*Violet|jointly earn Violet,?\s*80/91|54\s*/\s*77\s*/\s*80", re.I)
        exceptions = []
        for path in CERT_REFERENCES:
            text = self.text(path)
            front = active(text)
            self.contains("references", "Current Blue 76 qualification in " + path, front,
                          [r"(?:Blue.{0,30}(?:Helkir.{0,12})?76|Helkir.{0,20}76.{0,35}Blue|54\s*/\s*77\s*/\s*76)"])
            for number, line in enumerate(front.splitlines(), 1):
                if stale.search(plain(line)):
                    historical = bool(re.search(r"superseded|historical|earlier|old |previous|original|source.*Violet", line, re.I))
                    self.check("references", f"Explicit old-score scope {path}:{number}", historical, line)
                    if historical:
                        exceptions.append({"path": path, "line": number, "reason": "explicit historical/supersession statement"})
            if stale.search(plain(text[len(front):])):
                self.contains("references", "Historical score supersession in " + path, text[:len(front)+1600],
                              [r"Helkir", r"supersed|retrospect|historical", r"76"])
        self.metrics["historical_reference_exceptions"] = exceptions

    def narrative(self):
        macro = self.text(MACRO)
        live = active(macro)
        friendship = live.split("## New vaelum friendship", 1)[1].split("## Recovered first-outing", 1)[0]
        self.contains("narrative", "Established friendship and Elaira distinction", friendship,
                      [r"genuine friendship", r"low-ranked vaelum", r"distinct from.*?Elaira", r"Blackstone Helkir friend", r"Book Red Green",
                       r"does not identify.*?Orange Helkir as Elaira", r"does not imply permanent membership"])
        self.contains("narrative", "Possible later delves and non-obligatory spending", friendship,
                      [r"One or two additional delves.*?possible", r"later in Blue.*?Book Orange", r"neither.*?timing.*?outcomes.*?selected",
                       r"spending.*?not a plot obligation", r"grind of low-ranked adventurers", r"no scene", r"completed expedition"])
        for path in [BLUE, BLUE_LEDGER, KAIRA]:
            self.contains("narrative", "Friendship cross-view " + path, active(self.text(path)),
                          [r"friendship", r"Elaira", r"Blackstone", r"one or two", r"possible", r"not a plot obligation", r"permanent"])
        pending = live.split("## Recovered first-outing context", 1)[1].split("## Existing verified planning", 1)[0]
        rows = [r for r in table_rows(pending) if len(r) == 2 and r[0] not in ("Recovered detail", "---")]
        self.check("narrative", "Complete eight-row outing-recovery table", len(rows) == 8)
        for row in rows:
            self.check("narrative", "Pending/illustrative status: " + row[0], bool(re.search(r"pending verification|illustrative.*only", row[1], re.I)))
        for label, patterns in [
            ("Initial resource objective", [r"Orange resource run via Red"]),
            ("Yellow extension and Green exclusion", [r"extension into Yellow", r"Green.*outside.*objective"]),
            ("Distinct companion roles", [r"Vaelith.*additional healing.*focused Decoherence", r"Sprite.*offensive Resolution.*backup healing", r"Nyx.*mobile melee.*Kaira.*shielding"]),
            ("Ring and other members' storage", [r"White Dimensional Ring.*hauling and provisioning", r"original four.*lack dimensional storage"]),
            ("Illustrative duration only", [r"Three or four additional days", r"not a selected duration"]),
            ("Capabilities versus this outing", [r"not independently verified", r"existence does not establish.*application", r"general hazard does not select an encounter or outcome", r"Yellow.*ELDRIS"]),
        ]:
            self.contains("narrative", label, pending, patterns)
        for path in [MACRO, BLUE, BLUE_LEDGER]:
            self.contains("narrative", "Unchanged frontier and dates " + path, active(self.text(path)),
                          [r"Yellow.{0,35}crystal.*?Genesis.{0,12}dust", r"no.*?absolute", r"outcome", r"unselected|no new|no selected"])
        self.contains("narrative", "Partial reconstruction disclosure", live,
                      [r"reconstructed", r"unavailable original Live 004", r"not.*?full transcript"])
        # The verified framework rule does not certify a specific encounter.
        eldris = "WORLD_CLOCK/L2_WORLD_CIVILIZATION/ENVIRONMENT/ELDRIS.md"
        self.check("narrative", "Inherited ELDRIS framework unchanged", self.text(eldris) == self.text(eldris, True))
        self.contains("narrative", "Yellow ranged-force behavior exists", self.text(eldris), [r"Yellow.*?Force-bearing ranged projection"])
        for heading in ["Arc identity", "Narrative objective", "Entry state", "Principal conflict", "Major events", "Exit state", "Dependencies", "Status"]:
            self.check("structure", "Blue arc field " + heading, "## " + heading in self.text(BLUE))
        old_ids = re.findall(r"^\| (OB-\d{3}) \|", self.text(BLUE_LEDGER, True), re.M)
        now_ids = re.findall(r"^\| (OB-\d{3}) \|", self.text(BLUE_LEDGER), re.M)
        self.check("structure", "Same seven relative records, no new dated row", now_ids == old_ids == [f"OB-{i:03}" for i in range(1, 8)])
        self.metrics["pending_outing_records"] = len(rows)

    def confirmations(self):
        text = self.text(MACRO)
        before = self.text(MACRO, True)
        start = "## Confirmed Blue investigation, residence and enterprise"
        end = "## City 52 storefront visit"
        selected = text.split(start, 1)[1].split(end, 1)[0]
        previous = before.split(start, 1)[1].split(end, 1)[0]
        self.check("confirmed_decisions", "Six December 9 decisions preserved verbatim", selected == previous)
        self.contains("confirmed_decisions", "Target and population boundaries retained", selected,
                      [r"Cities 37, 67, 66 and 35", r"Kaira and illi.*?residence.*?City 52's Violet District",
                       r"municipal records.*?White nobility.*?six landed noble houses", r"60–70% of Transductionists in City 52",
                       r"four to eight blacksmiths", r"72.*?per accounting month", r"not actual sales, accepted deliveries, revenue or profit",
                       r"20.*?before the Blue Arc expansion"])
        self.check("confirmed_decisions", "Three eight-worker / 24-target city rows",
                   all(re.search(r"\| City " + city + r" \| 8 \| 24 \|", selected) for city in ["52", "40", "21"]))
        self.check("confirmed_decisions", "Total 24 workers and 72 target", "| Total | 24 | 72 |" in selected)
        self.contains("confirmed_decisions", "Council claim remains pending", text,
                      [r"precise council/foothold formulation.*?pending source verification"])

    def scope_and_preservation(self):
        inventory = self.obj(CP + "/EXPECTED_CHANGES.json")
        expected = set(inventory if isinstance(inventory, list) else inventory["paths"])
        self.check("scope", "Reviewed inventory exactly 31 paths", len(expected) == 31)
        diff_args = ["diff", "--cached", "--name-only", "-z", BASELINE] if self.staged else ["diff", "--name-only", "-z", BASELINE]
        changed = self.names(diff_args)
        untracked = self.names(["ls-files", "--others", "--exclude-standard", "-z"])
        if not self.staged:
            changed |= {x for x in untracked if not x.startswith("_art/")}
            # First run produces its own receipt only after these checks.
            if not self.exists(RECEIPT):
                changed.add(RECEIPT)
        self.check("scope", "Exact reviewed changed set", changed == expected,
                   {"unexpected": sorted(changed - expected), "missing": sorted(expected - changed)})
        deleted_args = ["diff", "--cached", "--diff-filter=D", "--name-only", BASELINE] if self.staged else ["diff", "--diff-filter=D", "--name-only", BASELINE]
        self.check("scope", "No deletions", not self.command(deleted_args).stdout.strip())
        self.check("scope", "No inbox, art or inherited-repository changes", not any(x.startswith(("_inbox/", "_art/", "AERA/", "MK-ULTRA/")) for x in changed))
        check_args = ["diff", "--cached", "--check", BASELINE] if self.staged else ["diff", "--check", BASELINE]
        proc = self.command(check_args, check=False)
        self.check("structure", "Git whitespace check", proc.returncode == 0, proc.stdout.decode("utf-8", "replace")[:3000])
        old_paths = self.names(["ls-tree", "-r", "--name-only", "-z", BASELINE])
        categories = {
            "old checkpoint records": {p for p in old_paths if p.startswith("CHECKPOINTS/")},
            "old provenance records": {p for p in old_paths if p.startswith("PROVENANCE/")},
            "Book Red": {p for p in old_paths if p.startswith("BOOKS/RED/")},
            "economy and technology": {p for p in old_paths if p.startswith(("WORLD_CLOCK/L2_WORLD_CIVILIZATION/ECONOMY/", "WORLD_CLOCK/L2_WORLD_CIVILIZATION/TECHNOLOGY/"))},
            "absolute ledgers": {"CONTINUITY/RED_RUNNING_DAY_LEDGER.md", "CONTINUITY/BOOK_ORANGE_RUNNING_DAY_LEDGER.md"},
            "Green evidence and D06": {p for p in old_paths if "ORANGE_GREEN_RANSOM" in p or "ORANGE_GREEN_D06" in p},
        }
        for label, paths in categories.items():
            self.check("preservation", label + " unchanged", not (paths & changed), sorted(paths & changed))
        self.metrics["frozen_path_counts"] = {k: len(v) for k, v in categories.items()}
        self.metrics["reviewed_changes"] = len(expected)
        self.expected = expected
        # Preserve detailed historical macro and contract tails, not just counts.
        for path, marker in [(MACRO, '<a id="green-arc-current"></a>'), (BLUE, "## Previous Blue contract")]:
            now, old = self.text(path), self.text(path, True)
            self.check("preservation", "Complete historical tail " + path, marker in now and marker in old and now.split(marker, 1)[1] == old.split(marker, 1)[1])
        old_rows = {row[0]: row for row in table_rows(self.text(GREEN_LEDGER, True)) if row and re.fullmatch(r"G-\d+", row[0])}
        new_rows = {row[0]: row for row in table_rows(self.text(GREEN_LEDGER)) if row and re.fullmatch(r"G-\d+", row[0])}
        self.check("preservation", "Green relative record IDs preserved", set(old_rows) == set(new_rows))
        for key, old in old_rows.items():
            if key != "G-04":
                self.check("preservation", "Unrelated Green sequence " + key, new_rows.get(key) == old)

    def external_and_art(self):
        baseline = self.obj(CP + "/BASELINE_AUDIT.json")
        self.check("baseline", "Correct fetched MK163 baseline", baseline["baseline"] == BASELINE)
        for name, entry in baseline["external_repositories"].items():
            root = Path(entry["root"])
            if not root.exists():
                self.notes.append(f"External clone {name} unavailable at recorded path; immutable downstream references still checked.")
                continue
            head = self.command(["rev-parse", "HEAD"], root).stdout.decode().strip()
            status = self.command(["status", "--porcelain"], root).stdout.decode("utf-8").strip()
            self.check("external", name + " HEAD unchanged", head == entry["head"])
            self.check("external", name + " working state unchanged", status == entry["status"])
        art = baseline.get("unrelated_art_files")
        self.check("preservation", "Seven unrelated art-file snapshot hashes recorded", isinstance(art, list) and len(art) == 7)
        self.notes.append("Unrelated-art hashes are the documented pre-validation snapshot, not asserted to be intake-time hashes.")
        if isinstance(art, list):
            for entry in art:
                path = self.root / entry["path"]
                self.check("preservation", "Unrelated art bytes " + entry["path"], path.is_file() and sha256(path.read_bytes()) == entry["sha256"])

    def links(self):
        pattern = re.compile(r"\[[^\]\n]*\]\(([^\s)]+)(?:\s+[^)]*)?\)")
        old_paths = self.names(["ls-tree", "-r", "--name-only", "-z", BASELINE])
        count = 0
        for path in sorted(self.expected):
            if not path.endswith(".md") or path.startswith(PV + "/ORIGINAL/"):
                continue
            text = self.text(path)
            old_links = set(pattern.findall(self.text(path, True))) if path in old_paths else set()
            for url in set(pattern.findall(text)) - old_links:
                split = urlsplit(url)
                if split.scheme or url.startswith("//"):
                    continue
                decoded = unquote(split.path)
                target = posixpath.normpath(posixpath.join(posixpath.dirname(path), decoded)) if decoded else path
                safe = not target.startswith(("../", "/"))
                exists = safe and (self.exists(target) or target == RECEIPT)
                self.check("links", path + " → " + url, exists)
                count += 1
                if exists and split.fragment and target.endswith(".md"):
                    anchors = markdown_anchors(self.text(target))
                    fragment = unquote(split.fragment)
                    self.check("links", "Anchor " + path + " → " + url, fragment in anchors, fragment)
        self.metrics["new_local_links_checked"] = count


def markdown_anchors(text):
    anchors = set(re.findall(r'<a\s+(?:id|name)=["\']([^"\']+)["\']', text))
    counts = Counter()
    for line in text.splitlines():
        match = re.match(r"^#{1,6}\s+(.+?)(?:\s+#+)?$", line)
        if not match:
            continue
        title = re.sub(r"<[^>]*>", "", match[1]).lower().strip()
        title = title.replace("*", "").replace("`", "")
        slug = "".join(c for c in title if c in "_- " or not unicodedata.category(c).startswith(("P", "S", "C")))
        slug = slug.replace(" ", "-")
        ordinal = counts[slug]
        counts[slug] += 1
        anchors.add(slug if ordinal == 0 else slug + "-" + str(ordinal))
    return anchors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[2])
    parser.add_argument("--staged", action="store_true", help="Read and validate the Git index")
    parser.add_argument("--output", type=Path, help="Receipt path; defaults to this checkpoint's VALIDATION.json")
    args = parser.parse_args()
    root = args.root.resolve()
    output = args.output or root / RECEIPT
    gate = Gate(root, args.staged)
    for method in [gate.sources, gate.certification, gate.current_references, gate.narrative,
                   gate.confirmations, gate.scope_and_preservation, gate.external_and_art, gate.links]:
        try:
            method()
        except Exception as exc:
            gate.check("execution", method.__name__, False, f"{type(exc).__name__}: {exc}")
    result = {
        "status": "FAIL" if gate.failures else "PASS", "baseline": BASELINE,
        "mode": "staged_index" if args.staged else "working_tree",
        "checks_run": gate.checks, "checks_passed": gate.checks - len(gate.failures),
        "check_categories": dict(gate.categories), "failed_checks": gate.failures,
        "metrics": gate.metrics, "notes": gate.notes,
        "coverage_limit": "Supplied reconstructed handoff only; unavailable original Live 004 and full transcript are not claimed recovered.",
        "publication": "This gate does not assert a push or remote verification."
    }
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps({"status": result["status"], "checks_run": gate.checks,
                      "failures": gate.failures, "output": str(output)}, ensure_ascii=False))
    return 1 if gate.failures else 0


if __name__ == "__main__":
    sys.exit(main())
