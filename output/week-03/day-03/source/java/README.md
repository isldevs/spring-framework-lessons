# @PostConstruct — real Java/Spring verification

This project demonstrates a Jakarta initialization callback on a Spring-managed `PaymentClient`. It uses the repository's existing small, pinned Spring Framework/JUnit/ECJ convention. Actual compilation and execution use an OpenJDK21.0.13 runtime and ECJ3.40.0 with Java17 class target. A full JDK/javac, Maven, Gradle or Spring Boot build is not claimed.

## Pinned dependencies and licenses

- Spring Framework and spring-test6.2.11.
- Jakarta Annotations API2.1.1, `jakarta.annotation.PostConstruct`.
- JUnit Jupiter5.12.2 in platform-console1.12.2; Micrometer1.15.4.
- ECJ3.40.0 compiler.

Twelve dependency JARs have fresh published Maven Central SHA-1 checks plus retained SHA-256 values. `dependencies.sha256`, `dependency-sources.json` and `../evidence/java-published-checksums.json` retain exact artifact versions/URLs/digests. `record-provenance.py` reads the actual JUnit manifest and hashes29retained license/notice files. Jakarta's retained notice declares EPL-2.0 OR GPL-2.0 WITH Classpath-exception-2.0; Spring/Micrometer are Apache2.0, ECJ/JUnit are EPL2.0 with their bundled notices, and the OpenJDK runtime notices are retained. Original example/test/helper code is MIT; see LICENSE.

## Reproduce

From this directory, with Python and a compatible Java runtime on PATH:

```sh
python fetch-dependencies.py
python check-published-checksums.py
python record-provenance.py
bash run.sh
```

The archived `lib/` already contains the checked JARs, so `bash run.sh` can compile and test from the retained dependencies without Maven. `verify.py` checks each SHA-256 before compiling application/test sources, runs the actual JUnit suite and standalone demo, captures real stdout/stderr/exit codes/XML, and records current Java source hashes. Fetch scripts only use public HTTPS Maven Central and preserve TLS/checksum verification.

## Actual behavior

`AppConfig` imports the `@Component` PaymentClient, registers Trace instrumentation and Settings, and defines an unrelated lazy bean. `PostConstructDemo` explicitly creates AnnotationConfigApplicationContext, registers AppConfig, refreshes, retrieves/uses the client, then closes the context.

`PaymentClient` receives Trace in its constructor. The particular business dependency shown in the animation is Settings, injected later through `@Autowired setSettings`. Constructor-injected dependencies are supplied during construction; the demo does not imply all dependencies are absent in constructors.

`jakarta.annotation.PostConstruct validate()` reads the injected endpoint, requires HTTPS and a host, then marks the client validated. This private flag and callback counter belong to the demo, not universal Spring state. Normal use returns `ready:payments.example.test`; the example makes no network request or real payment.

Actual successful target order:

```text
constructed > injected > post-construct > validated > used
```

State assertions prove Settings absent at construction, present during the callback, and configuration validated before use. The callback runs once here; repeated lookup returns the same ready singleton without repeating initialization.

Three actual JUnit tests passed,0failures/skips:

1. `validatesInjectedDependencyAfterConstructionAndBeforeUse`: exact order/state/dependency identity, ready result, one callback and repeated-lookup identity. An unrelated lazy bean still has zero creations during target initialization and one after its own lookup, demonstrating that this callback is not a global all-beans-ready event.
2. `invalidConfigurationFailsDuringPostConstruct`: HTTP configuration causes a real BeanCreationException with nested IllegalStateException, message `endpoint must use https and include a host`; the context is inactive. The actual caught exception's full `printStackTrace` is saved in `../evidence/java-invalid-context-stacktrace.txt` and hash-bound in the result JSON.
3. `plainNewDoesNotInjectOrInvokeAnnotatedCallback`: direct unmanaged construction leaves Settings null, callback count0 and validatedfalse. Annotation presence does not make Java `new` run Spring initialization.

Main/test compilation, JUnit and standalone demo all exited0 with empty stderr. The JUnit process uses `logging.properties` to suppress the expected context-refresh warning during the deliberate invalid configuration test; the real exception and nested cause are retained separately. Empty test stderr is not a claim that Spring would never log this failure with default logging. The standalone valid demo uses default logging.

## Technical boundaries and official evidence

PostConstruct is per managed bean, after its dependency population and before normal use. It is invoked inside Spring's before-initialization processor phase, not after all processors or every initialization mechanism. Other application beans may remain uncreated. Do not rely on transactional proxy advice in this callback; the demo neither activates nor tests transactions.

The source uses the modern Jakarta namespace. Exact Spring6.2.11 also tolerates legacy annotations, so this is not a claim that every javax annotation was removed from that release. See `technical-notes.md` for the precise source path and qualifications.

Six fresh official Spring/Jakarta pages, eight bounded documentation claims, two exact6.2.11source JARs, four source files and12line-indexed excerpts are retained under `../evidence/java-doc-*` and `java-framework-source-*`. Official current references are distinguished from version-pinned Javadoc/source. Those records verify timing, default annotation processor registration, the actual callback invocation and proxy/global-readiness limitations. Animation times are explanatory edits, not Spring runtime or performance measurements.
