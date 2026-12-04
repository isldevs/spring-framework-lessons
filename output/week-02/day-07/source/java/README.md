# Injection unit tests — reproducible Java example

Run from this directory:

```sh
bash run.sh
```

The script verifies pinned JAR hashes, compiles source, and executes **two separate Java test processes**. Actual results are saved under ../evidence/java-*. No Maven/Gradle or javac installation is claimed: the available runtime is OpenJDK21.0.13 and Eclipse ECJ3.40 targets Java17 bytecode. JUnit Jupiter5.12.2/platform1.12.2 and Spring Framework6.2.11 are pinned. The11 retained JARs, published-checksum records, SHA-256 manifest and extracted license/notice files support reproduction. To restore missing JARs, use python fetch-dependencies.py, then python check-published-checksums.py. Those commands use public Maven Central, not a paid API.

## Service and fake

`PaymentGateway.charge(int cents)` is the collaborator interface. Pure Java `OrderService(PaymentGateway gateway)` stores an explicitly required reference in a final field. The explicit `Objects.requireNonNull` guard rejects null; constructor syntax alone does not guarantee that.

`placeOrder(1250, 2)` validates positive price/quantity, multiplies cents using Math.multiplyExact, charges2500 through the supplied gateway and prefixes its receipt with `order:`. Integer cents avoid floating-point currency arithmetic in this small demonstration; there is no real payment integration.

`OrderServiceUnitTest.RecordingGateway` implements PaymentGateway, records calls/lastCents and returns `fake-paid:` plus cents. The positive unit test constructs the service directly, executes it once, and asserts:

- result `order:fake-paid:2500`;
- exactly1gateway call;
- charged amount2500cents;
- the stored dependency is the exact supplied fake.

A second unit test checks quantity0 raises IllegalArgumentException before any gateway call. This is relevant negative-path logic coverage, not comprehensive order processing.

## Runtime isolation is actually checked

The isolated compilation classpath contains only build/core and standaloneJUnit. The isolated execution classpath is exactly:

```text
build/core:build/test-isolated:lib/junit-platform-console-standalone-1.12.2.jar
```

Neither Spring JARs nor configuration/managed test classes are on that runtime classpath. Both unit methods assert that Class.forName("org.springframework.context.ApplicationContext") throws ClassNotFoundException. They cannot start a Spring context. The test double and service are ordinary new objects, not Spring-managed instances. No Mockito dependency is needed because a handwritten fake suffices.

## Separate managed example

`OrderConfig` exposes a demo PaymentGateway and the same plain OrderService through @Bean. A separate ManagedOrderTest process starts AnnotationConfigApplicationContext, retrieves both beans, asserts exact injected identity and the result `order:demo-paid:2500`, then closes the context. That **one context test** establishes that this pure Java service can be used as a Spring bean; it is not described as an isolated unit test.

Actual counts: **2isolated tests +1separate context test =3tests,0failures/skips**. All compilation and test exit codes are0 and compiler/test stderr is empty. No standalone application/main run, payment network call or speed benchmark was performed.

## What the unit tests do not verify

The isolated tests verify calculation, return value, fake interactions and input validation. They do not verify Spring container wiring, lifecycle or Spring AOP/proxy behavior. Those require suitable separate container/integration tests. In particular a direct new call does not acquire Spring transaction/security/retry proxy semantics automatically.

Official Spring unit-testing documentation and pinned6.2.11 @Bean API were freshly retrieved with HTTP200; response/text hashes and four bounded exact claims are in ../evidence/java-doc-*. The unversioned reference is labeled current, not falsely called a pinned6.2 page. No benchmark follows from statements about testability.
