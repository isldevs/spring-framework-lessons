#!/usr/bin/env python3
"""Fetch official Spring references and retain exact bounded claim excerpts."""
from pathlib import Path
import concurrent.futures,hashlib,json,urllib.request,urllib.error
from html.parser import HTMLParser
R=Path(__file__).resolve().parent;E=R.parent/'evidence';E.mkdir(exist_ok=True)
SOURCES=[
 ('primary-reference','https://docs.spring.io/spring-framework/reference/6.2/core/beans/annotation-config/autowired-primary.html',['preference','single-valued']),
 ('qualifier-reference','https://docs.spring.io/spring-framework/reference/6.2/core/beans/annotation-config/autowired-qualifiers.html',['narrow','type matches']),
 ('primary-api','https://docs.spring.io/spring-framework/docs/6.2.11/javadoc-api/org/springframework/context/annotation/Primary.html',['preference','single-valued']),
 ('qualifier-api','https://docs.spring.io/spring-framework/docs/6.2.11/javadoc-api/org/springframework/beans/factory/annotation/Qualifier.html',['candidate beans','parameter as a qualifier'])]
class Text(HTMLParser):
 def __init__(self):super().__init__();self.skip=0;self.parts=[]
 def handle_starttag(self,t,a):
  if t in ['script','style']:self.skip+=1
 def handle_endtag(self,t):
  if t in ['script','style']:self.skip=max(0,self.skip-1)
 def handle_data(self,x):
  if not self.skip:self.parts.append(x)
def fetch(source):
 slug,url,terms=source
 attempts=[]
 try:
  with urllib.request.urlopen(url,timeout=45) as response:raw=response.read();status=response.status;final=response.url
  attempts.append({'url':url,'http_status':status})
 except urllib.error.HTTPError as error:
  attempts.append({'url':url,'http_status':error.code})
  if '/reference/6.2/' not in url:raise
  fallback=url.replace('/reference/6.2/','/reference/')
  with urllib.request.urlopen(fallback,timeout=45) as response:raw=response.read();status=response.status;final=response.url
  attempts.append({'url':fallback,'http_status':status})
 assert status==200
 parser=Text();parser.feed(raw.decode('utf-8'));text=' '.join(' '.join(parser.parts).split())
 html=E/f'java-doc-{slug}.html';txt=E/f'java-doc-{slug}.txt';html.write_bytes(raw);txt.write_text(text+'\n')
 claims=[]
 for needle in terms:
  pos=text.lower().find(needle.lower());assert pos>=0,(slug,needle)
  start=max(0,pos-100);end=min(len(text),pos+400);claims.append({'needle':needle,'start':start,'end':end,'exact_excerpt':text[start:end]})
 return {'slug':slug,'url':url,'final_url':final,'http_status':status,'attempts':attempts,'version_scope':'Exact6.2.11 API' if '/6.2.11/' in final else 'Unversioned official current reference; not claimed as version-pinned6.2', 'html_file':html.name,'html_sha256':hashlib.sha256(raw).hexdigest(),'text_file':txt.name,'text_sha256':hashlib.sha256(txt.read_bytes()).hexdigest(),'claims':claims}
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:records=list(pool.map(fetch,SOURCES))
(E/'java-doc-official-documentation.json').write_text(json.dumps(records,indent=2)+'\n')
print(json.dumps([{'slug':x['slug'],'status':x['http_status'],'claims':len(x['claims'])} for x in records],indent=2))
