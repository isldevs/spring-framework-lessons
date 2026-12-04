#!/usr/bin/env python3
"""Compile/run distinct actual isolated and managed test runtimes; retain evidence."""
from pathlib import Path
import hashlib,json,shutil,subprocess,xml.etree.ElementTree as ET
R=Path(__file__).resolve().parent;E=R.parent/'evidence';E.mkdir(exist_ok=True)
def run(cmd,stem):
 p=subprocess.run(cmd,cwd=R,capture_output=True,text=True)
 for ext,value in [('stdout.txt',p.stdout),('stderr.txt',p.stderr),('exit-code.txt',str(p.returncode)+'\n')]:(E/f'java-{stem}.{ext}').write_text(value)
 (E/f'java-{stem}.command.json').write_text(json.dumps({'command':cmd,'cwd':str(R),'exit_code':p.returncode},indent=2)+'\n')
 if p.returncode:raise RuntimeError(stem+' failed\n'+p.stdout+'\n'+p.stderr)
 return p
run(['sha256sum','-c','dependencies.sha256'],'dependencies')
for name in ['core','managed','test-isolated','test-spring','results-isolated','results-spring']:
 p=R/'build'/name
 if p.exists():shutil.rmtree(p)
 p.mkdir(parents=True)
all_cp=':'.join(str(p.relative_to(R)) for p in sorted((R/'lib').glob('*.jar')))
junit='lib/junit-platform-console-standalone-1.12.2.jar'
compiler=['java','-jar','lib/ecj-3.40.0.jar','-17','-parameters','-warn:none']
sources=lambda folder:[str(p.relative_to(R)) for p in sorted((R/folder).rglob('*.java'))]
compiles=[
 run([*compiler,'-d','build/core',*sources('src/main/java')],'compile-core'),
 run([*compiler,'-cp','build/core:'+all_cp,'-d','build/managed',*sources('src/spring/java')],'compile-managed'),
 run([*compiler,'-cp','build/core:'+junit,'-d','build/test-isolated',*sources('src/isolated-test/java')],'compile-isolated-test'),
 run([*compiler,'-cp','build/core:build/managed:'+all_cp,'-d','build/test-spring',*sources('src/test/java')],'compile-spring-test'),
]
isolated_cp='build/core:build/test-isolated:'+junit
managed_cp='build/core:build/managed:build/test-spring:'+all_cp
assert 'spring' not in isolated_cp.lower()
base=['org.junit.platform.console.ConsoleLauncher','execute','--disable-banner','--disable-ansi-colors']
isolated=run(['java','-cp',isolated_cp,*base,'--select-class','lesson.unittest.OrderServiceUnitTest','--reports-dir','build/results-isolated','--details','tree'],'junit-isolated')
managed=run(['java','-cp',managed_cp,*base,'--select-class','lesson.unittest.ManagedOrderTest','--reports-dir','build/results-spring','--details','tree'],'junit-spring')
groups={}
for group,expected in [('isolated',2),('spring',1)]:
 reports=[]
 for p in sorted((R/'build'/f'results-{group}').glob('TEST-*.xml')):
  reports.append({'file':str(p.relative_to(R)),**ET.parse(p).getroot().attrib});shutil.copy2(p,E/f'java-{group}-{p.name}')
 found=sum(int(x['tests']) for x in reports);failed=sum(int(x.get('failures','0'))+int(x.get('errors','0')) for x in reports);skipped=sum(int(x.get('skipped','0')) for x in reports)
 assert (found,failed,skipped)==(expected,0,0),reports
 groups[group]={'tests_found':found,'tests_succeeded':found,'tests_failed':failed,'tests_skipped':skipped,'reports':reports,'runtime_classpath':isolated_cp if group=='isolated' else managed_cp,'junit_exit':0}
proofs=['isolated Spring class absent: true','isolated result: order:fake-paid:2500','isolated gateway calls: 1','isolated charged cents: 2500','isolated gateway same reference: true','invalid quantity: IllegalArgumentException','invalid quantity gateway calls: 0','managed context started: true','managed service result: order:demo-paid:2500','managed gateway same reference: true']
assert all(x in (isolated.stdout+managed.stdout).splitlines() for x in proofs)
version=run(['java','-version'],'version');ecj=run(['java','-jar','lib/ecj-3.40.0.jar','-version'],'compiler-version')
hashes={str(p.relative_to(R)):hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted((R/'src').rglob('*.java'))}
(E/'java-source-hashes.sha256').write_text(''.join(h+'  '+p+'\n' for p,h in hashes.items()))
result={'tests_found':3,'tests_succeeded':3,'tests_failed':0,'tests_skipped':0,'isolated_tests_found':2,'spring_tests_found':1,'test_groups':groups,'spring':'6.2.11','spring_test':'6.2.11','junit':'5.12.2','junit_platform':'1.12.2','micrometer':'1.15.4','ecj':'3.40.0','class_target':'Java17','runtime':version.stderr.strip(),'compiler_version':ecj.stdout.strip(),'compile_exit':0,'junit_exit':0,'compile_stderr_empty':all(not x.stderr for x in compiles),'isolated_junit_stderr_empty':not isolated.stderr,'spring_junit_stderr_empty':not managed.stderr,'source_sha256':hashes,'proof_lines':proofs,'isolated_runtime_classpath':isolated_cp,'managed_runtime_classpath':managed_cp,'isolated_runtime_no_spring_jars':True,'isolated_spring_class_absent':True,'business_input':{'unit_cents':1250,'quantity':2,'total_cents':2500},'business_result':'order:fake-paid:2500','relevant_interactions':{'gateway_calls':1,'last_cents':2500,'same_constructor_reference':True,'invalid_quantity_calls':0},'scope':'Two genuine isolated tests run in a separate Java process with only core classes, isolated test and standalone JUnit. ApplicationContext class absence asserted in both tests. One separate Spring context test demonstrates the same plain Java service can be managed; it is not part of the isolated-runtime proof. Isolated tests verify calculation, return value, interactions and invalid-input guard, not Spring wiring/proxies. No real payment, benchmark, comprehensive business coverage or standalone application run claimed.'}
(E/'java-verification-result.json').write_text(json.dumps(result,indent=2)+'\n')
print(isolated.stdout);print(managed.stdout);print(json.dumps({'tests':3,'isolated':2,'separate_managed':1,'isolated_runtime_classpath':isolated_cp,'proofs':proofs},indent=2))
