# Timed storyboard — Injection unit tests

All timings follow the final local narration/observed word windows. No public internal curriculum numbering is rendered. Native1080×1920/60FPS, criticalsafearea90..990/250..1520.

| Time(s) | Scene idea | Meaningful animation and technical boundary |
| --- | --- | --- |
| 0.000000–2.534708 | Cover + audible hook | Full white/blue headline from frame0; actual constructor/test code and passing isolated-test result. Cyan fake-reference marker moves immediately; same panel transitions1–2s. |
| 2.534708–7.729958 | Service dependency | Reveal OrderService constructor requiring PaymentGateway, then RecordingGateway implementing that interface. No container discovery is claimed. |
| 7.729958–14.053000 | Direct construction | Pass the explicit fake reference into new OrderService(fake), show the stored identity, then the verified absence of ApplicationContext. |
| 14.053000–20.791375 | Business execution | Call placeOrder(1250,2), multiply1250×2→2500cents, then charge the recording fake once and return fake-paid:2500. These are explanatory edit cues, not runtime speed measurements. |
| 20.791375–27.188750 | Assertions + scope | Reveal actual receipt, amount and call-count assertions. Keep the boundary visible: logic/delegation verified; container wiring/proxies are not covered by these isolated tests. |
| 27.188750–34.879458 | Real proof + recap | Show2actual isolated JUnit tests passed, including quantity0 rejected before payment. Progressively recap JUnit fake→constructor→placeOrder→assert result/interactions. A separate managed-context test exists in the project but is not conflated with this proof. |
| 34.879458–36.220208 | Thanks | Separate brief Thanks for watching card follows the completed recap reading hold. |

Completed recap reading hold: **32.879458–34.879458s**, exactly2seconds before Thanks.

## Actual Java facts illustrated

- Isolated runtime contains only core/test/JUnit classes; Spring JARs are absent and ApplicationContext class absence is asserted.
- new OrderService(fake).placeOrder(1250,2) returns order:fake-paid:2500.
- Exactly1fake gateway call, charged amount2500cents, and the supplied reference identity are asserted.
- Quantity0 raises IllegalArgumentException before any gateway call.
- Two isolated tests verify calculation/delegation; the third separate context test verifies managed construction. No payment or benchmark is performed.

## Actual visual cues

```json
{
  "dependency": {
    "service": 2.64,
    "gateway": 3.66,
    "test": 5.3,
    "fake": 6.84
  },
  "construction": {
    "pass": 7.88,
    "constructor": 8.9,
    "ordinary": 9.96,
    "no_context": 11.46
  },
  "execution": {
    "order": 14.18,
    "items": 14.56,
    "multiply": 15.44,
    "price": 16.1,
    "quantity": 16.64,
    "charge": 17.5,
    "fake": 18.0,
    "once": 18.24,
    "amount": 18.8
  },
  "assertions": {
    "result": 21.6,
    "amount": 21.98,
    "count": 23.0,
    "logic": 24.1,
    "scope": 24.82,
    "wiring": 25.24,
    "proxies": 26.0
  },
  "proof": {
    "tests": 28.16,
    "pass": 28.56,
    "supply": 29.76,
    "double": 29.94,
    "run": 30.42,
    "service": 30.7,
    "verify": 31.28,
    "behavior": 31.88,
    "complete": 32.33
  }
}
```

Opening uses the full cover composition with a separate exact-hook caption; Inter900104/100/104white/blue headline and Inter70052px rounded black82%captions. Caption band is reserved aroundY1380. No stock images, decorative footer slogan, karaoke words or automatic publication. Actual auditory acceptance remains unverified and is not supplied by this storyboard.
