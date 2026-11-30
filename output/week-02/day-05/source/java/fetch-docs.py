#!/usr/bin/env python3
"""Fetch current official pinned Spring claims and retain exact evidence."""
from pathlib import Path
from html.parser import HTMLParser
from datetime import datetime, timezone
import urllib.request
import hashlib
import json
import concurrent.futures

R = Path(__file__).resolve().parent
E = R.parent / 'evidence'

class Text(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts=[]
        self.skip=0
    def handle_starttag(self,t,a):
        if t in ['script','style']:self.skip+=1
    def handle_endtag(self,t):
        if t in ['script','style']:self.skip=max(0,self.skip-1)
    def handle_data(self,s):
        if not self.skip:self.parts.append(s)

SOURCES = [
 ('autowired-api','https://docs.spring.io/spring-framework/docs/6.2.11/javadoc-api/org/springframework/beans/factory/annotation/Autowired.html',[
  ('field-timing','Fields are injected right after construction of a bean'),
  ('field-visibility','Such a config field does not have to be public'),
  ('single-constructor','If a class only declares a single constructor to begin with')]),
 ('dependency-reference','https://docs.spring.io/spring-framework/reference/6.2/core/beans/dependencies/factory-collaborators.html',[
  ('constructor-arguments','constructor arguments'),
  ('recommended-constructor','The Spring team generally advocates constructor injection'),
  ('required-dependencies','required dependencies')]),
 ('autowired-reference','https://docs.spring.io/spring-framework/reference/6.2/core/beans/annotation-config/autowired.html',[
  ('fields','fields'), ('single-constructor','only declares a single constructor')]),
]

def fetch(item):
 slug,url,claims=item
 with urllib.request.urlopen(url,timeout=45) as response:
  raw=response.read();status=response.status;final=response.url
 parser=Text();parser.feed(raw.decode('utf-8'));text=' '.join(' '.join(parser.parts).split())
 (E/f'java-doc-{slug}.html').write_bytes(raw)
 (E/f'java-doc-{slug}.txt').write_text(text+'\n')
 found=[]
 for claim,needle in claims:
  at=text.find(needle)
  assert at>=0,(slug,needle)
  excerpt=text[max(0,at-90):min(len(text),at+len(needle)+380)]
  found.append({'claim':claim,'needle':needle,'offset':at,'exact_excerpt':excerpt})
 return {'slug':slug,'requested_url':url,'final_url':final,'http_status':status,'retrieved_utc':datetime.now(timezone.utc).isoformat(),'response_sha256':hashlib.sha256(raw).hexdigest(),'text_sha256':hashlib.sha256((text+'\n').encode()).hexdigest(),'claims':found}

with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
 results=list(pool.map(fetch,SOURCES))
(E/'java-doc-official-documentation.json').write_text(json.dumps(results,indent=2)+'\n')
for item in results:
 print(item['slug'],item['http_status'])
 for c in item['claims']:print(c['claim'],c['exact_excerpt'])
