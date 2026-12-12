# Verified technical boundaries — Initialization failure

The actual three tests and standalone demo distinguish eager startup from later lazy lookup. Test names and current source hashes are recorded in `../evidence/java-verification-result.json`; raw logs/XML and two real exception stacks are retained.

## What was executed

1. A non-lazy singleton `ConfigValidator` implements `InitializingBean`. Its `afterPropertiesSet` callback rejects invalid required endpoint configuration. The constructor has already finished and constructor arguments are already supplied. `refresh()` throws actual `BeanCreationException` with root `IllegalStateException`; `isActive()` is false afterward.
2. The configuration is corrected to https with a host and a **separate fresh context** is created. Refresh succeeds; the application-owned initialized flag is true; a normal use returns `ready:api.example.test`; repeat lookup does not repeat this singleton's callback.
3. The same invalid validator is lazy in a fresh context with no eager dependent. Refresh succeeds and the callback count remains0. Later lookup fails, removes the failed target from this singleton cache, but `isActive()` remains true and another healthy bean remains usable.

This demonstrates that eager initialization failure **can abort the ongoing refresh**. It does not establish that every runtime bean creation failure shuts down an already running application, JVM, web server or all other contexts. The lazy case is a boundary demonstration, not a prescription to hide required configuration errors.

## Relevant exact Spring6.2.11 implementation

The source evidence records four exact files and12bounded, line-indexed excerpts from two pinned source artifacts. Published source-JAR checksums, extracted bytes and license/notices were verified.

- `AbstractAutowireCapableBeanFactory.initializeBean` wraps initialization failure in `BeanCreationException`; `invokeInitMethods` invokes `InitializingBean.afterPropertiesSet` on the illustrated normal path.
- `AbstractApplicationContext.refresh` calls singleton finalization and, in its normal exception handler, destroys already-created singleton beans, cancels refresh and rethrows. Cancellation sets active false.
- `DefaultListableBeanFactory` skips ordinary lazy singletons in its regular eager-preinstantiation path.
- `AbstractBeanFactory` and lookup delegation show later creation and cleanup of a failed singleton. A later lookup is not the same execution as the enclosing refresh exception handler.

The actual lazy test, not source inspection alone, establishes continued activity and healthy-bean use in this example. Framework cleanup evidence does not imply rollback of every external side effect or automatic destruction of every partially initialized failed bean. No resource-allocation rollback instrumentation was added.

## Instrumentation and data

`Trace` is pre-created observation instrumentation registered via supplier. This does not imply Spring constructs every Java object. `Settings` and `Trace` are constructor dependencies; no claim that all dependency injection occurs after construction is made. The target's `initialized` flag and trace strings belong to this original demo.

The URI check requires the literal https scheme and a host. It is not comprehensive security, TLS, reachability or business-configuration validation, and no network request is issued. The reserved `api.example.test` host is data only.

The expected invalid refresh warning is suppressed by the explicitly retained JUL SEVERE configuration for the test/demo processes. Actual thrown exception types, root causes and complete captured stacks remain available; empty stderr is not a universal Spring logging claim.

## Evidence

- `java-verification-result.json`: observed cases, proof lines, exits, source hashes, stack hashes and scope.
- `java-junit.*`, `java-application.*`, `java-compile-*`, XML: actual executed records.
- `java-published-checksums.json`, dependency/notice records: pinned artifacts and licenses.
- `java-doc-official-documentation.json`, claims/verification and framework-source provenance/claims/verification: fresh official references, exact source and bounded excerpts.

No logs, output, errors, timings or pass results are invented. No benchmark, transactional/AOP behavior or full application correctness is claimed.
