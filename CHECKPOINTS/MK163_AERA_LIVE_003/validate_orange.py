"""Validate the Live 003 Orange integration against its immutable Git baseline.

Uses only the repository, its Git history and archived ORIGINAL sources.
--staged reads every current input and link target from the Git index.
--output writes a JSON receipt; no source, index, branch or commit is mutated.
"""
from pathlib import Path
import argparse, functools, hashlib, json, os, posixpath, re
import shutil, subprocess, sys, urllib.parse

BASELINE = "697941e4e34eeebcd1f8786e89b9cf73c47ada38"
SOURCE = "PROVENANCE/WORKSHOP/MK163_AERA_LIVE_003/ORIGINAL/"
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[2])
parser.add_argument("--staged", action="store_true", help="Validate Git index content, not working-tree edits")
parser.add_argument("--output", type=Path, help="JSON receipt path; relative paths resolve beneath --root")
parser.add_argument("--git", help="Optional Git executable override")
args = parser.parse_args()
repo = args.root.resolve()
bundled_git = Path.home() / ".cache/codex-runtimes/codex-primary-runtime/dependencies/native/git/cmd/git.exe"
git_exe = args.git or os.environ.get("GIT_EXECUTABLE") or (str(bundled_git) if bundled_git.is_file() else shutil.which("git"))
if not git_exe:
    raise SystemExit("Git is required; install it or provide --git")

def git(*arguments):
    return subprocess.run([git_exe, "-C", str(repo), *arguments], check=True, capture_output=True).stdout

def decode(data):
    return data.decode("utf-8-sig").replace("\r\n", "\n").replace("\r", "\n")

@functools.lru_cache(None)
def oldbytes(path):
    return git("show", BASELINE + ":" + path)

@functools.lru_cache(None)
def currentbytes(path):
    return git("show", ":" + path) if args.staged else (repo / path).read_bytes()

def baseline(path): return decode(oldbytes(path))
def current(path): return decode(currentbytes(path))

index_paths = set(decode(git("ls-files", "-z")).split("\0")) if args.staged else set()
def exists(path):
    return path in index_paths if args.staged else (repo / path).is_file()

FILES = ['BOOKS/ORANGE/BOOK_MACRO_OUTLINE.md', 'BOOKS/ORANGE/ARCS/ARC_005/ARC.md', 'CONTINUITY/BOOK_ORANGE_BLUE_RELATIVE_LEDGER.md', 'WORLD_CLOCK/L3_CHARACTERS_EVENTS/EVENTS/CHAINMAIL_ROBE_AND_AGE_OF_KNOWLEDGE.md']
PROTECTED = ['BOOKS/ORANGE/ARCS/ARC_004/ARC.md', 'WORLD_CLOCK/L3_CHARACTERS_EVENTS/EVENTS/ORANGE_GREEN_RANSOM_EVIDENCE.md', 'CONTINUITY/BOOK_ORANGE_GREEN_RELATIVE_LEDGER.md', 'CONTINUITY/BOOK_ORANGE_RUNNING_DAY_LEDGER.md', 'WORLD_CLOCK/L3_CHARACTERS_EVENTS/EVENTS/ORANGE_GREEN_D06_EXPEDITION.md', 'WORLD_CLOCK/L3_CHARACTERS_EVENTS/EVENTS/ILLI_ACCORD_REGISTRY_CERTIFICATION.md', 'WORLD_CLOCK/L3_CHARACTERS_EVENTS/EVENTS/KAIRA_ORANGE_GREEN_CERTIFICATIONS.md', 'WORLD_CLOCK/L3_CHARACTERS_EVENTS/EVENTS/ORANGE_YELLOW_EXPEDITION_AND_BINDING.md', 'WORLD_CLOCK/L1_FANTASY/GENESIS_SYSTEMS_PLANNING.md']
SOURCE_PATHS = [SOURCE + p for p in [
    "Executable.md", "Book_Orange/Executable.md", "Book_Orange/BLUE_RECOVERY.md",
    "Book_Orange/GREEN_CONTINUITY.md", "MK163/INTEGRATION.md", "MK163/ORANGE_DELTA.md",
]]
checks = {}
preserved_hashes = {}
for path in PROTECTED:
    before, after = oldbytes(path), currentbytes(path)
    checks["unchanged " + path] = before == after
    preserved_hashes[path] = {
        "baseline_sha256": hashlib.sha256(before).hexdigest(),
        "current_sha256": hashlib.sha256(after).hexdigest(),
    }
