#!/usr/bin/env python3
"""Validate short official claim excerpts against this lesson's retained fetches."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

ROOT = Path(__file__).resolve().parent
CLAIMS = [('default-eager-singletons', 'ApplicationContext eagerly pre-instantiates ordinary non-lazy singleton beans by default; this selected target is non-lazy.', 'lazy-reference', 'eagerly create and configure all singleton beans as part of the initialization process.'), ('lazy-later-request', 'A lazy bean can defer creation until requested; the lesson avoids eager dependents that would force its initialization.', 'lazy-reference', 'when it is first requested, rather than at startup.'), ('properties-before-initialization', 'InitializingBean.afterPropertiesSet is called after the containing BeanFactory sets bean properties.', 'initializing-bean-api', 'after it has set all bean properties'), ('misconfiguration-can-throw', 'The callback contract permits throwing an exception for misconfiguration or other initialization failure.', 'initializing-bean-api', 'in the event of misconfiguration'), ('validation-is-local-init-work', 'Small configuration validation is a suitable initialization example; this does not perform network or cross-bean startup work.', 'lifecycle-reference', 'only meant for validating the configuration state'), ('bean-creation-wrapper', 'BeanCreationException identifies failure while a factory creates a bean; actual tests inspect the root cause.', 'bean-creation-exception-api', 'error when attempting to create a bean from a bean definition.'), ('refresh-failure-cleanup', 'A failing startup refresh should destroy already-created singletons to avoid dangling resources.', 'context-refresh-api', 'it should destroy already created singletons if it fails'), ('refresh-failure-contract', 'refresh documents a BeansException when its bean factory cannot initialize.', 'context-refresh-api', 'if the bean factory could not be initialized')]

def run():
    docs = {record['name']: record for record in json.loads((ROOT / 'java-doc-official-documentation.json').read_text())}
    claims = []
    for ident, claim, source, excerpt in CLAIMS:
        doc = docs[source]
        html = (ROOT / doc['html_file']).read_bytes()
        plain = (ROOT / doc['text_file']).read_bytes()
        assert hashlib.sha256(html).hexdigest() == doc['html_sha256']
        assert hashlib.sha256(plain).hexdigest() == doc['text_sha256']
        assert excerpt in plain.decode(), ident
        words = len(excerpt.split())
        assert words <= 25, (ident, words)
        claims.append({'id': ident, 'claim': claim, 'source': source, 'excerpt': excerpt,
                       'source_url': doc['final_url'], 'source_html_sha256': doc['html_sha256'],
                       'source_text_sha256': doc['text_sha256'], 'version_scope': doc['version_scope'], 'excerpt_words': words})
    result = {'claims': claims,
              'scope': 'Eight bounded claims validated against six fresh official Spring pages. API/source is pinned6.2.11; current unversioned references are identified separately. Eager-refresh failure and later lazy lookup failure are separate paths. Runtime tests separately establish the observed context activity and cause; no every-runtime-error global shutdown or uptime guarantee is implied.'}
    (ROOT / 'java-doc-claims.json').write_text(json.dumps(result, indent=2) + '\n')
    verification = {'checked_utc': datetime.now(timezone.utc).isoformat(), 'official_pages': len(docs),
                    'claims': len(claims), 'maximum_excerpt_words': max(c['excerpt_words'] for c in claims),
                    'all_excerpts_match': True, 'all_html_and_text_hashes_match': True,
                    'all_retrieval_http_status_200': all(d['http_status'] == 200 for d in docs.values()),
                    'claim_file_sha256': hashlib.sha256((ROOT / 'java-doc-claims.json').read_bytes()).hexdigest()}
    (ROOT / 'java-doc-verification.json').write_text(json.dumps(verification, indent=2) + '\n')
    print(json.dumps(verification, indent=2))

if __name__ == '__main__':
    run()
