#!/usr/bin/env python3
"""Fetch official Spring documentation, retaining actual responses and bounded claims."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from html.parser import HTMLParser
import datetime,hashlib,json,re,urllib.request
R=Path(__file__).resolve().parent;E=R.parent/'evidence';E.mkdir(exist_ok=True)
class Text(HTMLParser):
 def __init__(self):super().__init__();self.parts=[]
 def handle_data(self,s):self.parts.append(s)
urls=[('unit-testing','https://docs.spring.io/spring-framework/reference/testing/unit.html'),('bean-api','https://docs.spring.io/spring-framework/docs/6.2.11/javadoc-api/org/springframework/context/annotation/Bean.html')]
def fetch(item):
 name,url=item
 with urllib.request.urlopen(url,timeout=60) as response:data=response.read();code=response.status;final=response.url
 (E/f'java-doc-{name}.html').write_bytes(data);parser=Text();parser.feed(data.decode());text=re.sub(r'\s+',' ',' '.join(parser.parts)).strip();(E/f'java-doc-{name}.txt').write_text(text+'\n')
 return {'name':name,'requested_url':url,'final_url':final,'http_status':code,'html_sha256':hashlib.sha256(data).hexdigest(),'text_sha256':hashlib.sha256((text+'\n').encode()).hexdigest(),'checked_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'version_scope':'current unversioned reference' if name=='unit-testing' else 'version-pinned6.2.11API'}
with ThreadPoolExecutor(max_workers=2) as pool:results=list(pool.map(fetch,urls))
(E/'java-doc-official-documentation.json').write_text(json.dumps(results,indent=2)+'\n')
for r in results:
 text=(E/f"java-doc-{r['name']}.txt").read_text()
 print(r['name'],r['http_status'])
 for term in (['easy to unit test','without Spring','without the container','constructor','mock'] if r['name']=='unit-testing' else ['bean to be managed','bean definition']):
  p=text.lower().find(term.lower())
  if p>=0:print(term,':',text[max(0,p-100):p+230])
claims=[
 {'claim':'A POJO service can be constructed directly for an isolated JUnit test without starting a Spring container.','source':'unit-testing','excerpt':'objects instantiated by using the new operator, without Spring or any other container.'},
 {'claim':'A test double can replace an external collaborator for isolated testing.','source':'unit-testing','excerpt':'You can use mock objects (in conjunction with other valuable testing techniques) to test your code in isolation.'},
 {'claim':'Layering and component boundaries support unit testability.','source':'unit-testing','excerpt':'clean layering and componentization of your codebase facilitate easier unit testing.'},
 {'claim':'The separate @Bean configuration makes the same plain Java service a Spring-managed bean.','source':'bean-api','excerpt':'Indicates that a method produces a bean to be managed by the Spring container.'}
]
by={x['name']:x for x in results}
for c in claims:
 text=(E/f"java-doc-{c['source']}.txt").read_text();assert c['excerpt'] in text,c
 c['source_url']=by[c['source']]['final_url'];c['source_sha256']=by[c['source']]['html_sha256'];c['excerpt_words']=len(c['excerpt'].split());assert c['excerpt_words']<=25
(E/'java-doc-claims.json').write_text(json.dumps({'claims':claims,'scope_limit':'No dependency-injection benchmark is made. The isolated test runtime has no Spring JARs/ApplicationContext; assertions cover logic and interactions, not container wiring, lifecycle, AOP/proxy behavior or comprehensive application correctness. Separate managed-context test is explicitly separate evidence.'},indent=2)+'\n')