for path in [FILES[0], FILES[1], FILES[3]]:
    checks["complete earlier record " + path] = baseline(path).rstrip() in current(path)

macro=current(FILES[0]);active_macro=macro.split('## Retained preceding record')[0]
arc=current(FILES[1]).split('## Previous Blue contract')[0]
rel=current(FILES[2]);ent=current(FILES[3]).split('## Retained enterprise history')[0]
checks['new group four plus fifth']=all(x in active_macro for x in ['four other people','Kaira, joining fifth','Orange Guardian','Yellow Offensive Specialist','Orange Offensive Specialist','Orange Helkir','Blue Support'])
checks['motivation/storefront/manager']=all(x in active_macro for x in ['Crown Accord Registry','storefront with its manager','joins **for fun while illi performs royal duties**','did not visit the Registry to deliberately seek employment'])
checks['direct recovered author cluster route tracks']=all(x in active_macro for x in ['Cities 52, 70, 49, 69 and 50','City 21 → City 46 → City 49 → City 52 over three days','16:57:43Z','17:00:24Z','17:19:44Z','public royal audit','embedded Crown agents','three parallel tracks','facepalms'])
checks['writing frontier and no invented outcome']=all(x in active_macro for x in ['Yellow-crystal / Genesis-dust discussion','expedition objective, destination, departure, outcome or Black portal','No new Blue witness testimony or guilt'])
checks['full pending claims retained']=all(x in active_macro for x in ['Cities 37, 67, 66 and 35','City 52 Violet District residence','Municipal books and White nobility first, then six landed houses','60–70%','4 → 8','combined 24','72 robes per month','prior assistant','pending'])
checks['staff twenty retained']=all(x in active_macro for x in ['City 52 / 4, City 40 / 8, City 21 / 8 = 20','12/month','eight per ten-day cycle','combined 60']) and 'twenty employed smiths' in ent
checks['verified planning not manufacture']=all(x in active_macro for x in ['A: Orange + Green; B: Red; C: Yellow + Blue; D: Violet','independently verified','author-selected plan','not promoted from an unverified assistant summary','no completed device'])
checks['geography protected']=all(x in active_macro for x in ['City 52 in the Green political domain with B3, a Blue-ranked dungeon','City 46 at the Green capital with V2, a Violet-ranked dungeon','D06 / Blue Domain G03, Green-ranked','does not reassign cities'])
checks['knowledge and named-son boundaries']=all(x in active_macro for x in ['author knowledge, not automatic Crown or character knowledge','younger Green noble son remains an early questioning subject','admirer/identified-son distinction'])
checks['relative ledger no absolute rows']=all(x in rel for x in ['No row assigns a calendar day','three-day journey does not specify departure/arrival hours','not forced into a fabricated day-by-day schedule']) and len(re.findall(r'^\| OB-\d+',rel,re.M))==7
checks['arc complete eight sections']=all('## '+h in arc for h in ['Arc identity','Narrative objective','Entry state','Principal conflict','Major events','Exit state','Dependencies','Status'])

