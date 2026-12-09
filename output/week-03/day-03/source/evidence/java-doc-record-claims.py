#!/usr/bin/env python3
"""Validate short official claim excerpts against this lesson's retained fetches."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

ROOT = Path(__file__).resolve().parent
CLAIMS = [('jakarta-namespace', 'Use jakarta.annotation.PostConstruct for this modern Spring example; include the matching annotation API on the classpath.', 'postconstruct-reference', 'As of Jakarta EE 9, the package lives in jakarta.annotation now.'), ('processor-registration', 'The documented standard support uses registered CommonAnnotationBeanPostProcessor; this AnnotationConfigApplicationContext provides annotation infrastructure with Jakarta API present.', 'postconstruct-reference', 'Provided that the CommonAnnotationBeanPostProcessor is registered within the Spring ApplicationContext'), ('after-dependency-injection', 'The annotation callback follows dependency injection for this bean; it is not a global all-beans-ready event.', 'jakarta-postconstruct-api', 'The PostConstruct annotation is used on a method that needs to be executed after dependency injection is done'), ('before-service', 'The callback performs initialization before this class is put into service.', 'jakarta-postconstruct-api', 'This method must be invoked before the class is put into service.'), ('configuration-validation', 'A small injected-configuration validation is an appropriate initialization example; avoid starting cross-bean work here.', 'lifecycle-reference', 'Such individual initialization methods are only meant for validating the configuration state'), ('callback-order', 'When distinct initialization mechanisms coexist, PostConstruct precedes InitializingBean.afterPropertiesSet and a custom init method; this demo uses the annotation.', 'lifecycle-reference', 'Methods annotated with @PostConstruct afterPropertiesSet() as defined by the InitializingBean callback interface A custom configured init() method'), ('transactional-proxy-boundary', 'Do not assume proxy-based transactional advice is active in PostConstruct; the example does not assert transaction behavior.', 'transaction-reference', 'you should not rely on this feature in your initialization code'), ('inherited-annotation-processing', 'CommonAnnotationBeanPostProcessor inherits the initialization annotation mechanism from InitDestroyAnnotationBeanPostProcessor.', 'common-annotation-api', 'through inheriting from InitDestroyAnnotationBeanPostProcessor with pre-configured annotation types.')]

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
              'scope': 'Eight bounded claims validated against six fresh official pages. Spring API is pinned6.2.11 and Jakarta API2.1; current unversioned Spring references are identified separately. The normal setter-injected managed target path is not global application readiness or a proxy/transaction guarantee. Exact framework source and independent runtime tests establish separate evidence.'}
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
