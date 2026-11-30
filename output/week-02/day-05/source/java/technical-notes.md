# Technical scope and evidence

- Field injection is supported and works in the correctly configured Spring context here. Spring6.2.11 documentation places field injection after object construction, before configuration methods.
- Direct Java construction outside Spring does not trigger annotation-driven field injection in this example. The untouched field is null; invocation produces an asserted NPE.
- Constructor dependencies appear in the Java API and can be provided directly by a test. The pure Java constructor service has no Spring imports; Spring registers it via configuration and resolves its single constructor.
- The `final` modifier fixes the reference after assignment. The explicit `Objects.requireNonNull` check rejects null. Neither a constructor parameter nor `final` alone provides that validation.
- Actual isolation is a separate Java/JUnit process with no Spring JARs or Spring service/configuration classes. A class-absence assertion and captured classpath prove this separation; no context is loaded by that test.
- The fake records one call and the exact2500 argument. Both Spring-managed services use the same context gateway and return the same local demo string.
- Four passing tests are actual results, not fabricated output. The exact commands, reports, stdout/stderr and tested-source hashes remain available.
