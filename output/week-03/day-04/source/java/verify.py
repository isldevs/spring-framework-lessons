#!/usr/bin/env python3
"""Compile and execute actual eager-refresh, corrected and lazy-failure tests."""
from pathlib import Path
import hashlib,json,shutil,subprocess,xml.etree.ElementTree as ET
R=Path(__file__).resolve().parent;E=R.parent/'evidence';E.mkdir(exist_ok=True)
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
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
logging=['-Djava.util.logging.config.file=logging.properties']
j=run(['java',*logging,'-cp',runtime_cp,'org.junit.platform.console.ConsoleLauncher','execute','--disable-banner','--disable-ansi-colors','--select-class','lesson.initfailure.InitializationFailureTest','--reports-dir','build/results','--details','tree'],'junit')
demo=run(['java',*logging,'-cp','build/main:'+cp,'lesson.initfailure.InitializationFailureDemo'],'application')
reports=[]
for p in sorted((R/'build/results').glob('TEST-*.xml')):
 reports.append({'file':str(p.relative_to(R)),**ET.parse(p).getroot().attrib});shutil.copy2(p,E/('java-'+p.name))
found=sum(int(x['tests']) for x in reports);failed=sum(int(x.get('failures','0'))+int(x.get('errors','0')) for x in reports);skipped=sum(int(x.get('skipped','0')) for x in reports)
assert (found,failed,skipped)==(3,0,0),reports
failure=['constructed','initializing','rejected'];success=['constructed','initializing','initialized','used']
proofs=['eager refresh failed: true','eager exception: BeanCreationException','eager root cause: IllegalStateException','eager root message: endpoint must use https and include a host','eager context active: false','eager trace: constructed > initializing > rejected','corrected refresh passed: true','corrected context active: true','corrected result: ready:api.example.test','corrected callback calls: 1','corrected trace: constructed > initializing > initialized > used','lazy refresh passed: true','lazy callback calls after refresh: 0','lazy lookup failed: true','lazy context active after failure: true','healthy bean result after failure: healthy','lazy trace: constructed > initializing > rejected']
assert all(x in j.stdout.splitlines() for x in proofs),j.stdout
expected=['eager refresh: failed','eager exception: BeanCreationException','eager root cause: IllegalStateException','eager root message: endpoint must use https and include a host','eager context active: false','eager trace: constructed > initializing > rejected','corrected refresh: passed','corrected context active: true','corrected result: ready:api.example.test','corrected callback calls: 1','corrected trace: constructed > initializing > initialized > used','lazy refresh: passed','lazy events after refresh: 0','lazy lookup: failed','lazy exception: BeanCreationException','lazy root cause: IllegalStateException','lazy context active after failure: true','healthy bean result after failure: healthy','lazy trace: constructed > initializing > rejected']
assert demo.stdout.splitlines()==expected,demo.stdout
stacks={}
for case,name in [('eager_invalid','java-eager-refresh-stacktrace.txt'),('lazy_invalid','java-lazy-lookup-stacktrace.txt')]:
 p=E/name;text=p.read_text();assert 'org.springframework.beans.factory.BeanCreationException' in text
 assert 'Caused by: java.lang.IllegalStateException: endpoint must use https and include a host' in text
 assert 'ConfigValidator.afterPropertiesSet' in text
 stacks[case]={'file':name,'sha256':sha(p),'exception':'org.springframework.beans.factory.BeanCreationException','root_cause':'java.lang.IllegalStateException','root_message':'endpoint must use https and include a host','capture':'Actual caught exception.printStackTrace; no fabricated stack or error text'}
