#!/usr/bin/env python3
"""Retain actual official documentation and exact Spring6.2.11 source evidence."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from html.parser import HTMLParser
from datetime import datetime,timezone
import hashlib,json,re,urllib.request,zipfile
R=Path(__file__).resolve().parent;E=R.parent/'evidence';F=R/'framework-source';F.mkdir(exist_ok=True)
class Text(HTMLParser):
 def __init__(self):super().__init__();self.parts=[]
 def handle_data(self,s):self.parts.append(s)
urls=[
 ('beans-overview','https://docs.spring.io/spring-framework/reference/core/beans.html','official current reference; unversioned'),
 ('lifecycle','https://docs.spring.io/spring-framework/reference/core/beans/factory-nature.html','official current reference; unversioned'),
 ('bpp','https://docs.spring.io/spring-framework/docs/6.2.11/javadoc-api/org/springframework/beans/factory/config/BeanPostProcessor.html','version-pinned6.2.11API'),
 ('initializing-bean','https://docs.spring.io/spring-framework/docs/6.2.11/javadoc-api/org/springframework/beans/factory/InitializingBean.html','version-pinned6.2.11API'),
 ('constructor-di','https://docs.spring.io/spring-framework/reference/core/beans/dependencies/factory-collaborators.html','official current reference; unversioned'),
 ('lazy-api','https://docs.spring.io/spring-framework/docs/6.2.11/javadoc-api/org/springframework/context/annotation/Lazy.html','version-pinned6.2.11API')]
def fetch(item):
 name,url,scope=item
 with urllib.request.urlopen(url,timeout=60) as res:data=res.read();status=res.status;final=res.url
 (E/f'java-doc-{name}.html').write_bytes(data);p=Text();p.feed(data.decode());plain=re.sub(r'\s+',' ',' '.join(p.parts)).strip();(E/f'java-doc-{name}.txt').write_text(plain+'\n')
 return {'name':name,'requested_url':url,'final_url':final,'http_status':status,'checked_utc':datetime.now(timezone.utc).isoformat(),'html_sha256':hashlib.sha256(data).hexdigest(),'text_sha256':hashlib.sha256((plain+'\n').encode()).hexdigest(),'version_scope':scope}
with ThreadPoolExecutor(max_workers=6) as pool:records=list(pool.map(fetch,urls))
(E/'java-doc-official-documentation.json').write_text(json.dumps(records,indent=2)+'\n')
for r in records:
 plain=(E/f"java-doc-{r['name']}.txt").read_text()
 print(r['name'],r['http_status'])
 terms={'beans-overview':['ApplicationContext'],'lifecycle':['initialization callbacks','afterPropertiesSet','BeanPostProcessor'],'bpp':['already be populated','wrapped','initialization callbacks'],'initializing-bean':['all bean properties','afterPropertiesSet'],'constructor-di':['Constructor-based','Setter-based'],'lazy-api':['first requested','singleton']}.get(r['name'],[])
 for term in terms:
  i=plain.lower().find(term.lower())
  if i>=0:print(term,':',plain[max(0,i-80):i+230])
# Source is fetched from the same exact Maven artifact version as the actual runtime.
url='https://repo.maven.apache.org/maven2/org/springframework/spring-beans/6.2.11/spring-beans-6.2.11-sources.jar'
with urllib.request.urlopen(url,timeout=60) as res:data=res.read();status=res.status
with urllib.request.urlopen(url+'.sha1',timeout=30) as res:published=res.read().decode().split()[0]
assert hashlib.sha1(data).hexdigest()==published
jar=F/'spring-beans-6.2.11-sources.jar';jar.write_bytes(data)
paths=['org/springframework/beans/factory/support/AbstractAutowireCapableBeanFactory.java','org/springframework/beans/factory/support/DefaultListableBeanFactory.java','org/springframework/beans/factory/support/ConstructorResolver.java','org/springframework/beans/factory/annotation/AutowiredAnnotationBeanPostProcessor.java']
source_records=[]
with zipfile.ZipFile(jar) as z:
 for item in paths:
  body=z.read(item);out=F/Path(item).name;out.write_bytes(body)
  source_records.append({'jar_entry':item,'local_file':str(out.relative_to(R)),'sha256':hashlib.sha256(body).hexdigest(),'bytes':len(body)})
record={'version':'6.2.11','url':url,'http_status':status,'jar_sha256':hashlib.sha256(data).hexdigest(),'published_sha1':published,'published_sha1_verified':True,'checked_utc':datetime.now(timezone.utc).isoformat(),'license':'Apache2.0; original source headers and Spring notices retained','sources':source_records}
(E/'java-framework-source-provenance.json').write_text(json.dumps(record,indent=2)+'\n')
print('Exact6.2.11sourceJARpublishedchecksum verified',len(source_records),'extracted sources')
