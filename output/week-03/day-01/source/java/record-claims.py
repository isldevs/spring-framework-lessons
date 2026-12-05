#!/usr/bin/env python3
"""Validate bounded official claims and exact source line excerpts against saved bytes."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,shutil,zipfile
R=Path(__file__).resolve().parent;E=R.parent/'evidence';F=R/'framework-source'
docs={x['name']:x for x in json.loads((E/'java-doc-official-documentation.json').read_text())}
claims=[
 {'claim':'The illustrated initialization callback is invoked after property population.','source':'initializing-bean','excerpt':'Invoked by the containing BeanFactory after it has set all bean properties'},
 {'claim':'The before-initialization callback runs before InitializingBean/custom init-method callbacks.','source':'bpp','excerpt':"before any bean initialization callbacks (like InitializingBean's afterPropertiesSet or a custom init-method)."},
 {'claim':'The after-initialization callback runs after those initialization callbacks.','source':'bpp','excerpt':"after any bean initialization callbacks (like InitializingBean's afterPropertiesSet or a custom init-method)."},
 {'claim':'The before-initialization processor receives the property-populated target.','source':'bpp','excerpt':'The bean will already be populated with property values.'},
 {'claim':'A post-processor may return the original or a wrapper; wrapping is not universal.','source':'bpp','excerpt':'The returned bean instance may be a wrapper around the original. The default implementation returns the given bean as-is.'},
 {'claim':'Constructor-based DI supplies arguments through constructor invocation, not only later property population.','source':'constructor-di','excerpt':'Constructor-based DI is accomplished by the container invoking a constructor with a number of arguments, each representing a dependency.'},
 {'claim':'Setter-based DI is a separate injection mechanism.','source':'constructor-di','excerpt':'Setter-based DI is accomplished by the container calling setter methods on your beans'},
 {'claim':'Lazy beans need not initialize at context refresh.','source':'lazy-api','excerpt':'not be initialized until referenced by another bean or explicitly retrieved from the enclosing BeanFactory'}
]
for c in claims:
 text=(E/f"java-doc-{c['source']}.txt").read_text();assert c['excerpt'] in text,c
 assert len(c['excerpt'].split())<=25,c
 c.update({'source_url':docs[c['source']]['final_url'],'source_html_sha256':docs[c['source']]['html_sha256'],'version_scope':docs[c['source']]['version_scope'],'excerpt_words':len(c['excerpt'].split())})
(E/'java-doc-claims.json').write_text(json.dumps({'claims':claims,'scope':'The illustrated callback is InitializingBean.afterPropertiesSet, not @PostConstruct. This target uses setter-injected Repository and constructor-supplied Trace instrumentation. The trace is filtered to the target, not a complete log of all Spring internals.'},indent=2)+'\n')
specs=[
 ('creation','AbstractAutowireCapableBeanFactory.java',562,573,'The target is instantiated through createBeanInstance before the later population/initialization block.'),
 ('population-before-initialization','AbstractAutowireCapableBeanFactory.java',602,608,'doCreateBean invokes populateBean before initializeBean.'),
 ('autowired-population-phase','AbstractAutowireCapableBeanFactory.java',1455,1466,'populateBean invokes InstantiationAwareBeanPostProcessor.postProcessProperties.'),
 ('autowired-injector','AutowiredAnnotationBeanPostProcessor.java',505,517,'AutowiredAnnotationBeanPostProcessor injects annotated fields/methods in its property-processing callback.'),
 ('initialization-phases','AbstractAutowireCapableBeanFactory.java',1812,1833,'For this target, the before-initialization chain precedes invokeInitMethods and the after-initialization chain follows it. Aware callbacks are also visible but not implemented by this target.'),
 ('initializing-bean-callback','AbstractAutowireCapableBeanFactory.java',1865,1875,'invokeInitMethods invokes InitializingBean.afterPropertiesSet when applicable.'),
 ('before-chain-result','AbstractAutowireCapableBeanFactory.java',424,436,'The before chain feeds each returned nonnull object into the next processor.'),
 ('after-chain-result','AbstractAutowireCapableBeanFactory.java',440,452,'The after chain may return the original object or a replacement; this observer returns the original.'),
 ('lazy-preinstantiation','DefaultListableBeanFactory.java',1185,1193,'The shown mainline singleton pre-instantiation branch skips lazy-init definitions. The separate runtime test confirms this target defers until lookup.'),
 ('constructor-arguments','ConstructorResolver.java',231,243,'The constructor-resolution path builds the argument array before instantiation.'),
 ('constructor-instantiation','ConstructorResolver.java',302,313,'The chosen constructor is invoked with the resolved argument array.')
]
snippets=[]
for name,file,start,end,claim in specs:
 p=F/file;lines=p.read_text().splitlines();part=lines[start-1:end]
 assert part and end<=len(lines)
 snippets.append({'id':name,'source_file':str(p.relative_to(R)),'source_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'version':'6.2.11','line_start':start,'line_end':end,'claim':claim,'lines':[{'number':start+i,'text':line} for i,line in enumerate(part)]})
(E/'java-framework-source-claims.json').write_text(json.dumps({'version':'6.2.11','license':'Apache2.0, headers and notices retained','snippets':snippets,'scope':'Relevant branches only; actual tests establish the selected target behavior. No universal complete lifecycle, all-callback ordering, all-scope eagerness, proxy creation or timing benchmark claim.'},indent=2)+'\n')
license_sources=[]
for path in [Path('/usr/share/doc/openjdk-21-jre-headless/copyright'),Path('/usr/lib/jvm/java-21-openjdk-amd64/legal/java.base/ASSEMBLY_EXCEPTION')]:
 if path.exists():
  name='OpenJDK21-Debian-copyright.txt' if path.name=='copyright' else 'OpenJDK21-ASSEMBLY_EXCEPTION.txt'
  target=R/'licenses'/name;shutil.copy2(path,target);license_sources.append({'source_path':str(path),'copy':str(target.relative_to(R)),'sha256':hashlib.sha256(target.read_bytes()).hexdigest()})
licenses=[{'file':str(p.relative_to(R)),'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size} for p in sorted((R/'licenses').glob('*')) if p.is_file()]
(E/'java-license-record.json').write_text(json.dumps({'checked_utc':datetime.now(timezone.utc).isoformat(),'licenses':licenses,'actual_runtime_notice_sources':license_sources,'summary':'Spring/MicrometerApache2.0;JUnit/ECJEPL2.0 plus bundled notices;OpenJDKGPLv2withClasspath/Assemblyexceptions. Exact text retained.'},indent=2)+'\n')
with zipfile.ZipFile(R/'lib/junit-platform-console-standalone-1.12.2.jar') as z:
 manifest=z.read('META-INF/MANIFEST.MF').decode();(E/'java-junit-standalone-manifest.txt').write_text(manifest)
 assert '5.12.2' in manifest
print('Official bounded claims',len(claims),'exact source excerpts',len(snippets),'license records',len(licenses))
