#!/usr/bin/env python3
"""Compile and execute fresh Jakarta PostConstruct lifecycle verification."""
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
j=run(['java','-Djava.util.logging.config.file=logging.properties','-cp',runtime_cp,'org.junit.platform.console.ConsoleLauncher','execute','--disable-banner','--disable-ansi-colors','--select-class','lesson.postconstruct.PostConstructTest','--reports-dir','build/results','--details','tree'],'junit')
demo=run(['java','-cp','build/main:'+cp,'lesson.postconstruct.PostConstructDemo'],'application')
reports=[]
for p in sorted((R/'build/results').glob('TEST-*.xml')):
 reports.append({'file':str(p.relative_to(R)),**ET.parse(p).getroot().attrib});shutil.copy2(p,E/('java-'+p.name))
found=sum(int(x['tests']) for x in reports);failed=sum(int(x.get('failures','0'))+int(x.get('errors','0')) for x in reports);skipped=sum(int(x.get('skipped','0')) for x in reports)
assert (found,failed,skipped)==(3,0,0),reports
stages=['constructed','injected','post-construct','validated','used']
states=[{'stage':stage,'dependency_present':dep,'validated':ready} for stage,dep,ready in [('constructed',False,False),('injected',True,False),('post-construct',True,False),('validated',True,True),('used',True,True)]]
proofs=[
 'lifecycle order: constructed > injected > post-construct > validated > used',
 'constructor dependency present: false','callback dependency present: true',
 'configuration validated: true','callback calls: 1','use result: ready:payments.example.test',
 'unrelated lazy creations during target callback: 0','unrelated lazy creations after lookup: 1',
 'invalid exception: BeanCreationException','invalid nested cause: IllegalStateException',
 'invalid cause message: endpoint must use https and include a host','invalid context active: false',
 'plain new dependency present: false','plain new callback calls: 0','plain new validated: false']
assert all(x in j.stdout.splitlines() for x in proofs),j.stdout
expected=[
 'events before lookup: 4','same bean on repeated lookup: true','callback calls: 1',
 'dependency available in callback: true','configuration validated: true',
 'unrelated lazy creations before use: 0','use result: ready:payments.example.test',
 'trace: constructed > injected > post-construct > validated > used',
 *[f"{s['stage']} | dependency={str(s['dependency_present']).lower()} | validated={str(s['validated']).lower()}" for s in states],
 'unrelated lazy creations after lookup: 1']
assert demo.stdout.splitlines()==expected,demo.stdout
stack=E/'java-invalid-context-stacktrace.txt';stacktext=stack.read_text()
assert 'org.springframework.beans.factory.BeanCreationException' in stacktext
assert 'Caused by: java.lang.IllegalStateException: endpoint must use https and include a host' in stacktext
assert 'PaymentClient.validate' in stacktext and 'InitDestroyAnnotationBeanPostProcessor' in stacktext
version=run(['java','-version'],'version');compiler=run(['java','-jar','lib/ecj-3.40.0.jar','-version'],'compiler-version')
hashes={str(p.relative_to(R)):hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted((R/'src').rglob('*.java'))}
(E/'java-source-hashes.sha256').write_text(''.join(h+'  '+p+'\n' for p,h in hashes.items()))
result={'tests_found':found,'tests_succeeded':found-failed-skipped,'tests_failed':failed,'tests_skipped':skipped,
 'spring':'6.2.11','spring_test':'6.2.11','jakarta_annotation_api':'2.1.1','annotation_namespace':'jakarta.annotation.PostConstruct',
 'junit':'5.12.2','junit_platform':'1.12.2','micrometer':'1.15.4','ecj':'3.40.0','class_target':'Java17',
 'runtime':version.stderr.strip(),'compiler_version':compiler.stdout.strip(),
 'compile_exit':0,'junit_exit':j.returncode,'application_exit':demo.returncode,
 'compile_stderr_empty':not main.stderr and not test.stderr,'junit_stderr_empty':not j.stderr,'application_stderr_empty':not demo.stderr,
 'runtime_classpath':runtime_cp,'reports':reports,'source_sha256':hashes,
 'test_names':['validatesInjectedDependencyAfterConstructionAndBeforeUse','invalidConfigurationFailsDuringPostConstruct','plainNewDoesNotInjectOrInvokeAnnotatedCallback'],
 'proof_lines':proofs,'application_output_lines':expected,'target_lifecycle_order':stages,'states':states,
 'invalid_configuration':{'exception':'org.springframework.beans.factory.BeanCreationException','root_cause':'java.lang.IllegalStateException','root_message':'endpoint must use https and include a host','context_active':False,'stacktrace_file':stack.name,'stacktrace_sha256':hashlib.sha256(stack.read_bytes()).hexdigest(),'capture':'Actual caught exception.printStackTrace; no fabricated stack or error text'},
 'logging_policy':'JUnit process uses logging.properties to suppress the expected context-refresh warning; actual thrown exception and nested cause retained in full raw stacktrace. Standalone valid demo uses default logging.',
 'verified_semantics':{'constructor_precedes_setter_injection':True,'settings_absent_in_constructor':True,'settings_available_during_post_construct':True,'callback_validates_injected_configuration':True,'same_ready_singleton_from_repeated_lookup':True,'callback_runs_once_for_this_target':True,'normal_use_follows_callback':True,'invalid_configuration_throws_actual_startup_failure':True,'unrelated_lazy_bean_not_created_during_target_callback':True,'unrelated_lazy_bean_created_on_own_lookup':True,'plain_new_does_not_trigger_setter_or_callback':True},
 'scope':'Normal Spring-managed component path for PaymentClient using setter-injected Settings. Trace is already constructor-supplied instrumentation, so this does not imply all dependency injection occurs after construction. jakarta.annotation.PostConstruct validates this bean after setter population and before normal use; it does not imply every application bean is ready. The unrelated lazy control shows that boundary. Callback is processed inside the before-initialization BPP phase, not after all BPPs. No transactional/AOP proxy advice during the callback is assumed or tested. Plain Java new does not automatically activate annotations. No benchmark, external payment or network access occurs.'}
(E/'java-verification-result.json').write_text(json.dumps(result,indent=2)+'\n')
print(j.stdout);print(demo.stdout);print(json.dumps({'tests':found,'failed':failed,'proofs':proofs},indent=2))
