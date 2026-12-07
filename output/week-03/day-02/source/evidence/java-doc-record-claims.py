#!/usr/bin/env python3
"""Validate short official claim excerpts against this lesson's retained fetches."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

ROOT = Path(__file__).resolve().parent
CLAIMS = [
    ('bean-instances', 'BeanPostProcessor customizes bean instances.', 'bpp',
     'Factory hook that allows for custom modification of new bean instances'),
    ('before-initialization', 'The before callback precedes InitializingBean/custom init-method callbacks in the illustrated ordinary path.', 'bpp',
     "before any bean initialization callbacks (like InitializingBean's afterPropertiesSet or a custom init-method)."),
    ('after-initialization', 'The after callback follows those initialization callbacks in the illustrated ordinary path.', 'bpp',
     "after any bean initialization callbacks (like InitializingBean's afterPropertiesSet or a custom init-method)."),
    ('original-or-wrapper', 'A processor may return a wrapper; returning the original is also supported. A processor does not necessarily create a proxy.', 'bpp',
     'The returned bean instance may be a wrapper around the original. The default implementation returns the given bean as-is.'),
    ('static-factory', 'The documented @Bean registration pattern is static and ideally dependency-free, as in this example.', 'extension-points',
     'when registering a BeanPostProcessor via an @Bean factory method, declare the method as static and ideally with no dependencies.'),
    ('early-processor', 'Processors need early instantiation in order to process other beans.', 'extension-points',
     'a BeanPostProcessor needs to be instantiated early in order to apply to the initialization of other beans in the context'),
    ('factory-metadata', 'BeanFactoryPostProcessor works on bean definitions; instance interaction belongs in BeanPostProcessor.', 'bfpp',
     'A BeanFactoryPostProcessor may interact with and modify bean definitions, but never bean instances.'),
    ('advanced-boundary', 'The after callback also covers an advanced pre-instantiation short-circuit path; this lesson does not model the complete proxy lifecycle.', 'bpp',
     'This callback will also be invoked after a short-circuiting triggered by a InstantiationAwareBeanPostProcessor.postProcessBeforeInstantiation(java.lang.Class<?>, java.lang.String) method,'),
]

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
              'scope': 'Eight bounded documentation claims, validated against fresh retained official fetches. The APIs are pinned to 6.2.11; the user-supplied core/beans entry and extension reference are current unversioned documentation. The ordinary demonstrated target path is not every possible instantiation, proxy, Aware, annotation, circular-reference or destruction path. No performance claim.'}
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
