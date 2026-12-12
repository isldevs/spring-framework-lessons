# Initialization failure — runnable Java/Spring example

This original example verifies three distinct cases using **Spring Framework6.2.11** and **JUnit Jupiter5.12.2/platform1.12.2**. It uses `InitializingBean.afterPropertiesSet()`; no Jakarta annotation API is needed for this callback. A fresh context is used for every case.

- **Eager invalid singleton:** `DemoConfigs.EagerInvalid` registers `ConfigValidator` with `@Lazy(false)`. The initialization callback rejects `http://api.example.test`. Actual `refresh()` throws `BeanCreationException`, whose most specific cause is `IllegalStateException("endpoint must use https and include a host")`; the context is inactive after refresh failure.
- **Corrected configuration:** `DemoConfigs.Valid` supplies `https://api.example.test` in a separate fresh context. Refresh succeeds, initialization runs once, repeated lookup returns the same ready singleton and use returns `ready:api.example.test`.
- **Lazy invalid singleton:** `DemoConfigs.LazyInvalid` marks only the validator lazy, with no eager dependent forcing it. Refresh succeeds without invoking that callback. A later `getBean(ConfigValidator.class)` throws, but this context remains active and the same independent `HealthyBean` still returns `healthy`.

All three actual JUnit context tests passed with0failures/skips. Actual main/test compilation, JUnit and standalone demo exited0. The real command/output/XML, source hashes, two complete caught exception stacks and structured outcome evidence are in `../evidence/java-*`.

## Reproduce

From this directory, with Python3 and a Java runtime compatible with the retained Java17-target classes:

```sh
python fetch-dependencies.py
python check-published-checksums.py
python record-provenance.py
bash run.sh
```

The exact executed environment is captured in `../evidence/java-version.*`: OpenJDK21.0.13 runtime. ECJ3.40.0 compiles Java17-target bytecode with `-parameters`; this is a genuine compile, not a claim that javac, a full JDK, Maven, Gradle or Spring Boot was installed. The bundled pinned JARs and `dependencies.sha256` allow the verification runner to execute without refetching when already available. Fresh Maven Central published checksums were separately checked for all11JARs. Cached version-named JAR bytes can share immutable filesystem storage; the fetch helper does not overwrite a valid existing artifact.

`run.sh` invokes `verify.py`, which captures the actual commands, stdout/stderr, exit codes and XML. The verifier fails on a compile/test/demo error, wrong exception/outcome or changed source/output expectation. `fetch-dependencies.py` verifies published checksums before retaining new bytes. Model/software caches from other lesson stages are not required by this Java project.

## Mechanism

`Contexts.unrefreshed(config, trace)` creates an `AnnotationConfigApplicationContext`, registers a supplier for pre-created observation instrumentation `Trace`, registers an independent `HealthyBean`, then registers the chosen configuration. `Settings` and `ConfigValidator` are factory-method beans. `Settings` and `Trace` are constructor supplied to the validator. This example does not put validation in the constructor: trace events distinguish construction from the initialization callback.

The callback parses the URI, checks exactly https plus a host, then sets the application's `initialized` field. This flag is demo-owned state, not a universal Spring internal flag. Failure records `rejected` before throwing. These strings are actual observation labels, not exhaustive framework stages.

Actual target traces:

```text
invalid: constructed > initializing > rejected
valid use: constructed > initializing > initialized > used
```

The eager failure propagates through initialization/bean creation into the ongoing refresh. The corrected example is a new context, not a retry or mutation of the failed context. Lazy behavior is a timing control, not a recommended workaround for invalid required configuration. A later bean failure does not universally shut down an already active context or application; actual application error handling may still decide to terminate.

## Exception and logging evidence

`InitializationFailureTest` records the actual caught exceptions with `exception.printStackTrace(...)` into `java-eager-refresh-stacktrace.txt` and `java-lazy-lookup-stacktrace.txt`. The root cause and messages are asserted. No synthetic stack was written.

JUnit and the standalone demo use the included `logging.properties` with JUL `SEVERE` to suppress the expected invalid-refresh warning. Their actual stderr is empty under this explicit policy. This does not assert that Spring normally logs no warnings. The full thrown exception evidence remains intact.

## Scope and licenses

No web server, payment, remote endpoint connection, JVM termination, performance benchmark, transaction advice or universal application recovery is tested. `example.test` is reserved validation data. Framework source inspection separately supports normal refresh cleanup/cancellation, without claiming rollback of every external side effect or destruction of every partially initialized failed object.

Original Java/test/helper code is MIT (`LICENSE`). Spring/Micrometer Apache2.0, JUnit/dependency notices, ECJ EPL2.0 and OpenJDK GPL/ClassPath/assembly notices are retained in `licenses/` and `../evidence/java-license-manifest.json`. Exact official documentation/source retrieval, published source-JAR checksums and line-indexed excerpts are retained under `../evidence/java-doc-*` and `java-framework-source-*`. Read `technical-notes.md` for the verified boundaries.
