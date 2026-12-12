#!/usr/bin/env python3
"""Execute the prepared Java-evidence assertions before expensive media QA.
This does not rerun Java compilation/JUnit or verify any rendered media.
"""
from pathlib import Path
import hashlib,json,re,textwrap
import xml.etree.ElementTree as ET
R=Path(__file__).resolve().parents[2]
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
p=R/'source/qa/verify.py';s=p.read_text()
start=s.index("    java=json.loads((R/'source/evidence/java-verification-result.json').read_text())")
end=s.index('    bounds=source_bounds(timing)',start)
g={'R':R,'sha':sha,'json':json,'re':re,'ET':ET,'hashlib':hashlib}
exec(compile(textwrap.dedent(s[start:end]),str(p)+' [Java evidence block]','exec'),g)
result={'status':'PASS prepared Java evidence assertions','scope':'Actual current raw logs/XML/source/JAR/document/stack hashes and case assertions; no Java rerun, media verification or listening review.','verifier_sha256':sha(p),'java':g['java_check']}
(R/'qa').mkdir(exist_ok=True)
(R/'qa/prepared-java-evidence-check.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({'status':result['status'],'tests':result['java']['tests'],'current_source_hashes':result['java']['tested_source_count'],'binary_JAR_hashes':result['java']['published_binary_dependency_hashes_verified'],'source_artifacts':result['java']['framework_source_jars_hashed'],'source_files':result['java']['framework_source_files_hashed'],'official_pages':result['java']['official_document_pages_hashed']},indent=2))
