"""Read-only verification of the 2026-12-24 collector snapshot."""
import csv, hashlib, sqlite3, sys
from pathlib import Path
home = Path(__file__).resolve().parent
db = (Path(sys.argv[1]) if len(sys.argv)>1 else home.parent/'tax_database_pull_20261121'/'database').resolve()
errors = []
def digest(p):
    with p.open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()
with sqlite3.connect((db/'database.sqlite').as_uri()+'?mode=ro',uri=True) as c:
    if c.execute('pragma quick_check').fetchall()!=[('ok',)]:
        errors.append('SQLite quick_check failed')
    for t,n in dict(doc=669,clause=63392,param=1077,treaty=141,treaty_list=333,jurisdiction=25).items():
        actual=c.execute('select count(*) from '+t).fetchone()[0]
        print(t,actual)
        if actual!=n: errors.append(t+' changed')
with (db/'doc.csv').open(encoding='utf-8-sig',newline='') as f:
    docs=list(csv.DictReader(f))
if len(docs)!=669:errors.append('doc.csv count changed')
for r in docs:
    p=(db/r['file']).resolve()
    if not p.is_relative_to(db) or not p.is_file() or digest(p)!=r['sha256'].lower():
        errors.append(r['id'])
for line in (home/'files.sha256').read_text().splitlines():
    sha,name=line.split('  ',1)
    p=(home/name).resolve()
    if not p.is_relative_to(home) or not p.is_file() or digest(p)!=sha:errors.append(name)
print('Documents checked',len(docs),'Differences',len(errors))
for e in errors:print(e)
sys.exit(bool(errors))
