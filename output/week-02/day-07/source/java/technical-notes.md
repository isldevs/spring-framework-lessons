# Technical boundaries

- The hook is demonstrated by the **same** OrderService class used by an explicit @Bean configuration in a separate test. A service does not need @Service on the class to be registered with Spring.
- Pure Java constructor injection is the test seam. The recording fake replaces only PaymentGateway, not the service logic under test.
- The business result and interactions are actual JUnit assertions; console proof lines are captured from these successful methods.
- Unit input1250cents×2=2500cents, returnsorder:fake-paid:2500, chargesonce. Invalidquantity0 resultsinIllegalArgumentException and nocharge.
- Both isolated test methods assert ApplicationContext class absence. Their process classpath excludes Spring/configuration/managed tests. The separate managed test is clearly labeled.
- Isolation tests do not verify Spring wiring, lifecycle, transaction/security/retry proxy behavior or business completeness. No performance numbers are inferred from JUnit's incidental elapsed test-run logs.
- The final field fixes the stored reference; the explicit requireNonNull guard, not constructor injection alone, rejects null.
- Math.multiplyExact can also reject overflow. No overflow test or comprehensive validation suite is claimed by this lesson.
