#!/usr/bin/env python3
"""Fresh official documentation snapshots for this @PostConstruct lesson."""
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path
import hashlib
import json
import re
import urllib.request

ROOT = Path(__file__).resolve().parent
PAGES = [
    ('beans-overview', 'https://docs.spring.io/spring-framework/reference/core/beans.html', 'official current reference; unversioned'),
    ('postconstruct-reference', 'https://docs.spring.io/spring-framework/reference/core/beans/annotation-config/postconstruct-and-predestroy-annotations.html', 'official current reference; unversioned'),
    ('common-annotation-api', 'https://docs.spring.io/spring-framework/docs/6.2.11/javadoc-api/org/springframework/context/annotation/CommonAnnotationBeanPostProcessor.html', 'version-pinned 6.2.11 API'),
    ('lifecycle-reference', 'https://docs.spring.io/spring-framework/reference/core/beans/factory-nature.html', 'official current reference; unversioned'),
    ('transaction-reference', 'https://docs.spring.io/spring-framework/reference/data-access/transaction/declarative/annotations.html', 'official current reference; unversioned'),
    ('jakarta-postconstruct-api', 'https://jakarta.ee/specifications/annotations/2.1/apidocs/jakarta.annotation/jakarta/annotation/PostConstruct.html', 'version-pinned Jakarta Annotations2.1 API'),
]

class Text(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts = []
        self.skip = 0
    def handle_starttag(self, tag, attrs):
        if tag in ('script', 'style'):
            self.skip += 1
    def handle_endtag(self, tag):
        if tag in ('script', 'style') and self.skip:
            self.skip -= 1
    def handle_data(self, data):
        if not self.skip:
            self.parts.append(data)

def fetch(page):
    name, url, scope = page
    request = urllib.request.Request(url, headers={'User-Agent': 'iSLDevs-lesson-source-verification/1.0'})
    with urllib.request.urlopen(request, timeout=60) as response:
        data, status, final_url = response.read(), response.status, response.url
        headers = {key: response.headers[key] for key in ('Content-Type', 'ETag', 'Last-Modified') if key in response.headers}
    assert status == 200
    parser = Text()
    parser.feed(data.decode('utf-8'))
    plain = re.sub(r'\s+', ' ', ' '.join(parser.parts)).strip() + '\n'
    html_path = ROOT / f'java-doc-{name}.html'
    text_path = ROOT / f'java-doc-{name}.txt'
    html_path.write_bytes(data)
    text_path.write_text(plain)
    return {'name': name, 'requested_url': url, 'final_url': final_url, 'http_status': status,
            'checked_utc': datetime.now(timezone.utc).isoformat(), 'response_headers': headers,
            'html_file': html_path.name, 'text_file': text_path.name,
            'html_sha256': hashlib.sha256(data).hexdigest(),
            'text_sha256': hashlib.sha256(plain.encode()).hexdigest(), 'version_scope': scope}

if __name__ == '__main__':
    with ThreadPoolExecutor(max_workers=4) as pool:
        records = list(pool.map(fetch, PAGES))
    (ROOT / 'java-doc-official-documentation.json').write_text(json.dumps(records, indent=2) + '\n')
    print(json.dumps({'pages_freshly_fetched': len(records), 'all_http_200': all(r['http_status'] == 200 for r in records)}, indent=2))
