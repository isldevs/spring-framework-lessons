#!/usr/bin/env python3
"""Freshly compile and execute actual lifecycle tests and standalone demo."""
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
for name in ['main','test','results']:
 p=R/'build'/name
 if p.exists():shutil.rmtree(p)
 p.mkdir(parents=True)
cp=':'.join(str(p.relative_to(R)) for p in sorted((R/'lib').glob('*.jar')))
ecj=['java','-jar','lib/ecj-3.40.0.jar','-17','-parameters','-warn:none']
main=run([*ecj,'-cp',cp,'-d','build/main',*[str(p.relative_to(R)) for p in sorted((R/'src/main/java').rglob('*.java'))]],'compile-main')
test=run([*ecj,'-cp','build/main:'+cp,'-d','build/test',*[str(p.relative_to(R)) for p in sorted((R/'src/test/java').rglob('*.java'))]],'compile-test')
runtime_cp='build/main:build/test:'+cp
j=run(['java','-cp',runtime_cp,'org.junit.platform.console.ConsoleLauncher','execute','--disable-banner','--disable-ansi-colors','--select-class','lesson.initialization.LifecycleTest','--reports-dir','build/results','--details','tree'],'junit')
demo=run(['java','-cp','build/main:'+cp,'lesson.initialization.LifecycleDemo'],'application')
reports=[]
for p in sorted((R/'build/results').glob('TEST-*.xml')):
 reports.append({'file':str(p.relative_to(R)),**ET.parse(p).getroot().attrib});shutil.copy2(p,E/('java-'+p.name))
found=sum(int(x['tests']) for x in reports);failed=sum(int(x.get('failures','0'))+int(x.get('errors','0')) for x in reports);skipped=sum(int(x.get('skipped','0')) for x in reports)
assert (found,failed,skipped)==(3,0,0),reports
proofs=['lifecycle order: instantiated > populated > before-init > initialized > after-init > used','constructor repository absent: true','before init repository present: true','before init initialized: false','after init initialized: true','lookup returns original: true','normal use result: ready:repository','lazy lifecycle events after refresh: 0','lazy lifecycle events after lookup: 5','constructor dependency available inside constructor: true']
assert all(x in j.stdout.splitlines() for x in proofs)
demo_expected=['events before lookup: 5','lookup returns original: true','use result: ready:repository','instantiated | dependency=false | initialized=false','populated | dependency=true | initialized=false','before-init | dependency=true | initialized=false','initialized | dependency=true | initialized=true','after-init | dependency=true | initialized=true','used | dependency=true | initialized=true']
assert demo.stdout.splitlines()==demo_expected,demo.stdout
version=run(['java','-version'],'version');compiler=run(['java','-jar','lib/ecj-3.40.0.jar','-version'],'compiler-version')
hashes={str(p.relative_to(R)):hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted((R/'src').rglob('*.java'))}
(E/'java-source-hashes.sha256').write_text(''.join(h+'  '+p+'\n' for p,h in hashes.items()))
result={'tests_found':found,'tests_succeeded':found-failed-skipped,'tests_failed':failed,'tests_skipped':skipped,'spring':'6.2.11','spring_test':'6.2.11','junit':'5.12.2','junit_platform':'1.12.2','micrometer':'1.15.4','ecj':'3.40.0','class_target':'Java17','runtime':version.stderr.strip(),'compiler_version':compiler.stdout.strip(),'compile_exit':0,'junit_exit':j.returncode,'application_exit':demo.returncode,'compile_stderr_empty':not main.stderr and not test.stderr,'junit_stderr_empty':not j.stderr,'application_stderr_empty':not demo.stderr,'runtime_classpath':runtime_cp,'reports':reports,'source_sha256':hashes,'proof_lines':proofs,'application_output_lines':demo_expected,'target_lifecycle_order':['instantiated','populated','before-init','initialized','after-init','used'],'states':[{'stage':'instantiated','dependency_present':False,'initialized':False},{'stage':'populated','dependency_present':True,'initialized':False},{'stage':'before-init','dependency_present':True,'initialized':False},{'stage':'initialized','dependency_present':True,'initialized':True},{'stage':'after-init','dependency_present':True,'initialized':True},{'stage':'used','dependency_present':True,'initialized':True}],'verified_semantics':{'setter_dependency_population_after_target_construction':True,'before_hook_before_InitializingBean_callback':True,'after_hook_after_InitializingBean_callback':True,'normal_use_after_initialization':True,'original_target_returned_by_demo_processor':True,'getBean_does_not_repeat_eager_target_initialization':True,'lazy_target_not_created_at_refresh':True,'constructor_injected_dependency_present_inside_constructor':True},'scope':'Instrumented target only; setter injection is the illustrated path. Constructor DI occurs during construction. InitializingBean.afterPropertiesSet is the illustrated callback, not @PostConstruct. The observer returns the same target; not all post-processors wrap it. Default eager singleton and separate lazy lookup are tested; no claim that every bean initializes at refresh. No performance benchmark, complete framework trace or business/payment behavior claim.'}
(E/'java-verification-result.json').write_text(json.dumps(result,indent=2)+'\n')
print(j.stdout);print(demo.stdout);print(json.dumps({'tests':found,'failed':failed,'proofs':proofs},indent=2))
