"""Validate this scoped integration against its recorded baseline and source hashes."""
import hashlib
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = Path(__file__).resolve().parent
GIT = 'C:/Users/rando/.cache/codex-runtimes/codex-primary-runtime/dependencies/native/git/cmd/git.exe'
def git(*args):
    return subprocess.check_output([GIT, *args], cwd=ROOT)
def read(path):
    return path.read_text(encoding='utf-8-sig')
def obj(path):
    return json.loads(read(path))
checks = []
def check(name, condition):
    checks.append({'check': name, 'pass': bool(condition)})
expected = obj(C / 'EXPECTED_CHANGES.json')
base, files = expected['baseline'], expected['files']
source = ROOT / 'PROVENANCE/WORKSHOP/PAPER_AND_PHASE_PRINTING_2026_11_29'
mapping = obj(source / 'SOURCE_MAP.json')
for item in mapping['files']:
    data = (ROOT / item['target']).read_bytes()
    check('exact source bytes: ' + item['target'], len(data) == item['bytes'] and hashlib.sha256(data).hexdigest() == item['sha256'])
manifest = obj(source / 'DELIVERY/MANIFEST.json')
for item in manifest['payload']:
    data = (ROOT / item['path'].removeprefix('PAYLOAD/')).read_bytes()
    check('publisher manifest: ' + item['path'], len(data) == item['bytes'] and hashlib.sha256(data).hexdigest() == item['sha256'])
for path, status in files.items():
    target = ROOT / path
    check('file exists: ' + path, target.exists() or path.endswith('/VALIDATION.json'))
    if status == 'M':
        old = git('show', base + ':' + path).decode('utf-8-sig').replace('\r\n', '\n')
        new = read(target)
        if path.endswith('.md') or path == '.gitattributes':
            check('prior content preserved: ' + path, old.strip() in new)
        if path == 'PROVENANCE/SOURCE_REGISTRY.json':
            prior, current = json.loads(old), obj(target)
            additions = current['subsequent_deliveries'][len(prior['subsequent_deliveries']):]
            current['subsequent_deliveries'] = current['subsequent_deliveries'][:len(prior['subsequent_deliveries'])]
            check('registry additive only', current == prior and len(additions) == 1)
    if target.suffix == '.md':
        text = read(target)
        # Validate new links only; immutable delivery documents may describe external layout.
        if '/DELIVERY/' in path or path.endswith('AUTHOR_SELECTIONS.md'):
            continue
        if status == 'M':
            text = text.replace(old.strip(), '')
        for link in re.findall(r'\]\(([^)]+)\)', text):
            if '://' in link or link.startswith('#'):
                continue
            resolved = (target.parent / link.split('#')[0]).resolve()
            check('relative link: ' + path + ' -> ' + link, resolved.exists() or resolved == C / 'VALIDATION.json')
            if resolved.exists():
                check('case-sensitive link: ' + link, resolved.name in [p.name for p in resolved.parent.iterdir()])
changed = set(git('diff', '--name-only', base).decode().splitlines())
check('tracked changes within approved inventory', changed <= set(files))
check('no deletions', not git('diff', '--name-only', '--diff-filter=D', base).strip())
check('no narrative/continuity changes', not any(p.startswith(('BOOKS/', 'CONTINUITY/')) for p in changed))
check('no inbox or artwork staged', not any(p.startswith(('_inbox/', '_art/')) for p in git('diff', '--cached', '--name-only').decode().splitlines()))
check('repository structural validation', obj(C / 'STRUCTURAL_VALIDATION.json')['status'] == 'PASS')
check('whitespace check', subprocess.run([GIT, 'diff', '--check', base], cwd=ROOT, capture_output=True).returncode == 0)
report = {'status': 'PASS' if all(c['pass'] for c in checks) else 'FAIL', 'baseline': base, 'checks': checks, 'passed': sum(c['pass'] for c in checks), 'failed': [c for c in checks if not c['pass']], 'limits': 'Source integrity, scope and structural checks; not an engineering proof. Maege Paper retirement and stylus changes remain pending.'}
(C / 'VALIDATION.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
print(json.dumps({k:v for k,v in report.items() if k != 'checks'}, indent=2))
raise SystemExit(report['status'] != 'PASS')
