#!/usr/bin/env python3
"""Actually compile/run managed and isolated tests, recording distinct runtimes."""
from pathlib import Path
import hashlib
import json
import shutil
import subprocess
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent
E = ROOT.parent / 'evidence'
E.mkdir(exist_ok=True)


def run(command, stem):
    result = subprocess.run(command, cwd=ROOT, capture_output=True, text=True)
    (E / f'java-{stem}.stdout.txt').write_text(result.stdout)
    (E / f'java-{stem}.stderr.txt').write_text(result.stderr)
    (E / f'java-{stem}.exit-code.txt').write_text(str(result.returncode) + '\n')
    (E / f'java-{stem}.command.json').write_text(json.dumps({
        'command': command, 'cwd': str(ROOT), 'exit_code': result.returncode
    }, indent=2) + '\n')
    if result.returncode:
        raise RuntimeError(f'{stem} failed\n{result.stdout}\n{result.stderr}')
    return result


run(['sha256sum', '-c', 'dependencies.sha256'], 'dependencies')
for folder in ['core', 'main', 'test-spring', 'test-isolated', 'results-spring', 'results-isolated']:
    path = ROOT / 'build' / folder
    if path.exists():
        shutil.rmtree(path)
    path.mkdir(parents=True)
cp = ':'.join(str(p.relative_to(ROOT)) for p in sorted((ROOT / 'lib').glob('*.jar')))
junit_jar = 'lib/junit-platform-console-standalone-1.12.2.jar'
compiler = ['java', '-jar', 'lib/ecj-3.40.0.jar', '-17', '-parameters', '-warn:none']
core_sources = [
    'src/main/java/lesson/injection/PaymentGateway.java',
    'src/main/java/lesson/injection/ConstructorPaymentService.java',
]
managed_sources = [
    'src/main/java/lesson/injection/FieldPaymentService.java',
    'src/main/java/lesson/injection/PaymentConfig.java',
]
compilations = [
    run([*compiler, '-d', 'build/core', *core_sources], 'compile-core'),
    run([*compiler, '-cp', 'build/core:' + cp, '-d', 'build/main', *managed_sources], 'compile-managed'),
    run([*compiler, '-cp', 'build/core:build/main:' + cp, '-d', 'build/test-spring',
         'src/test/java/lesson/injection/SpringPaymentTest.java'], 'compile-spring-test'),
    run([*compiler, '-cp', 'build/core:' + junit_jar, '-d', 'build/test-isolated',
         'src/isolated-test/java/lesson/injection/ConstructorPaymentTest.java'], 'compile-isolated-test'),
]
managed_cp = 'build/core:build/main:build/test-spring:' + cp
isolated_cp = 'build/core:build/test-isolated:' + junit_jar
assert 'spring' not in isolated_cp.lower()
assert not any(p.name.startswith('spring') for p in (ROOT / 'build/core').rglob('*.class'))
base = ['org.junit.platform.console.ConsoleLauncher', 'execute', '--disable-banner', '--disable-ansi-colors']
managed = run(['java', '-cp', managed_cp, *base, '--select-class', 'lesson.injection.SpringPaymentTest',
               '--reports-dir', 'build/results-spring', '--details', 'tree'], 'junit-spring')
isolated = run(['java', '-cp', isolated_cp, *base, '--select-class', 'lesson.injection.ConstructorPaymentTest',
                '--reports-dir', 'build/results-isolated', '--details', 'tree'], 'junit-isolated')
groups = {}
for group in ['spring', 'isolated']:
    reports = []
    for path in sorted((ROOT / f'build/results-{group}').glob('TEST-*.xml')):
        attrs = ET.parse(path).getroot().attrib
        reports.append({'file': str(path.relative_to(ROOT)), **attrs})
        shutil.copy2(path, E / f'java-{group}-{path.name}')
    found = sum(int(x.get('tests', '0')) for x in reports)
    failed = sum(int(x.get('failures', '0')) + int(x.get('errors', '0')) for x in reports)
    skipped = sum(int(x.get('skipped', '0')) for x in reports)
    assert found == 2 and failed == 0 and skipped == 0, reports
    groups[group] = {'tests_found': found, 'tests_succeeded': found - failed - skipped,
                     'tests_failed': failed, 'tests_skipped': skipped, 'reports': reports,
                     'runtime_classpath': managed_cp if group == 'spring' else isolated_cp,
                     'junit_exit': 0}
proofs = [
    'managed field: demo-paid:2500', 'managed constructor: demo-paid:2500',
    'managed gateways same: true', 'manual field null: true', 'manual field pay: NullPointerException',
    'isolated result: fake-paid:2500', 'isolated gateway calls: 1', 'isolated charged cents: 2500',
    'isolated Spring class absent: true', 'explicit null guard: rejected',
]
stdout = managed.stdout + isolated.stdout
assert all(line in stdout.splitlines() for line in proofs)
version = run(['java', '-version'], 'version')
compiler_version = run(['java', '-jar', 'lib/ecj-3.40.0.jar', '-version'], 'compiler-version')
hashes = {str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest()
          for p in sorted((ROOT / 'src').rglob('*.java'))}
(E / 'java-source-hashes.sha256').write_text(''.join(v + '  ' + k + '\n' for k, v in hashes.items()))
result = {
    'tests_found': 4, 'tests_succeeded': 4, 'tests_failed': 0, 'tests_skipped': 0,
    'test_groups': groups, 'spring_tests_found': 2, 'isolated_tests_found': 2,
    'spring': '6.2.11', 'junit': '5.12.2', 'junit_platform': '1.12.2',
    'ecj': '3.40.0', 'class_target': 'Java17', 'runtime': version.stderr.strip(),
    'compiler_version': compiler_version.stdout.strip(),
    'source_sha256': hashes, 'proof_lines': proofs, 'compile_exit': 0, 'junit_exit': 0,
    'spring_junit_exit': managed.returncode, 'isolated_junit_exit': isolated.returncode,
    'compile_stderr_empty': all(not x.stderr for x in compilations),
    'spring_junit_stderr_empty': not managed.stderr, 'isolated_junit_stderr_empty': not isolated.stderr,
    'managed_runtime_classpath': managed_cp, 'isolated_runtime_classpath': isolated_cp,
    'isolated_runtime_no_spring_jars': True, 'isolated_spring_class_absent': True,
    'isolated_test_scope': 'Actual runtime contains only pure Java constructor service/interface, isolated test and standalone JUnit. Class.forName(ApplicationContext) throws ClassNotFoundException as asserted.',
    'null_safety_scope': 'Objects.requireNonNull in the constructor explicitly rejects null; constructor injection alone does not guarantee non-null.',
    'business_scope': 'In-memory demo/fake gateway; no real payment or comprehensive application behavior claim.',
}
(E / 'java-verification-result.json').write_text(json.dumps(result, indent=2) + '\n')
print(managed.stdout)
print(isolated.stdout)
print(json.dumps({'tests': 4, 'managed_group': 2, 'isolated_group': 2, 'isolated_cp': isolated_cp}, indent=2))
