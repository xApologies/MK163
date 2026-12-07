"""Run the supplied read-only checkpoint audit with one Windows path correction.
The original package script and hashes remain unchanged. This wrapper also checks
source identities against the pinned MK163 commit and independent table arithmetic.
"""
from pathlib import Path
from decimal import Decimal, ROUND_HALF_UP
from collections import defaultdict
from contextlib import redirect_stdout
import argparse,csv,hashlib,io,json,subprocess,sys
ap=argparse.ArgumentParser()
ap.add_argument('--package',type=Path,required=True)
ap.add_argument('--repository',type=Path,required=True)
ap.add_argument('--git',required=True)
ap.add_argument('--output',type=Path,required=True)
a=ap.parse_args(); P=a.package.resolve(); R=a.repository.resolve()
original=P/'scripts/audit_checkpoint.py'; original_bytes=original.read_bytes()
raw=original_bytes.decode('utf-8')
before='str(p.relative_to(P))'; after='p.relative_to(P).as_posix()'
assert raw.count(before)==1
corrected=raw.replace(before,after)
oldargv=sys.argv; sys.argv=[str(original),'--check-manifest']; capture=io.StringIO()
with redirect_stdout(capture): exec(compile(corrected,str(original),'exec'),{'__name__':'__main__','__file__':str(original)})
sys.argv=oldargv
included=json.loads(capture.getvalue())
assert original.read_bytes()==original_bytes
checks=[]
def ck(t,desc):
 assert t,desc
 checks.append(desc)
def sha(b):return hashlib.sha256(b).hexdigest()
def rows(path):
 with path.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
refs=json.loads((P/'sources/repository_manifest.json').read_text())
mkrefs=[]
for r in refs:
 b=(P/r['package_path']).read_bytes()
 ck(len(b)==r['bytes'],'Source size '+r['path'])
 ck(sha(b)==r['sha256'],'Source hash '+r['path'])
 ck(hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==r['git_blob_sha'],'Source git blob '+r['path'])
 if r['repository']=='xApologies/MK163':
  pinned=subprocess.check_output([a.git,'show',r['commit']+':'+r['path']],cwd=R)
  ck(pinned==b,'Actual pinned MK163 bytes '+r['path']);mkrefs.append(r['path'])
base=P/'sources/repositories/MK163'
cubes=rows(P/'data/CRYSTAL_STANDARDS.csv')
prior=rows(base/'PROVENANCE/WORKSHOP/DIPLOMATIC_POUCH_015_2026_11_10/014/ALL_12_MASS_AND_CRYSTAL_PRICE_RECORDS.csv')
by={(r['basin'],r['edge_mm']):r for r in prior}
for r in cubes:
 p=by[(r['basin'],r['edge_mm'])]
 for new,old in [('mass_g','raw_genesis_crystal_g'),('recorded_raw_material_value_eln','same_volume_crystal_price_eln'),('mass_calibration_H','historical_mass_law_factor'),('charging_calibration_C','revised_charge_threshold_red_equivalents')]:
  ck(Decimal(r[new])==Decimal(p[old]),r['basin']+'/'+r['edge_mm']+' preserved '+new)
income=rows(P/'data/INCOME_REFERENCE.csv')
for r in income:ck(int(r['annual_eln'])==int(r['monthly_eln'])*11,'Annual income '+r['district'])
currency=(base/'WORLD_CLOCK/L2_WORLD_CIVILIZATION/ECONOMY/CURRENCY_AND_COMMODITY_EXCHANGE.md').read_text(encoding='utf-8')
ck('1 Red eln = 6 Violet ahm coins = 6 × 30 = 180 base ahm' in currency,'Protected actual currency baseline')
legacy=rows(P/'data/ROBE_LEGACY_COMPONENTS.csv')
for r in legacy:
 subtotal=sum(int(r[k]) for k in ['ring_material_eln','reference_labor_eln','old_complete_mass_reduction_allowance_eln','reference_margin_eln'])
 ck(subtotal==int(r['historical_total_eln']),'Legacy robe components '+r['layers']+'/'+r['reference_margin_eln'])
recipe=rows(P/'data/ENCHANTMENT_RECIPES.csv');totals=rows(P/'data/RECIPE_TOTALS.csv');packages=rows(P/'data/PACKAGE_TOTALS.csv')
for t in totals:
 rs=[r for r in recipe if r['recipe_id']==t['recipe_id']]
 for k in ['25','7']:ck(sum(int(r['cubes_'+k+'_mm']) for r in rs)==int(t['cubes_'+k+'_mm']),'Recipe cube totals '+t['recipe_id']+'/'+k)
