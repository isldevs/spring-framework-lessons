#!/usr/bin/env python3
"""Freshly compile and execute actual post-processor tests and standalone demo."""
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
j=run(['java','-cp',runtime_cp,'org.junit.platform.console.ConsoleLauncher','execute','--disable-banner','--disable-ansi-colors','--select-class','lesson.postprocessor.PostProcessorTest','--reports-dir','build/results','--details','tree'],'junit')
demo=run(['java','-cp','build/main:'+cp,'lesson.postprocessor.PostProcessorDemo'],'application')
reports=[]
for p in sorted((R/'build/results').glob('TEST-*.xml')):
 reports.append({'file':str(p.relative_to(R)),**ET.parse(p).getroot().attrib});shutil.copy2(p,E/('java-'+p.name))
found=sum(int(x['tests']) for x in reports);failed=sum(int(x.get('failures','0'))+int(x.get('errors','0')) for x in reports);skipped=sum(int(x.get('skipped','0')) for x in reports)
assert (found,failed,skipped)==(3,0,0),reports
proofs = [
 'lifecycle order: constructed > before-init > initialized > after-init > wrapper-created > caller-received-wrapper > wrapper-call > target-call',
 'context exposes wrapper: true', 'wrapper delegates same original: true',
 'before init initialized: false', 'after init initialized: true',
 'wrapper use result: wrapped:hello', 'wrapper and target calls: 1, 1',
 'non-target unchanged: true', 'factory callback saw definition: true',
 'factory callback saw target singleton: false', 'factory attribute: metadata-only']
assert all(x in j.stdout.splitlines() for x in proofs),j.stdout
expected = [
 'events before lookup: 5', 'exposed class: WrappedMessageService',
 'exposed is original: false', 'wrapper delegates original: true',
 'before init initialized: false', 'after init initialized: true',
 'use result: wrapped:hello', 'wrapper calls: 1', 'target calls: 1',
 'trace: constructed > before-init > initialized > after-init > wrapper-created > caller-received-wrapper > wrapper-call > target-call',
 'factory callback saw definition: true', 'factory callback saw target singleton: false',
 'factory attribute: metadata-only', 'non-target unchanged: true']
assert demo.stdout.splitlines()==expected,demo.stdout
version=run(['java','-version'],'version')
compiler=run(['java','-jar','lib/ecj-3.40.0.jar','-version'],'compiler-version')
hashes={str(p.relative_to(R)):hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted((R/'src').rglob('*.java'))}
(E/'java-source-hashes.sha256').write_text(''.join(h+'  '+p+'\n' for p,h in hashes.items()))
result={
 'tests_found':found,'tests_succeeded':found-failed-skipped,'tests_failed':failed,'tests_skipped':skipped,
 'spring':'6.2.11','spring_test':'6.2.11','junit':'5.12.2','junit_platform':'1.12.2',
 'micrometer':'1.15.4','ecj':'3.40.0','class_target':'Java17',
 'runtime':version.stderr.strip(),'compiler_version':compiler.stdout.strip(),
 'compile_exit':0,'junit_exit':j.returncode,'application_exit':demo.returncode,
 'compile_stderr_empty':not main.stderr and not test.stderr,
 'junit_stderr_empty':not j.stderr,'application_stderr_empty':not demo.stderr,
 'runtime_classpath':runtime_cp,'reports':reports,'source_sha256':hashes,
 'test_names':[
  'exposesCompatibleWrapperAfterInitializationAndDelegatesToOriginal',
  'leavesNonTargetBeanUnchanged',
  'factoryProcessorChangesMetadataBeforeTargetSingletonExists'],
 'proof_lines':proofs,'application_output_lines':expected,
 'target_lifecycle_order':['constructed','before-init','initialized','after-init','wrapper-created','caller-received-wrapper','wrapper-call','target-call'],
 'verified_semantics':{
  'before_hook_receives_original_uninitialized_target':True,
  'after_hook_receives_original_initialized_target':True,
  'context_exposes_compatible_interface_wrapper':True,
  'wrapper_differs_from_original_target':True,
  'wrapper_delegates_same_original_target':True,
  'wrapper_and_target_each_called_once':True,
  'getBean_does_not_repeat_target_initialization':True,
  'non_target_instance_unchanged':True,
  'factory_processor_sees_definition_before_target_singleton':True,
  'factory_processor_sets_metadata_attribute_without_getBean':True},
 'scope':'Normal initialization path for this target only. The target uses InitializingBean.afterPropertiesSet, not @PostConstruct. This is an ordinary handwritten delegating wrapper implementing MessageService, not a JDK/CGLIB/Spring AOP proxy. Not all post-processors wrap or proxy beans; advanced early reference or short-circuit proxy paths are outside this example. The BFPP control asserts this target singleton is absent at that callback, not that no beans anywhere can exist. No performance benchmark or complete business correctness claim.'}
(E/'java-verification-result.json').write_text(json.dumps(result,indent=2)+'\n')
print(j.stdout);print(demo.stdout)
print(json.dumps({'tests':found,'failed':failed,'proofs':proofs},indent=2))
