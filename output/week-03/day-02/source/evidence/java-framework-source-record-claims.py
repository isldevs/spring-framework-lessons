#!/usr/bin/env python3
"""Record exact line-numbered implementation evidence from validated 6.2.11 sources."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import zipfile

ROOT = Path(__file__).resolve().parent
SPECS = [
    ('pre-instantiation-boundary', 'AbstractAutowireCapableBeanFactory.java', 516, 529,
     'createBean may return a pre-instantiation result before entering doCreateBean; the illustrated doCreateBean route is an ordinary selected path.'),
    ('populate-and-initialize-exposed-object', 'AbstractAutowireCapableBeanFactory.java', 603, 608,
     'doCreateBean populates the target and assigns initializeBean\'s returned reference to exposedObject.'),
    ('early-reference-boundary', 'AbstractAutowireCapableBeanFactory.java', 618, 628,
     'An early singleton reference may adjust exposedObject in the circular-reference branch. This example does not exercise that branch.'),
    ('returned-exposed-object', 'AbstractAutowireCapableBeanFactory.java', 645, 655,
     'After disposable-bean registration the selected creation path returns exposedObject, which may differ from the initial target.'),
    ('before-chain-result', 'AbstractAutowireCapableBeanFactory.java', 424, 436,
     'The before chain passes each non-null returned object to the next processor. A null return stops that chain and retains its preceding object.'),
    ('after-chain-result', 'AbstractAutowireCapableBeanFactory.java', 440, 452,
     'The after chain passes each non-null returned object to the next processor. A null return stops that chain and retains its preceding object.'),
    ('initialization-phases', 'AbstractAutowireCapableBeanFactory.java', 1813, 1833,
     'initializeBean invokes Aware callbacks, conditionally applies the before chain, invokes init methods, conditionally applies the after chain, and returns wrappedBean.'),
    ('factory-metadata-contract', 'BeanFactoryPostProcessor.java', 31, 35,
     'The BFPP API restricts this hook to definitions; touching bean instances can cause premature creation and side effects.'),
    ('factory-method-contract', 'BeanFactoryPostProcessor.java', 65, 73,
     'postProcessBeanFactory receives ConfigurableListableBeanFactory for factory/definition changes. Read this intended metadata phase alongside early-creation caveats, not as proof no individual infrastructure bean exists.'),
    ('refresh-phase-order', 'AbstractApplicationContext.java', 607, 612,
     'The refresh method invokes factory post-processors before calling registration of bean post-processors. This is phase ordering, not a universal claim about every individual creation event.'),
    ('factory-processor-invocation', 'PostProcessorRegistrationDelegate.java', 357, 366,
     'The delegate dispatches postProcessBeanFactory for the selected factory post-processors.'),
    ('processor-early-creation-warning', 'PostProcessorRegistrationDelegate.java', 227, 244,
     'BPP discovery is followed by a checker warning about beans created during processor instantiation; such beans may miss the full chain. getBean instantiates a PriorityOrdered processor here.'),
    ('processor-registration', 'PostProcessorRegistrationDelegate.java', 371, 382,
     'The registration helper adds the selected BeanPostProcessor instances to the bean factory.'),
]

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
              'scope': 'Relevant 6.2.11 branches only. Runtime tests separately establish this lesson\'s selected ordinary target behavior. No claim that all processors create proxies, that no individual beans are created before all processor registration, that every bean uses the doCreateBean route, or that these excerpts show all lifecycle/annotation/proxy/destruction processing. No timing/performance result.'}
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
