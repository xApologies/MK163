#!/usr/bin/env python3
"""Read-only validation for the accumulated AERA/MK163 checkpoint (Python 3 stdlib)."""
from pathlib import Path
from decimal import Decimal, ROUND_HALF_UP
from collections import Counter
import csv, json, hashlib, argparse

P = Path(__file__).resolve().parents[1]
D = Decimal
checks = []

def check(condition, description):
    if not condition:
        raise AssertionError(description)
    checks.append(description)

def read_csv(name):
    with (P/name).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))

def cents(value):
    return format(value.quantize(D('.01'), rounding=ROUND_HALF_UP), '.2f')

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--check-manifest', action='store_true')
    args = parser.parse_args()
    m=json.loads((P/'model/checkpoint.json').read_text())
    refs=json.loads((P/'sources/repository_manifest.json').read_text())
    for r in refs:
        raw=(P/r['package_path']).read_bytes()
        check(hashlib.sha256(raw).hexdigest()==r['sha256'], 'Reference SHA-256: '+r['repository']+'/'+r['path'])
        check(hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()==r['git_blob_sha'], 'Git blob identity: '+r['repository']+'/'+r['path'])
    attachments=json.loads((P/'sources/attachment_manifest.json').read_text())
    for a in attachments:
        for r in a['selected_members']:
            raw=(P/r['package_path']).read_bytes()
            check(hashlib.sha256(raw).hexdigest()==r['sha256'], 'Attachment member: '+r['package_path'])
        if 'package_path' in a:
            check(hashlib.sha256((P/a['package_path']).read_bytes()).hexdigest()==a['source_sha256'], 'Original sketch unchanged')

    catpath='sources/repositories/AERA/L1/SHAPINGS/SHAPINGS_MASTER.csv'
    catraw=(P/catpath).read_bytes()
    check(hashlib.sha256(catraw).hexdigest()=='6c26f926c5caaf3bab8dee82891060d2cf200c6741a9f918ff2480c402b07832','Published catalogue bytes preserved')
    cat=read_csv(catpath)
    check(len(cat)==328 and len({r['id'] for r in cat})==328,'328 unique catalogue identities')
    check(Counter(r['kind'] for r in cat)=={'Individual':218,'Summon':106,'Prime':4},'Catalogue kind counts preserved')
    check(list(cat[0])==m['catalogue_baseline']['columns'],'Catalogue schema preserved')
    palette={'Red','Orange','Yellow','Green','Blue','Violet'}
    for r in cat:
        basins=r['basins'].split(';')
        check(int(r['basin_count'])==len(set(basins))==len(basins) and set(basins)<=palette,'Catalogue distinct basin count: '+r['id'])
        if r['kind']=='Prime':
            check(int(r['rank'])==5 and set(basins)==palette,'Rank5 six-basin Prime: '+r['id'])
        else:
            check(2<=len(basins)<=5,'Ordinary basin range: '+r['id'])
    catby={r['id']:r for r in cat}
    for ident,names in [('AERA-S-0034','Red;Orange;Blue'),('AERA-S-0010','Orange;Yellow;Green;Blue'),('AERA-S-0188','Orange;Yellow;Blue;Violet'),('AERA-S-0013','Yellow;Green')]:
        check(catby[ident]['basins']==names,'Protected standard basin set: '+ident)

    cube=read_csv('data/CRYSTAL_STANDARDS.csv')
    check(len(cube)==12 and {(r['basin'],int(r['edge_mm'])) for r in cube}=={(c,e) for c in palette for e in [25,7]},'Twelve preserved cube standards')
    cb={(r['basin'],int(r['edge_mm'])):r for r in cube}
    check(cb[('Red',25)]['mass_g']=='100.0' and cb[('Red',7)]['mass_g']=='2.1952','Red cube mass anchors preserved')
    order=['Red','Orange','Yellow','Green','Blue','Violet']
    check([int(cb[(c,25)]['mass_calibration_H']) for c in order]==[1,13,143,1001,5005,15015],'Mass calibration H unchanged')
    check([int(cb[(c,25)]['charging_calibration_C']) for c in order]==[1,3,9,18,36,72],'Charging calibration C unchanged and separate')
    for r in cube:
        check(D(r['volume_cm3'])==(D(r['edge_mm'])/10)**3,'Cube geometry: '+r['basin']+'/'+r['edge_mm'])

    expected={
        'GLR':{'Red':(6,2),'Blue':(5,3)},
        'ID':{'Orange':(3,1),'Green':(4,1),'Blue':(4,1)},
        'IR':{'Orange':(3,1),'Green':(4,1),'Blue':(4,1)},
        'IA':{'Red':(2,1),'Orange':(3,2),'Yellow':(4,2),'Blue':(4,2)},
        'ATT':{'Orange':(3,2),'Green':(3,2),'Blue':(3,2)},
        'SR':{'Yellow':(2,1),'Green':(3,2),'Violet':(3,0)},
        'GEA':{'Red':(3,2),'Green':(2,1),'Blue':(3,2),'Violet':(4,0)},
        'GLR_LIGHT_PROPOSAL':{'Red':(2,1),'Blue':(1,2)},
    }
    lines=read_csv('data/ENCHANTMENT_RECIPES.csv')
    actual={}; costs=Counter(); masses=Counter()
    for r in lines:
        ident,c=r['recipe_id'],r['basin']; a,b=int(r['cubes_25_mm']),int(r['cubes_7_mm'])
        check(c not in actual.setdefault(ident,{}),'No duplicate recipe basin: '+ident+'/'+c)
        actual[ident][c]=(a,b)
        val=D(a)*D(cb[(c,25)]['recorded_raw_material_value_eln'])+D(b)*D(cb[(c,7)]['recorded_raw_material_value_eln'])
        mass=D(a)*D(cb[(c,25)]['mass_g'])+D(b)*D(cb[(c,7)]['mass_g'])
        check(val==D(r['raw_material_value_eln_unrounded']) and mass==D(r['raw_mass_g']),'Recipe line arithmetic: '+ident+'/'+c)
        costs[ident]+=val; masses[ident]+=mass
    check(actual==expected,'Latest user-corrected standard counts and separate light-robe proposal')
    totals=read_csv('data/RECIPE_TOTALS.csv')
    check(len(totals)==8,'Seven standard recipes and one marked proposal')
    for r in totals:
        i=r['recipe_id']
        check(D(r['raw_material_value_eln_unrounded'])==costs[i] and r['raw_material_value_eln_display']==cents(costs[i]),'Unrounded and displayed total: '+i)
        check(D(r['crystal_mass_g'])==masses[i],'Recipe mass: '+i)
        check(r['service_included']=='false' and r['vaen_and_dust_costs']=='TBD_NOT_ZERO','Subtotal exclusions: '+i)
        check(r['status']==('WORKING_PROPOSAL' if i=='GLR_LIGHT_PROPOSAL' else 'APPROVED'),'Recipe decision status: '+i)
    for r in m['enchantment_recipes']:
        check(r['counts']=={c:list(v) for c,v in expected[r['id']].items()},'JSON/CSV recipe agreement: '+r['id'])
        check(D(r['crystal_material_eln_unrounded'])==costs[r['id']],'JSON recipe arithmetic: '+r['id'])
        check(r['vaen_requirements'] is None and r['additional_dust_g'] is None,'Unselected resource amounts remain null: '+r['id'])
    groups=read_csv('data/PACKAGE_TOTALS.csv')
    check([r['raw_material_value_eln_display'] for r in groups]==['7041.51','9177.71','15246.70'],'Independently audited aggregate costs')
    for r in groups:
        ids=r['recipe_ids'].split(';')
        val=sum((costs[i] for i in ids),D(0))
        check(D(r['raw_material_value_eln_unrounded'])==val and cents(val)==r['raw_material_value_eln_display'],'Aggregate arithmetic: '+r['package'])

    prices=read_csv('data/CARD_BINDING_PRICES.csv')
    check([int(r['genesis_card_eln']) for r in prices]==[1100,2200,4350,8650,17200],'Final Card rank prices')
    check([int(r['permanent_personal_binding_eln']) for r in prices]==[2300,4600,8300,15200,29000],'Final personal Binding rank prices')
    eq={r['item']:int(r['base_price_eln']) for r in read_csv('data/EQUIPMENT_BASE_PRICES.csv')}
    check(eq=={'Standard sword':105,'Large waraxe':90,'Warmaul':60,'Massive sword':495,'Massive axe':495,'Massive maul':495,'Light mycelium leather':150,'Medium mycelium leather':330,'Full mycelium leather':540,'Standard chainmail shirt':200,'Full leather plus chainmail shirt':740},'Final equipment benchmarks and chainmail exception')
    market=read_csv('data/CRYSTAL_MARKET.csv')
    check([int(r['retail_eln_per_kg']) for r in market]==[200,350,600,1100,2300,5000,31000],'Retail crystal ladder unchanged')
    for r in market[:6]:
        check(D(r['independent_harvester_eln_per_kg'])==D('.4')*D(r['retail_eln_per_kg']),'40% ordinary harvester rate: '+r['basin'])
    check(market[6]['buyback_status']=='OPEN' and not market[6]['independent_harvester_eln_per_kg'],'No invented White buyback')
    harvest=read_csv('data/HARVEST_EXAMPLE.csv')
    check(sum((D(r['gross_eln']) for r in harvest),D(0))==5880,'Harvest example gross 5880')
    for r in harvest:
        check(D(r['harvest_kg'])*D(r['sale_eln_per_kg'])==D(r['gross_eln']),'Harvest line: '+r['basin'])
    check(D(m['harvest_example']['gross_eln'])/7==840,'Seven-way illustration 840 before costs')
    check([int(r['monthly_eln']) for r in read_csv('data/INCOME_REFERENCE.csv')]==[310,580,890,1290,3000,5100],'Incomes unchanged')

    service=m['routine_enchanting_service']
    check(service['approved_range_eln']==[100,200] and service['working_benchmark_eln']==150 and service['benchmark_status']=='WORKING_PROPOSAL','Service range versus benchmark distinction')
    for r in read_csv('data/ROBE_SCENARIOS.csv'):
        raw=costs[r['recipe_id']]
        for key,fee in [('low',100),('working',150),('high',200)]:
            check(cents(D(r['old_total_eln'])-150+raw+fee)==r['conditional_'+key+'_eln'],'Robe arithmetic / no duplicate service: '+r['scenario']+'/'+key)
        check(r['status'] in ['WORKING_PROPOSAL','DERIVED_CONDITIONAL'],'Robe quotes remain conditional')
    check(all(v is None for v in m['open_parameters'].values()),'Unselected parameters remain null, not zero')
    check(m['storage']['exact_basin_multipliers'] is None and m['storage']['device_capacity_kg'] is None,'Storage example does not become a capacity law')
    check(not m['repository_writes_performed'],'Checkpoint does not claim repository integration')

    graph=(P/'sources/attachments/D11_atlas/data/dungeon_graph.json').read_bytes()
    check(hashlib.sha256(graph).hexdigest()=='3e2685263e31213c9342469778464e57d0e139a4ce85d309479b9787c0a0b077','D11 graph unchanged')
    summary=json.loads((P/'sources/attachments/D11_companion/environment_summary_001.json').read_text())
    check((summary['nodes'],summary['passages'],summary['regions'],summary['water_features'])==(236,490,36,28),'D11 source counts preserved')
    loc=read_csv('data/D11_CRYSTAL_LOCATIONS.csv')
    check([int(r['node_count']) for r in loc]==[4,6,7,9] and sum(int(r['node_count']) for r in loc)==26,'26 proposed crystal nodes, no area inference')
    check(all(not r['stock_kg'] and not r['yield_kg_per_visit'] for r in loc),'No invented dungeon yield or stock')
    for required in ['README.md','executable.md','ACCUMULATED_MODEL.md','DECISION_LEDGER.md','OPEN_ITEMS.md','REPOSITORY_UPDATE_MAP.md','SOURCE_REGISTER.md','VALIDATION.md']:
        check((P/required).is_file(),'Required handoff document: '+required)
    if args.check_manifest:
        entries=(P/'SHA256SUMS.txt').read_text().splitlines()
        listed=set()
        for line in entries:
            sha,path=line.split('  ',1)
            check(not Path(path).is_absolute() and '..' not in Path(path).parts,'Safe manifest path: '+path)
            listed.add(path)
            check(hashlib.sha256((P/path).read_bytes()).hexdigest()==sha,'Package integrity: '+path)
        present={str(p.relative_to(P)) for p in P.rglob('*') if p.is_file() and p.name!='SHA256SUMS.txt'}
        check(listed==present,'Complete manifest coverage')
    print(json.dumps({'result':'PASS','checks':len(checks),'repository_sources_verified':len(refs),'catalogue_records':328,'recipes':8,'ordinary_crystal_buyback_example_eln':'5880','weapon_passive_crystals_eln':'7041.51','weapon_all_four_crystals_eln':'9177.71','armor_all_five_crystals_eln':'15246.70','manifest_checked':args.check_manifest},indent=2))

if __name__=='__main__':
    main()
