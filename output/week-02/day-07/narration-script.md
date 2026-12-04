# Injection unit tests — narration

Approved publication2026-11-29, proposed19:00Asia/Phnom_Penh. Actual local Kokoro voice,84whitespacewords; exact utterance sample boundaries below. Voice naturalness, pronunciation and perceived age remain UNVERIFIED; see verification-report.md for final media status.

0.000000–2.454708s: Test your Spring service without starting Spring.

2.534708–7.649958s: OrderService needs a PaymentGateway. In this unit test, we supply a recording fake.

7.729958–13.973000s: Pass that fake through the constructor, using ordinary Java. No application context is loaded.

14.053000–20.711375s: Order two items. It multiplies price by quantity, then calls our fake once with twenty-five hundred cents.

20.791375–27.108750s: Assert the returned result, amount, and call count. That checks logic, not Spring wiring or proxies.

27.188750–32.879458s: The real JUnit tests pass. Supply the double, run the service, verify its behavior.

34.879458–35.970208s: Thanks for watching.
