#!/usr/bin/env python3
"""Retain exact 6.2.11 source bytes after fresh Maven checksum validation."""
from datetime import datetime, timezone
from pathlib import Path
import hashlib
import io
import json
import urllib.request
import zipfile

ROOT = Path(__file__).resolve().parent
VERSION = '6.2.11'
CACHED_BEANS = ROOT.parents[2] / 'day-01/source/java/framework-source/spring-beans-6.2.11-sources.jar'
ARTIFACTS = [
    ('spring-beans', CACHED_BEANS, [
        'org/springframework/beans/factory/support/AbstractAutowireCapableBeanFactory.java',
        'org/springframework/beans/factory/config/BeanPostProcessor.java',
        'org/springframework/beans/factory/config/BeanFactoryPostProcessor.java',
    ]),
    ('spring-context', ROOT / 'java-framework-source-spring-context-6.2.11-sources.jar', [
        'org/springframework/context/support/PostProcessorRegistrationDelegate.java',
        'org/springframework/context/support/AbstractApplicationContext.java',
    ]),
]

def get(url):
    with urllib.request.urlopen(url, timeout=60) as response:
        return response.read(), response.status, response.url

def run():
    records = []
    for artifact, cache, entries in ARTIFACTS:
        url = f'https://repo.maven.apache.org/maven2/org/springframework/{artifact}/{VERSION}/{artifact}-{VERSION}-sources.jar'
        mode = 'cached pinned artifact bytes; freshly verified published checksum'
        if cache.is_file():
            data = cache.read_bytes()
            artifact_status = None
        else:
            data, artifact_status, _ = get(url)
            cache = ROOT / f'java-framework-source-{artifact}-{VERSION}-sources.jar'
            cache.write_bytes(data)
            mode = 'fresh artifact download; freshly verified published checksum'
        origin_cache = str(cache)
        retained_jar = ROOT / f'java-framework-source-{artifact}-{VERSION}-sources.jar'
        if cache != retained_jar:
            retained_jar.write_bytes(data)
        checksum_bytes, checksum_status, checksum_final = get(url + '.sha1')
        published = checksum_bytes.decode().strip().split()[0].lower()
        assert hashlib.sha1(data).hexdigest() == published, artifact
        checksum_path = ROOT / f'java-framework-source-{artifact}-{VERSION}-sources.jar.sha1'
        checksum_path.write_bytes(checksum_bytes)
        source_records = []
        with zipfile.ZipFile(io.BytesIO(data)) as jar:
            for entry in entries:
                source = jar.read(entry)
                target = ROOT / ('java-framework-source-' + Path(entry).name)
                target.write_bytes(source)
                source_records.append({'jar_entry': entry, 'local_file': target.name,
                                       'sha256': hashlib.sha256(source).hexdigest(), 'bytes': len(source)})
        # Spring's source JARs have source headers but omit bundled notices. Retain
        # those from the exact same release's official binary JAR after validation.
        binary_url = url.replace('-sources.jar', '.jar')
        binary_cache = ROOT.parents[2] / f'day-01/source/java/lib/{artifact}-{VERSION}.jar'
        binary = binary_cache.read_bytes() if binary_cache.is_file() else get(binary_url)[0]
        binary_checksum, binary_checksum_status, _ = get(binary_url + '.sha1')
        binary_published = binary_checksum.decode().strip().split()[0].lower()
        assert hashlib.sha1(binary).hexdigest() == binary_published
        licenses = []
        with zipfile.ZipFile(io.BytesIO(binary)) as jar:
            for entry in ('META-INF/license.txt', 'META-INF/notice.txt'):
                license_data = jar.read(entry)
                target = ROOT / f'java-framework-source-{artifact}-{Path(entry).name}'
                target.write_bytes(license_data)
                licenses.append({'jar_entry': entry, 'local_file': target.name,
                                 'sha256': hashlib.sha256(license_data).hexdigest(), 'bytes': len(license_data)})
        records.append({'artifact': artifact, 'version': VERSION, 'url': url,
                        'artifact_http_status_this_run': artifact_status, 'retrieval_mode': mode,
                        'origin_cache_or_download_file': origin_cache, 'jar_file': retained_jar.name,
                        'jar_sha256': hashlib.sha256(data).hexdigest(), 'jar_bytes': len(data),
                        'published_sha1': published, 'published_sha1_verified': True,
                        'published_checksum_url': url + '.sha1', 'published_checksum_final_url': checksum_final,
                        'published_checksum_http_status': checksum_status, 'checksum_file': checksum_path.name,
                        'checked_utc': datetime.now(timezone.utc).isoformat(),
                        'license': 'Apache-2.0; original source headers retained; license and notices retained from matching binary release',
                        'sources': source_records,
                        'license_provenance': {'binary_url': binary_url, 'binary_sha256': hashlib.sha256(binary).hexdigest(),
                                               'published_sha1': binary_published, 'published_sha1_verified': True,
                                               'published_checksum_http_status': binary_checksum_status, 'files': licenses}})
    (ROOT / 'java-framework-source-provenance.json').write_text(json.dumps({'version': VERSION, 'artifacts': records}, indent=2) + '\n')
    print(json.dumps({'pinned_version': VERSION, 'artifacts': len(records), 'all_published_sha1_verified': True,
                      'source_files': sum(1 for r in records for s in r['sources'] if s['local_file'].endswith('.java'))}, indent=2))

if __name__ == '__main__':
    run()
