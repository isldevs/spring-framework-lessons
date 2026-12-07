#!/usr/bin/env python3
from pathlib import Path
from datetime import datetime,timezone
import concurrent.futures,hashlib,json,urllib.request
R=Path(__file__).resolve().parent;E=R.parent/'evidence'
records=json.loads((R/'dependency-sources.json').read_text())
def check(record):
 p=R/'lib'/record['artifact'];url=record['url']+'.sha1'
 with urllib.request.urlopen(url,timeout=30) as response:body=response.read();status=response.status
 assert status==200
 published=body.decode().split()[0].strip().lower();actual=hashlib.sha1(p.read_bytes()).hexdigest();assert published==actual
 sha=hashlib.sha256(p.read_bytes()).hexdigest();assert sha==record['sha256']
 return {'artifact':p.name,'url':record['url'],'sha256':sha,'published_sha1':published,'published_sha1_verified':True,'published_sha1_http_status':status,'verified_utc':datetime.now(timezone.utc).isoformat()}
with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:checks=list(pool.map(check,records))
(R/'dependency-sources.json').write_text(json.dumps(checks,indent=2)+'\n');(E/'java-published-checksums.json').write_text(json.dumps(checks,indent=2)+'\n')
print('Fresh published checksum verification:',len(checks),'JARs')
