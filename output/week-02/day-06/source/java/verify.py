#!/usr/bin/env python3
"""Compile/run the three real Spring selection context tests; capture evidence."""
from pathlib import Path
import hashlib,json,shutil,subprocess,xml.etree.ElementTree as ET
R=Path(__file__).resolve().parent;E=R.parent/'evidence';E.mkdir(exist_ok=True)
def run(cmd,stem):
 p=subprocess.run(cmd,cwd=R,capture_output=True,text=True)
 for ext,value in [('stdout.txt',p.stdout),('stderr.txt',p.stderr),('exit-code.txt',str(p.returncode)+'\n')]: (E/f'java-{stem}.{ext}').write_text(value)
 (E/f'java-{stem}.command.json').write_text(json.dumps({'command':cmd,'cwd':str(R),'exit_code':p.returncode},indent=2)+'\n')
 if p.returncode:raise RuntimeError(stem+' failed\n'+p.stdout+'\n'+p.stderr)
 return p
run(['sha256sum','-c','dependencies.sha256'],'dependencies')
for name in ['main','test','results']:
 p=R/'build'/name
 if p.exists():shutil.rmtree(p)
 p.mkdir(parents=True)
cp=':'.join(str(p.relative_to(R)) for p in sorted((R/'lib').glob('*.jar')))
ecj=['java','-jar','lib/ecj-3.40.0.jar','-17','-parameters','-warn:none']
main=run([*ecj,'-cp',cp,'-d','build/main',*[str(p.relative_to(R)) for p in sorted((R/'src/main/java').rglob('*.java'))]],'compile-main')
test=run([*ecj,'-cp','build/main:'+cp,'-d','build/test',*[str(p.relative_to(R)) for p in sorted((R/'src/test/java').rglob('*.java'))]],'compile-test')
runtime_cp='build/main:build/test:'+cp
j=run(['java','-cp',runtime_cp,'org.junit.platform.console.ConsoleLauncher','execute','--disable-banner','--disable-ansi-colors','--select-class','lesson.selection.SelectionTest','--reports-dir','build/results','--details','tree'],'junit')
reports=[]
for p in sorted((R/'build/results').glob('TEST-*.xml')):
 reports.append({'file':str(p.relative_to(R)),**ET.parse(p).getroot().attrib});shutil.copy2(p,E/('java-'+p.name))
found=sum(int(x['tests']) for x in reports);failed=sum(int(x.get('failures','0'))+int(x.get('errors','0')) for x in reports);skipped=sum(int(x.get('skipped','0')) for x in reports)
assert (found,failed,skipped)==(3,0,0),reports
proofs=['ambiguous candidates: 2','ambiguous startup: failed','ambiguous exception: UnsatisfiedDependencyException','ambiguous root: NoUniqueBeanDefinitionException','primary startup: started','primary selected: CardPaymentGateway','primary same reference: true','qualified startup: started','qualified selected: BankPaymentGateway','card remains primary: true','qualified same reference: true','injection parameter: dependency','bean ids: cardGateway, bankGateway']
assert all(x in j.stdout.splitlines() for x in proofs)
version=run(['java','-version'],'version');compiler=run(['java','-jar','lib/ecj-3.40.0.jar','-version'],'compiler-version')
hashes={str(p.relative_to(R)):hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted((R/'src').rglob('*.java'))}
(E/'java-source-hashes.sha256').write_text(''.join(h+'  '+p+'\n' for p,h in hashes.items()))
result={'tests_found':found,'tests_succeeded':found-failed-skipped,'tests_failed':failed,'tests_skipped':skipped,'spring':'6.2.11','spring_test':'6.2.11','junit':'5.12.2','junit_platform':'1.12.2','ecj':'3.40.0','class_target':'Java17','runtime':version.stderr.strip(),'compiler_version':compiler.stdout.strip(),'compile_exit':0,'junit_exit':j.returncode,'compile_stderr_empty':not main.stderr and not test.stderr,'junit_stderr_empty':not j.stderr,'expected_negative_refresh_warning':True,'runtime_classpath':runtime_cp,'reports':reports,'source_sha256':hashes,'proof_lines':proofs,'verified_semantics':{'single_valued_ambiguous_required_injection_fails':True,'primary_prefers_card_among_eligible':True,'qualifier_bank_excludes_primary_card':True,'selected_implementation_and_exact_reference_asserted':True,'two_compatible_candidates_per_context':True,'injection_name_does_not_match_bean_ids':True},'scope':'Three independent context refreshes; constructor single-valued injection. Primary and qualifier examples are separate. No Boot, standalone application, payment execution or universal candidate-resolution algorithm claim.'}
(E/'java-verification-result.json').write_text(json.dumps(result,indent=2)+'\n')
print(j.stdout);print(json.dumps({'tests':found,'failed':failed,'proofs':proofs},indent=2))