# Every Green continuity reference is checked against its unchanged existing owner.
ev=current('WORLD_CLOCK/L3_CHARACTERS_EVENTS/EVENTS/ORANGE_GREEN_RANSOM_EVIDENCE.md')
gm=baseline('BOOKS/ORANGE/BOOK_MACRO_OUTLINE.md')
gr=current('CONTINUITY/BOOK_ORANGE_GREEN_RELATIVE_LEDGER.md')
g4=current('BOOKS/ORANGE/ARCS/ARC_004/ARC.md')
green={
 'Day1801 and palace closure':'Day 1801' in g4 and 'shrug' in g4,
 'Tea Ring cities and ransom overlap':'44,51,68,47,73,39,40' in gm and '44,39,40' in gm,
 'Certifications54/77/80':'54/91' in gm and '77/91' in gm and '80/91' in gm,
 'D06 eighty hours three31-hour days':'80 hours' in gr and '31-hour days' in gr,
 'City44 aromatic Red cigar/nonlocal speech/alias':'aromatic cigar leaf' in ev and 'nonlocal speech' in ev and 'Fox placeholder' in ev,
 'City44 suite exact room ordering':'bathroom left, sitting room middle, bedroom right' in ev,
 'City44 Masquerade and author-only concealed meeting':'Masquerade genuine social event concealing meeting' in ev and 'illi knows reference only' in ev,
 'City44 nicer meals':'nicer meals' in ev,
 'City39 affluent residence/vintage bottle/distant spring trees':'affluent residence' in ev and 'bottle shape/markings' in ev and 'flowering trees visible in distance, springtime' in ev,
 'City39 familiar voice/deferential captors/second-evening identification':'familiar local voice' in ev and 'captors deferential' in ev and 'second gala evening' in ev,
 'City39 son not necessarily admirer':'He is not identified with Kaira’s admirer' in ev,
 'City65 seventeen Yellow son/Green accents/Orange forestry':'17-year-old Yellow' in ev and 'Nonlocal Green accents' in ev and 'commercial forestry operation on Orange territory' in ev,
 'City65 few candidate estates/no new clues':'A few estates' in ev and 'No additional alias' in ev,
 'All ransom returns not rescues':'Victims returned after ransom, not rescue' in ev,
 'Hypothesis not guilt':'not proof all landowners guilty' in ev,
 'City67 author-only base/mountain pass/noViolet':'City67' in ev and 'mountain pass into Blue Domain' in ev and 'no Violet Domain ransom operations' in ev and 'Author knowledge' in ev,
 'City40/City21 workshop checks before palace':'City65 → City40' in gr and 'City21 Yellow District workshop before palace' in gr,
}
checks.update({'Green matched '+k:v for k,v in green.items()})
missing = []
anchors = []
links = 0
for path in FILES:
    for target in re.findall(r"\]\(([^)]+)\)", current(path)):
        if "://" in target or target.startswith("mailto:"):
            continue
        links += 1
        raw = urllib.parse.unquote(target).split("#", 1)
        resolved = posixpath.normpath(posixpath.join(posixpath.dirname(path), raw[0])) if raw[0] else path
        if resolved == ".." or resolved.startswith("../") or posixpath.isabs(resolved):
            missing.append([path, target, "outside repository"])
            continue
        if not exists(resolved):
            missing.append([path, target])
        elif len(raw) > 1 and raw[1] and resolved.endswith(".md"):
            content = current(resolved)
            names = set(re.findall(r'<a id="([^"]+)"', content))
            names.update(re.sub(r"[^\w\- ]", "", title.lower()).replace(" ", "-")
                         for title in re.findall(r"^#+\s+(.+)$", content, re.M))
            if raw[1] not in names:
                anchors.append([path, target])
checks["all existing targets and anchors resolve"] = not missing and not anchors
assert len(checks) == 41, "Acceptance coverage must retain all 41 checks"
source_hashes = {path: hashlib.sha256(currentbytes(path)).hexdigest() for path in SOURCE_PATHS}
result = {
    "scope": "Live 003 Book Orange",
    "view": "staged index" if args.staged else "working tree",
    "baseline_commit": BASELINE,
    "status": "PASS" if all(checks.values()) else "FAIL",
    "checks": checks,
    "passed": sum(checks.values()), "total": len(checks),
    "failures": [label for label, passed in checks.items() if not passed],
    "green_reference_complete_matches": green,
    "links_checked": links, "missing": missing, "anchors": anchors,
    "protected_hashes": preserved_hashes,
    "source_sha256": source_hashes,
    "active_owner_sha256": {path: hashlib.sha256(currentbytes(path)).hexdigest() for path in FILES},
    "validation_limits": [
        "Text and preservation checks supplement the documented semantic audit; they do not recover missing dialogue.",
        "The recovery checkpoint is not a complete literal conversation transcript.",
        "Retained assistant-summary claims remain pending verification; no new dates or expedition outcomes are selected.",
    ],
}
rendered = json.dumps(result, ensure_ascii=False, indent=2) + "\n"
if args.output:
    output = args.output if args.output.is_absolute() else repo / args.output
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(rendered, encoding="utf-8", newline="\n")
print(rendered, end="")
sys.exit(0 if all(checks.values()) else 1)