version=run(['java','-version'],'version');compiler=run(['java','-jar','lib/ecj-3.40.0.jar','-version'],'compiler-version')
hashes={str(p.relative_to(R)):sha(p) for p in sorted((R/'src').rglob('*.java'))};(E/'java-source-hashes.sha256').write_text(''.join(h+'  '+p+'\n' for p,h in hashes.items()))
result={'tests_found':found,'tests_succeeded':found-failed-skipped,'tests_failed':failed,'tests_skipped':skipped,'spring':'6.2.11','spring_test':'6.2.11','initialization_callback':'org.springframework.beans.factory.InitializingBean.afterPropertiesSet','junit':'5.12.2','junit_platform':'1.12.2','micrometer':'1.15.4','ecj':'3.40.0','class_target':'Java17','runtime':version.stderr.strip(),'compiler_version':compiler.stdout.strip(),'compile_exit':0,'junit_exit':j.returncode,'application_exit':demo.returncode,'compile_stderr_empty':not main.stderr and not test.stderr,'junit_stderr_empty':not j.stderr,'application_stderr_empty':not demo.stderr,'runtime_classpath':runtime_cp,'reports':reports,'source_sha256':hashes,'test_names':['eagerInitializationFailureAbortsContextRefresh','correctedConfigurationInitializesInAFreshContext','lazyLookupFailureDoesNotDeactivateAlreadyRunningContext'],'proof_lines':proofs,'application_output_lines':expected,'failure_lifecycle_order':failure,'success_lifecycle_order':success,'cases':{'eager_invalid':{'singleton':True,'lazy':False,'refresh_passed':False,'context_active_after_failure':False,'callback_calls':1,'trace':failure},'corrected_valid':{'separate_fresh_context':True,'singleton':True,'lazy':False,'refresh_passed':True,'context_active':True,'initialized':True,'callback_calls':1,'same_ready_bean_on_repeated_lookup':True,'result':'ready:api.example.test','trace':success},'lazy_invalid':{'singleton':True,'lazy':True,'refresh_passed':True,'callback_calls_after_refresh':0,'events_after_refresh':0,'later_lookup_passed':False,'context_active_after_lookup_failure':True,'failed_bean_in_singleton_cache':False,'same_healthy_bean_after_failure':True,'healthy_result_after_failure':'healthy','callback_calls_after_lookup':1,'trace':failure}},'stacktraces':stacks,'logging_policy':'JUnit and standalone demo use logging.properties SEVERE to suppress expected invalid-refresh warnings. Actual thrown eager/lazy exceptions and nested causes are retained in full raw stacktraces; this does not imply Spring never logs warnings.','verified_semantics':{'non_lazy_singleton_is_initialized_during_refresh':True,'callback_rejects_actual_invalid_required_configuration':True,'actual_bean_creation_exception_root_cause_captured':True,'eager_initialization_failure_aborts_refresh':True,'eager_failed_context_inactive':True,'corrected_configuration_uses_separate_fresh_context':True,'corrected_context_active_and_bean_ready':True,'lazy_bad_bean_not_initialized_during_refresh':True,'lazy_initialization_failure_occurs_on_later_lookup':True,'lazy_failure_does_not_deactivate_this_running_context':True,'another_healthy_bean_still_usable_after_lazy_failure':True},'scope':'Actual normal singleton lifecycle using InitializingBean.afterPropertiesSet. Settings and Trace are constructor supplied; Trace is pre-created observation instrumentation registered by supplier. The eager invalid and corrected cases use separate fresh contexts. Lazy behavior is demonstrated with no eager dependent forcing initialization; getBean failure leaves this context active and HealthyBean usable. This does not imply every runtime bean failure shuts down an already running application, nor guarantee that application code will always recover. Normal refresh source cleans up already-created singletons; no universal external-side-effect rollback or partially-created failed-bean destruction claim is made. URI validation uses reserved example.test data without any network request or payment. No benchmark, servlet server, JVM termination or transaction/proxy behavior is asserted.'}
(E/'java-verification-result.json').write_text(json.dumps(result,indent=2)+'\n');print(j.stdout);print(demo.stdout);print(json.dumps({'tests':found,'failed':failed,'proofs':proofs},indent=2))
