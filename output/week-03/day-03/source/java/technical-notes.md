# Technical notes — @PostConstruct

This lesson uses Spring Framework 6.2.11 with Jakarta Annotations API 2.1.1. The source imports `jakarta.annotation.PostConstruct`. No `javax.annotation` import is used in the application. The exact 6.2.11 processor also tolerates legacy annotations; using Jakarta here must not be described as proof that all legacy support was removed from this release.

## What the example demonstrates

`PaymentClient` is an imported Spring-managed component. Its constructor receives `Trace` instrumentation and records construction. `Settings` is the particular dependency illustrated with an `@Autowired` setter; it is absent during this constructor and available when `validate()` executes. This does not imply that all dependencies are absent in constructors: constructor-injected dependencies are supplied during construction.

`validate()` has `@PostConstruct`, no parameters and a void return. It reads the injected configuration value, parses its URI and requires HTTPS with a host. It makes no payment, network request, database call or transaction. The `validated` flag and callback counter are application instrumentation, not universal Spring internal state. A `.test` hostname is reserved example data.

The configured ordinary target path is construction → setter injection → annotation callback → successful configuration validation → later normal use. The actual test output, event state table, source hashes and standalone result are captured by `verify.py` in `../evidence/java-*`; source statements alone are not presented as executed tests. The implementation also has an invalid-configuration branch, a plain-Java construction control and an unrelated lazy-bean readiness control. Fresh execution now records three passing JUnit tests, zero failures/skips and a successful standalone demo. The valid configuration returns `ready:payments.example.test`; the callback count is one. The invalid HTTP configuration produces `BeanCreationException` retaining an `IllegalStateException` cause. The unrelated lazy bean has zero creations during this target callback and one after its own lookup. The plain-new control has no automatic injection or callback. These are observed demo/test results, not a guarantee about arbitrary applications. Full actual outcomes and raw exception details remain in the execution records.

## Per-bean timing and framework processing

The Jakarta specification defines the callback after dependency injection and before the class is put into service. This is initialization of the relevant managed bean, not a signal that every bean or the entire application is ready. In this example, an unrelated lazy bean need not have been constructed when the target is validated.

Exact Spring 6.2.11 implementation evidence shows:

1. `AbstractAutowireCapableBeanFactory.doCreateBean` obtains an instance, then calls `populateBean` before `initializeBean`.
2. Annotation configuration registers `AutowiredAnnotationBeanPostProcessor` and, when annotation support is available, `CommonAnnotationBeanPostProcessor`.
3. `CommonAnnotationBeanPostProcessor` configures the Jakarta initialization annotation and inherits `InitDestroyAnnotationBeanPostProcessor`.
4. `InitDestroyAnnotationBeanPostProcessor.postProcessBeforeInitialization` discovers annotated initialization methods and invokes them on the target. A target exception becomes a `BeanCreationException` retaining that cause.
5. The normal `initializeBean` flow can still invoke `InitializingBean.afterPropertiesSet`, custom init methods and after-initialization processing. `@PostConstruct` is inside a before-initialization processor phase; it is not after every processor or every initialization mechanism.

Only the normal managed target path is illustrated. It does not exhaust every Aware, instantiation-aware, proxy, early-reference, scope, lifecycle or destruction path. The visible animation durations are editorial speech cues, not measured Spring performance.

## Proxy and direct-construction boundaries

Do not assume transactional proxy advice is active in this callback. The official transaction reference expressly warns against relying on proxy behavior in initialization code such as `@PostConstruct`; exact framework source invokes this annotation callback on the target. The demo does not activate transaction management and makes no tested transaction claim. It does not claim all possible AspectJ or advanced proxy configurations behave identically.

An annotation does not make the Java `new` operator invoke a Spring lifecycle. The separately tested plain construction control deliberately creates an unmanaged `PaymentClient`; callers using that path must supply and initialize its dependencies themselves. That control is distinct from the successful Spring-managed path.

## Evidence and reproduction

- `../evidence/java-doc-official-documentation.json`: six freshly fetched HTTP 200 official Spring/Jakarta pages. The Spring API is pinned to 6.2.11 and the Jakarta API to 2.1; unversioned Spring references are explicitly identified as current documentation.
- `../evidence/java-doc-claims.json`: eight claims with matching short excerpts, at most 18 words each, bound to retained HTML/text hashes.
- `../evidence/java-framework-source-provenance.json`: exact Spring 6.2.11 source artifacts, fresh published SHA-1 verification, retained SHA-256 values and matching binary license/notice provenance.
- `../evidence/java-framework-source-claims.json`: four source files and twelve line-indexed excerpts. Source headers and Apache 2.0 notices remain intact.
- `../evidence/java-doc-verification.json` and `java-framework-source-verification.json`: actual documentation/source verification outcomes, distinct from JUnit outcomes.

Reproduce documentation retrieval with the retained `java-doc-fetch.py`, `java-doc-record-claims.py`, `java-framework-source-fetch.py` and `java-framework-source-record-claims.py` scripts. Reproduce compile/tests/demo with this project's `run.sh`. No benchmark, performance improvement or global application-readiness guarantee is asserted.
