# Reproduce the BeanPostProcessor example

This project creates a real Spring application context and exposes a compatible replacement for one target bean. It distinguishes the original instance, initialization callbacks, the after-initialization replacement and the instance returned to the caller.

From this directory:

```sh
python check-published-checksums.py
bash run.sh
python record-provenance.py
```

`verify.py` checks every pinned dependency SHA-256, freshly compiles application and test sources, runs three JUnit tests and executes `PostProcessorDemo`. Commands, exit codes, stdout, stderr, XML reports, current Java source hashes and a machine-readable result are saved under `../evidence/java-*`. The captured run has **3 tests successful, 0 failed, 0 skipped**; both compilations, JUnit and the standalone application exited 0 with empty stderr.

The actual toolchain is OpenJDK **21.0.13 runtime**, ECJ **3.40.0** compiling a **Java 17 target**, Spring/spring-test **6.2.11**, JUnit Jupiter **5.12.2** / platform **1.12.2**, and Micrometer **1.15.4**. This is not a claim to use javac, a full JDK, Maven or Spring Boot. Eleven exact JARs and their licenses/notices are retained. `fetch-dependencies.py` can download the same pinned versions from Maven Central if necessary; `check-published-checksums.py` performs fresh published-checksum checks on the retained bytes.

## Actual example

`AppConfig` registers `Trace`, `DefaultMessageService`, `AuxiliaryBean`, `WrappingPostProcessor` and `DefinitionMarker`. Both processor factories are **static, dependency-free `@Bean` methods**; they do not request regular application beans while registering processors.

`DefaultMessageService` implements the public `MessageService` interface. Its `InitializingBean.afterPropertiesSet()` callback changes an application-owned `initialized` flag from false to true. This is the illustrated initialization callback, **not `@PostConstruct`**.

`WrappingPostProcessor` filters by the target's exact bean name (`messageService`) and actual target type. Before initialization it records the original uninitialized instance and returns the same object. After initialization it records the now-initialized original and returns `new WrappedMessageService(target)`. The replacement implements the same `MessageService` interface and delegates to that exact original target. It is an **ordinary handwritten wrapper**, not a JDK, CGLIB or Spring AOP proxy.

The caller requests `MessageService` from `AnnotationConfigApplicationContext`. It receives `WrappedMessageService`, not `DefaultMessageService`. Calling `message()` returns `wrapped:hello`; both wrapper and target are called once. The actual recorded sequence is:

```text
constructed > before-init > initialized > after-init > wrapper-created > caller-received-wrapper > wrapper-call > target-call
```

The first five events occur during context refresh for this default non-lazy singleton. The instrumented `caller-received-wrapper` event is recorded by the demonstration application after interface lookup, not a Spring callback. Repeated lookup returns the same wrapper without rerunning target initialization.

`DefinitionMarker` is a separate `BeanFactoryPostProcessor` control. It sees the target definition while that target singleton is still absent and sets a metadata attribute. It never calls `getBean`. This illustrates the factory-metadata versus bean-instance distinction; it does not claim that no other bean can exist during factory processing.

## Tests

1. `exposesCompatibleWrapperAfterInitializationAndDelegatesToOriginal` asserts relevant event ordering, original/replacement identities, before/after state, interface compatibility, stable singleton lookup, exact result and interaction counts.
2. `leavesNonTargetBeanUnchanged` asserts the auxiliary bean retains its original identity/type and the target is wrapped exactly once.
3. `factoryProcessorChangesMetadataBeforeTargetSingletonExists` asserts that the factory callback sees and edits the target definition before that target singleton exists, then verifies the instance exposed after refresh is the wrapper.

## Scope and evidence

Only this target's relevant normal-path events are recorded. BeanPostProcessor operates on instances and can return a replacement; not every processor wraps or proxies objects. Advanced short-circuit instantiation, early references and proxy creation at other lifecycle stages are outside this minimal example. The trace is not a full Spring internals log. No benchmark or comprehensive application-correctness claim is made.

`technical-notes.md` links fresh official documentation and exact Spring 6.2.11 framework source evidence. The saved sources retain Apache 2.0 headers and matching notices. The documentation/source fetching and validation scripts are under `../evidence/java-doc-*` and `../evidence/java-framework-source-*`; their provenance records identify URLs, retrieval times, hashes and source line ranges. Original example/helper code is MIT-licensed in `LICENSE`; dependencies and the runtime retain their own licenses under `licenses/`.

These commands do not render, upload or publish a video.
