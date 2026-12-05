# Reproduce the bean-initialization example

This project records a real target bean's relevant initialization events in Spring6.2.11. It distinguishes the new Java object from the prepared, initialized object used by the application.

From this directory:

```sh
python check-published-checksums.py
bash run.sh
python fetch-references.py
python record-claims.py
```

`verify.py` checks the pinned dependency SHA-256 values, compiles all application/test sources, executes three JUnit tests, executes `LifecycleDemo`, and saves commands, exit codes, stdout, stderr, XML reports and source hashes under `../evidence/java-*`. It fails if the real outcomes differ from the expected trace/states. The fresh run had3tests passed,0failed/skipped; both compilations, JUnit and the demo exited0 with empty stderr.

The actual toolchain is OpenJDK21.0.13 **runtime**, ECJ3.40 compiling a Java17 target, Spring/spring-test6.2.11, JUnit Jupiter5.12.2/platform1.12.2 and Micrometer1.15.4. This is not a Maven, SpringBoot, full JDK or javac claim. The JUnit version is also checked against the actual standalone JAR's manifest. Eleven pinned JARs and their notices are retained. If dependencies need to be downloaded again, `python fetch-dependencies.py` fetches exact artifact versions from Maven Central and verifies published checksums.

## Actual lifecycle path

`LifecycleConfig` registers `Trace`, `Repository`, `LifecycleBean` and a dependency-free static `LifecycleObserver` factory. The observer is a real `BeanPostProcessor`; making its factory static avoids prematurely creating the configuration/ordinary beans for processor registration.

`LifecycleBean` receives the instrumentation `Trace` in its constructor. Its illustrated `Repository` field starts null, then an `@Autowired setRepository(Repository)` method populates that field. The bean implements `InitializingBean.afterPropertiesSet()`, which checks the repository, flips the application-owned `initialized` flag and records its event. The observer records before/after callbacks only for this target and returns the same object unchanged.

The default non-lazy singleton records this exact sequence during refresh and normal use:

```text
instantiated | dependency=false | initialized=false
populated | dependency=true | initialized=false
before-init | dependency=true | initialized=false
initialized | dependency=true | initialized=true
after-init | dependency=true | initialized=true
used | dependency=true | initialized=true
```

Before `getBean(LifecycleBean.class)`, refresh has already recorded the first5events. Lookup returns the exact original constructed target and does not repeat initialization. Calling `use()` records the sixth event and returns `ready:repository`. These are genuine recorded application states, not fabricated Spring logs or performance measurements.

## Three tests and scope boundaries

1. `recordsSetterPopulationBeforeInitializationAndUse`: asserts every event and state, the managed repository reference, the original target reference, no repeated initialization on lookup, and the actual normal-use result.
2. `lazyBeanDefersThisLifecycleUntilRequested`: a separate context declares this target `@Lazy`; refresh produces0targetevents and no target singleton. Explicit lookup creates it and records5initialization events. This avoids claiming that every bean initializes eagerly.
3. `constructorDependencyIsAvailableDuringConstruction`: a separate context imports `ConstructorInjectedBean`; Spring resolves its single constructor dependencies and the test confirms the repository is available inside that constructor. Constructor injection therefore happens during construction, not only during later property population.

The `initialized` boolean is application-owned instrumentation, not a universal Spring internal readiness flag. The displayed trace is deliberately filtered to the illustrated bean; infrastructure beans, Aware callbacks and other framework work are not claimed absent. The exact callback is `InitializingBean.afterPropertiesSet`, **not `@PostConstruct`**. No global ordering of annotation callbacks relative to every processor is asserted. The observer returns the original object; post-processors may return wrappers, but this run does not create a proxy. Early references, circular dependencies, custom scopes, destruction, all possible lifecycle callbacks and complete application correctness are outside this example.

## Exact source and documentation evidence

`fetch-references.py` saves6official Spring pages with actual response status and hashes. Current reference pages are explicitly unversioned; the BeanPostProcessor, InitializingBean and Lazy APIs are pinned6.2.11. `record-claims.py` validates8bounded claim excerpts against those saved responses.

The exact `spring-beans-6.2.11-sources.jar` is retained under `framework-source/`, with a fresh published-checksum check. Four extracted Apache2.0 source files preserve their headers. Eleven line-numbered excerpts show relevant `doCreateBean` instantiation/population, `initializeBean` before/init/after calls, `InitializingBean.afterPropertiesSet`, autowired property processing, constructor arguments and lazy singleton checks. Excerpts are relevant branches, not a complete universal lifecycle algorithm. See `java-framework-source-provenance.json` and `java-framework-source-claims.json` under `../evidence/`.

Source examples/scripts are original. Third-party dependencies, framework sources and Java runtime notices retain their own licenses under `licenses/`;27license/notice files and their hashes are recorded. No real payment, benchmark or broader business behavior is involved. No video rendering, upload or publication is performed by these Java commands.
