#!/usr/bin/env python3
"""Record exact line-numbered implementation evidence from validated 6.2.11 sources."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import zipfile

ROOT = Path(__file__).resolve().parent
SPECS = [('refresh-eager-then-finish', 'AbstractApplicationContext.java', 625, 630, 'Normal refresh initializes remaining non-lazy singletons before finishRefresh.'), ('refresh-failure-cleanup-and-propagation', 'AbstractApplicationContext.java', 633, 646, 'The refresh catch logs a warning when enabled, destroys created singletons, cancels refresh and rethrows the exception.'), ('finish-factory-preinstantiates', 'AbstractApplicationContext.java', 981, 988, 'finishBeanFactoryInitialization freezes bean definitions and calls preInstantiateSingletons.'), ('cancel-refresh-deactivates', 'AbstractApplicationContext.java', 1012, 1022, 'cancelRefresh resets this context active flag to false after a refresh exception.'), ('destroy-created-singletons', 'AbstractApplicationContext.java', 1214, 1220, 'destroyBeans delegates to the BeanFactory destroySingletons cleanup.'), ('select-singleton-preinstantiation', 'DefaultListableBeanFactory.java', 1111, 1127, 'The pre-instantiation pass iterates bean definitions and schedules non-abstract singleton definitions.'), ('skip-lazy-mainline', 'DefaultListableBeanFactory.java', 1185, 1196, 'In the selected normal non-background path only non-lazy definitions are immediately instantiated.'), ('populate-before-initialize', 'AbstractAutowireCapableBeanFactory.java', 603, 608, 'Normal bean creation populates properties before initialization.'), ('initialization-cause-wrapped', 'AbstractAutowireCapableBeanFactory.java', 1813, 1833, 'The normal initializeBean path invokes initialization methods and wraps an exception in BeanCreationException while retaining its cause.'), ('initializingbean-callback-dispatch', 'AbstractAutowireCapableBeanFactory.java', 1865, 1876, 'invokeInitMethods dispatches InitializingBean.afterPropertiesSet on the selected target.'), ('failed-singleton-removal', 'AbstractBeanFactory.java', 335, 348, 'The selected singleton lookup/creation path removes the failed singleton and rethrows its BeansException; this is local bean cleanup.'), ('lookup-delegates-without-refresh', 'AbstractApplicationContext.java', 1287, 1291, 'The class-based context lookup checks activity and delegates to the BeanFactory. It does not execute refresh or its cancellation catch; actual tests establish this lazy lookup case remains active.')]

def run():
    provenance = json.loads((ROOT / 'java-framework-source-provenance.json').read_text())
    sources = {}
    for artifact in provenance['artifacts']:
        jar_file = ROOT / artifact['jar_file']
        jar_bytes = jar_file.read_bytes()
        assert hashlib.sha256(jar_bytes).hexdigest() == artifact['jar_sha256']
        assert hashlib.sha1(jar_bytes).hexdigest() == artifact['published_sha1']
        for license_file in artifact['license_provenance']['files']:
            assert hashlib.sha256((ROOT / license_file['local_file']).read_bytes()).hexdigest() == license_file['sha256']
        with zipfile.ZipFile(jar_file) as jar:
            for source in artifact['sources']:
                path = ROOT / source['local_file']
                data = path.read_bytes()
                assert data == jar.read(source['jar_entry'])
                assert hashlib.sha256(data).hexdigest() == source['sha256']
                assert 'Apache License, Version 2.0' in data.decode()
                sources[Path(source['jar_entry']).name] = (artifact, source)
    snippets = []
    for ident, filename, start, end, claim in SPECS:
        artifact, source = sources[filename]
        lines = (ROOT / source['local_file']).read_text().splitlines()
        snippets.append({'id': ident, 'source_file': source['local_file'], 'jar_entry': source['jar_entry'],
                         'source_sha256': source['sha256'], 'version': provenance['version'],
                         'source_artifact_url': artifact['url'], 'line_start': start, 'line_end': end,
                         'claim': claim, 'lines': [{'number': i, 'text': lines[i - 1]} for i in range(start, end + 1)]})
    result = {'version': provenance['version'], 'license': 'Apache-2.0; unmodified source headers and matching binary license/notices retained',
              'snippets': snippets,
              'scope': "Relevant6.2.11 normal mainline eager-singleton and lazy-lookup paths only. Runtime tests separately establish bad eager refresh failure, corrected fresh context success and later lazy lookup failure with a still-active context. No claim that every bean-creation failure terminates an already-running application, no uptime guarantee, no shutdown hook/transaction/proxy or complete lifecycle trace. No timing/performance result."}
    (ROOT / 'java-framework-source-claims.json').write_text(json.dumps(result, indent=2) + '\n')
    verification = {'checked_utc': datetime.now(timezone.utc).isoformat(), 'version': provenance['version'],
                    'verified_source_files': len(sources), 'exact_line_snippets': len(snippets),
                    'source_artifacts': len(provenance['artifacts']), 'all_source_files_equal_jar_entries': True,
                    'all_published_checksums_match': True, 'all_source_hashes_match': True,
                    'all_retained_license_notice_hashes_match': True,
                    'claim_file_sha256': hashlib.sha256((ROOT / 'java-framework-source-claims.json').read_bytes()).hexdigest()}
    (ROOT / 'java-framework-source-verification.json').write_text(json.dumps(verification, indent=2) + '\n')
    print(json.dumps(verification, indent=2))

if __name__ == '__main__':
    run()
