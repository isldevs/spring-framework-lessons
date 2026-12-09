#!/usr/bin/env python3
"""Record current immutable license bytes and actual retained JUnit manifest."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,zipfile
R=Path(__file__).resolve().parent; E=R.parent/'evidence'
with zipfile.ZipFile(R/'lib/junit-platform-console-standalone-1.12.2.jar') as jar:
 manifest=jar.read('META-INF/MANIFEST.MF').decode()
assert 'Engine-Version-junit-jupiter: 5.12.2' in manifest
assert 'Implementation-Version: 1.12.2' in manifest
(E/'java-junit-manifest.txt').write_text(manifest)
files=[{'file':str(p.relative_to(R)), 'bytes':p.stat().st_size,
        'sha256':hashlib.sha256(p.read_bytes()).hexdigest()}
       for p in sorted((R/'licenses').iterdir()) if p.is_file()]
licenses={'recorded_utc':datetime.now(timezone.utc).isoformat(),
 'license_files':files,'file_count':len(files),
 'software':[
  {'component':'OpenJDK runtime 21.0.13 Debian','license':'GPL-2.0 with Classpath Exception; assembly and bundled notices retained','files':['licenses/OpenJDK21-Debian-copyright.txt','licenses/OpenJDK21-ASSEMBLY_EXCEPTION.txt','licenses/GPL-2.txt']},
  {'component':'Eclipse ECJ 3.40.0','license':'EPL-2.0','files':['licenses/ecj-EPL-2.0.html']},
  {'component':'Spring Framework and spring-test 6.2.11','license':'Apache-2.0; artifact LICENSE/NOTICE retained'},
  {'component':'Micrometer 1.15.4','license':'Apache-2.0; artifact LICENSE/NOTICE retained'},
  {'component':'JUnit platform console 1.12.2/Jupiter 5.12.2','license':'EPL-2.0; bundled third-party license/notices retained'},
  {'component':'Jakarta Annotations API2.1.1','license':'EPL-2.0 OR GPL-2.0 WITH Classpath-exception-2.0 per retained artifact license'},
  {'component':'Original example/test/helper code','license':'MIT','files':['LICENSE']}],
 'notes':'License bytes reused unchanged from cached artifacts; the current file hashes and JUnit manifest are checked here. Maven dependency checksums are freshly verified separately. Framework-source artifact license/notices and hash provenance are retained under ../evidence/java-framework-source-*.'}
(E/'java-license-manifest.json').write_text(json.dumps(licenses,indent=2)+'\n')
print('Current retained license records:',len(files))
print('Actual JUnit manifest: Jupiter 5.12.2; platform 1.12.2')
