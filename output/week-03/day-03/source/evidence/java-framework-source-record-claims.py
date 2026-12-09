#!/usr/bin/env python3
"""Record exact line-numbered implementation evidence from validated 6.2.11 sources."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import zipfile

ROOT = Path(__file__).resolve().parent
SPECS = [('constructor-before-population', 'AbstractAutowireCapableBeanFactory.java', 561, 574, 'The selected doCreateBean path obtains an instance from createBeanInstance before later target population and initialization; constructor injection would occur during construction.'), ('population-before-annotation-initialization', 'AbstractAutowireCapableBeanFactory.java', 603, 608, 'populateBean precedes initializeBean on the selected normal creation path.'), ('before-initialization-chain', 'AbstractAutowireCapableBeanFactory.java', 424, 436, 'The before-initialization processor chain dispatches each processor on the current object; the annotation processor participates in this chain.'), ('remaining-initialization-phases', 'AbstractAutowireCapableBeanFactory.java', 1813, 1833, 'After the before chain including PostConstruct, initializeBean invokes other configured init methods and after-initialization processing. The annotation callback is not the end of all post-processing.'), ('other-init-methods', 'AbstractAutowireCapableBeanFactory.java', 1865, 1885, 'InitializingBean.afterPropertiesSet and custom init methods are separate mechanisms considered after the before-initialization chain.'), ('common-processor-inheritance', 'CommonAnnotationBeanPostProcessor.java', 145, 146, 'CommonAnnotationBeanPostProcessor inherits InitDestroyAnnotationBeanPostProcessor and implements additional annotation-aware interfaces.'), ('jakarta-and-legacy-registration', 'CommonAnnotationBeanPostProcessor.java', 204, 217, 'The constructor registers jakarta.annotation.PostConstruct as an init annotation and also tolerates legacy javax.annotation in6.2.11. This example deliberately uses Jakarta, not a claim legacy support is absent.'), ('annotation-callback-invocation-and-cause', 'InitDestroyAnnotationBeanPostProcessor.java', 215, 228, 'postProcessBeforeInitialization obtains lifecycle metadata and invokes init methods; InvocationTargetException becomes BeanCreationException retaining the target exception.'), ('annotation-method-discovery', 'InitDestroyAnnotationBeanPostProcessor.java', 283, 303, 'Lifecycle metadata inspects locally declared methods for configured initialization annotation types.'), ('callback-loop', 'InitDestroyAnnotationBeanPostProcessor.java', 392, 403, 'The lifecycle metadata loop invokes each checked initialization method on the target.'), ('zero-argument-method-and-direct-reflection', 'InitDestroyAnnotationBeanPostProcessor.java', 434, 458, 'A lifecycle method requires no arguments in this Spring path and is reflectively invoked on the target. This supports the raw-target path, not assumed transactional advice.'), ('standard-annotation-processor-registration', 'AnnotationConfigUtils.java', 161, 177, 'Default annotation configuration registers AutowiredAnnotationBeanPostProcessor, then CommonAnnotationBeanPostProcessor when Jakarta or legacy annotation support is present and no definition already exists.')]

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
              'scope': "Relevant6.2.11 normal annotation initialization path only. Runtime tests separately establish this lesson's selected setter-injected target behavior. Constructor injection would take place during construction. No global all-beans-ready, proxy-advice, universal eager-creation or every-lifecycle-step claim. The validated flag belongs to the demo, not Spring internals. No timing/performance result."}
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
