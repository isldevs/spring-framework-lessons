# Field vs constructor — reproducible Java verification

Approved lesson topic **Field vs constructor**, publication **2026-11-27**, proposed **19:00 Asia/Phnom_Penh**. These internal production records are not on-screen numbering.

Run from any directory:

```sh
bash output/week-02/day-05/source/java/run.sh
```

From this directory, `python3 verify.py` does the same work. The retained eleven JARs use Spring/spring-test6.2.11, Micrometer1.15.4, JUnit Jupiter5.12.2/platform1.12.2 and ECJ3.40.0. The actual captured runtime is OpenJDK21.0.13; class files target Java17. `fetch-dependencies.py` can recreate the JARs if removed. `dependencies.sha256`, fresh Maven-published SHA1 verification and license/notices record their provenance. No Maven, javac or Spring Boot execution is claimed.

## Equivalent services

`PaymentGateway` defines `charge(int cents)`. `FieldPaymentService` has a private `@Autowired PaymentGateway gateway` and a public zero-argument constructor. Its `pay(int cents)` delegates to the gateway. `ConstructorPaymentService` has the same payment behavior and accepts its final gateway through its only constructor. The constructor service and interface contain **no Spring imports or annotations**. An explicit `Objects.requireNonNull(gateway, "gateway")` rejects null; this rejection is not automatic constructor-injection behavior.

`PaymentConfig` registers both services using `@Import` and provides one in-memory `@Bean` gateway. The Spring test registers this configuration, refreshes an actual `AnnotationConfigApplicationContext`, retrieves both services and the gateway, asserts exact identity, executes both services and closes the context. Both return `demo-paid:2500`. This is a local demo string, not a real payment.

A direct `new FieldPaymentService()` control does not ask Spring to process the instance. It has zero constructor parameters, its field is null, and `pay(2500)` throws the actually asserted `NullPointerException`. This does not claim that field injection never works: the managed case above verifies it works with correct configuration.

## Actual isolation

The verifier compiles the constructor service/interface separately into `build/core`. It compiles the isolated test against that pure Java directory and standalone JUnit only. The isolated Java process uses exactly:

```text
build/core:build/test-isolated:lib/junit-platform-console-standalone-1.12.2.jar
```

There are **no Spring JARs, Spring-managed service classes or context configuration on that runtime classpath**. The test explicitly asserts `Class.forName("org.springframework.context.ApplicationContext")` fails with `ClassNotFoundException`. It constructs a recording fake gateway and the constructor service with ordinary `new`, checks the exact fake reference, asserts `fake-paid:2500`, and confirms precisely one gateway call with amount2500. A separate isolated test asserts the explicit null guard rejects null with message `gateway`.

The real run has **4 tests passed**, split2 in the Spring/direct-new group and2 in the isolated group,0failures/errors/skips. All four compilation commands and both JUnit commands exit0 with empty stderr. Commands, raw stdout/stderr, XML reports, runtime/ECJ versions, source hashes and the machine-readable summary are retained in `../evidence/java-*`. The media validator may inspect this recorded evidence without claiming to rerun Java.

## Official documentation

`fetch-docs.py` fetches three official Spring pages, retaining full HTML/text, SHA256, HTTP status, exact claim offsets and excerpts. Spring6.2.11's `Autowired` API states that fields are injected after construction and that a sole constructor is used even without the annotation. The6.2 dependency-injection reference recommends constructor injection and also mentions programmatic argument validation. Its statements about container-provided required dependencies must not be generalized to arbitrary caller-provided `new` arguments. The explicit null check in this example demonstrates that distinction.

This verification is bounded to these implementations and configurations. It is not comprehensive application testing, a performance benchmark, a real charge or a claim that a final field by itself enforces non-null values.