for p in packages:
 rs=[t for t in totals if t['recipe_id'] in p['recipe_ids'].split(';')]
 for k in ['25','7']:ck(sum(int(r['cubes_'+k+'_mm']) for r in rs)==int(p['cubes_'+k+'_mm']),'Package cube totals '+p['package']+'/'+k)
full=Decimal(next(t['raw_material_value_eln_unrounded'] for t in totals if t['recipe_id']=='GLR'))
light=Decimal(next(t['raw_material_value_eln_unrounded'] for t in totals if t['recipe_id']=='GLR_LIGHT_PROPOSAL'))
reduction=(100*(1-light/full)).quantize(Decimal('.01'),rounding=ROUND_HALF_UP)
ck(reduction==Decimal('78.67'),'Reduced proposal percent not two-thirds')
regions=rows(P/'sources/attachments/D11_companion/environment_regions_001.csv')
nodes=rows(P/'sources/attachments/D11_atlas/data/nodes.csv')
nodeids={r['node_id'] for r in nodes}
for loc in rows(P/'data/D11_CRYSTAL_LOCATIONS.csv'):
 rs=[r for r in regions if r['region_id']==loc['region_id']]
 ck(len(rs)==1,'D11 region identity '+loc['region_id'])
 for k in ['stratum','nodes','node_count','assignment_status']:ck(rs[0][k]==loc[k],'D11 source location '+loc['region_id']+'/'+k)
 ck(set(loc['nodes'].split('|'))<=nodeids,'D11 nodes exist '+loc['region_id'])
 ck(loc['assignment_status']=='PROPOSED_GREEN_DOMAIN_COMPANION_001','D11 remains proposed '+loc['region_id'])
attachments=json.loads((P/'sources/attachment_manifest.json').read_text())
files=[m for item in attachments for m in item['selected_members']]
sketch=attachments[-1];files.append({'package_path':sketch['package_path'],'bytes':sketch['size_bytes'],'sha256':sketch['source_sha256']})
for f in files:
 b=(P/f['package_path']).read_bytes();ck(len(b)==f['bytes'] and sha(b)==f['sha256'],'Attachment identity '+f['package_path'])
tracked=subprocess.check_output([a.git,'ls-tree','-r','--name-only','3f627d14775814c1394f691cd2d5f65bc5647425'],cwd=R).decode().splitlines()
# Working-tree files may be changing in parallel, so exact-byte duplicate result is
# anchored to immutable existing image and source files rather than changed owners.
sizes={f['bytes'] for f in files};known=defaultdict(list)
for name in tracked:
 p=R/name
 if p.is_file() and p.stat().st_size in sizes:known[sha(p.read_bytes())].append(name)
duplicates={f['package_path']:known.get(f['sha256'],[]) for f in files}
ck('PROVENANCE/SOURCE_DOCUMENTS/IMAGES/IMG_5485.jpg' in duplicates[sketch['package_path']],'Existing sketch duplicate located')
report={'status':'PASS','included_validator':included,'independent_checks':len(checks),'original_failure':{'check':'Complete manifest coverage','cause':'Windows backslashes in str(Path.relative_to()) differ from POSIX manifest paths; all earlier source/arithmetic checks pass.','patch_before':before,'patch_after':after,'original_sha256':sha(original_bytes),'source_script_modified':False},'manifest_entries':70,'repository_sources':32,'actual_MK163_baseline_files_verified':len(mkrefs),'attachments_verified':len(files),'baseline':'3f627d14775814c1394f691cd2d5f65bc5647425','recipe_totals':totals,'package_totals':packages,'light_recipe_reduction_percent':str(reduction),'D11':{'nodes':236,'passages':490,'interstratum_connections':36,'cycles':255,'regions':36,'water_features':28,'crystal_nodes':26,'status':'PROPOSED environmental locations; no yield, stock, route or narrative date selected'},'prior_duplicate_paths':duplicates,'currency':'1 Red eln = 180 ahm','income_monthly':[310,580,890,1290,3000,5100],'mass_H':[1,13,143,1001,5005,15015],'charging_C':[1,3,9,18,36,72],'open_boundaries':['Reduced light-robe recipe and 150 ELN service benchmark are working proposals.','Recipe totals exclude base item, service, vaen, additional Dust and custom work.','Robe quotes are conditional, not new definitive tariffs.','Ordinary crystal buyback40%; Dust/White buyback and access-Card600 scope remain OPEN.','Yellow49 ELN/100g historical contract and35+7+7 shares preserved; no invented prospective shares.','AERA catalogue and sources are references only; no AERA update performed.'],'nonblocking_source_limit':'D11 scope document retains its historical pre-companion OPEN frontier; later companion data is proposed evidence, not a contradiction requiring source rewriting.'}
a.output.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'status':'PASS','included_checks':included['checks'],'independent_checks':len(checks),'output':str(a.output)},indent=2))
