# Timed storyboard — Field vs constructor

Approved topic: **Field vs constructor**. Publication: **2026-11-27**, proposed **19:00 Asia/Phnom_Penh** (12:00 UTC). Date and sequence are unchanged. No public week/day/episode numbering.

These are edit timings synchronized to the final narration; they are not Spring/JUnit execution-performance measurements.

| Time | Scene | Technical visual and cause/effect |
| --- | --- | --- |
| 0.000000–2.335583s | Cover and hidden field | Complete “Field Injection / vs Constructor / Which Is Better?” composition, only the middle line blue; separate exact-hook caption. Immediate meaningful post-construction injection flow; headline stable0–1s, purposeful code/diagram transition1–2s. |
| 2.335583–7.602250s | Managed field injection | Spring-managed FieldPaymentService: construct first, then supply the gateway field. Field injection works; this is not an error case. |
| 7.602250–12.098500s | Direct Java construction | Plain new FieldPaymentService() outside Spring does not invoke Spring injection. The gateway remains null; pay throws the actual NullPointerException. |
| 12.098500–18.749000s | Constructor refactor | ConstructorPaymentService requires a PaymentGateway argument and stores it in a final field. Explicit Objects.requireNonNull rejects null; the constructor parameter alone does not provide that guarantee. |
| 18.749000–26.608125s | Isolated test double | Test supplies FakeGateway directly to new ConstructorPaymentService(fake), calls pay(2500), and verifies fake-paid:2500,one call and expected amount. No Spring context/JAR is present in the isolated test runtime. |
| 26.608125–35.060167s | Actual proof and recap | Reveal both managed service outcomes and isolated test proof. Build Test→FakeGateway→new ConstructorPaymentService(fake)→pay→verified result. Complete overview holds for two seconds before Thanks. |
| 35.060167–36.400917s | Thanks | Separate short spoken “Thanks for watching” card after the completed recap reading hold. |

## Observed-word edit anchors

| Action | Time |
| --- | --- |
| Spring constructs managed field service | 4.740000s |
| Spring sets gateway field | 6.140000s |
| Caller uses new outside Spring | 7.760000s |
| Unset gateway value is null | 9.700000s |
| pay fails | 11.120000s |
| Required constructor argument becomes explicit | 14.080000s |
| Explicit null guard | 15.220000s |
| Guard rejects null | 15.800000s |
| Create/provide fake gateway | 20.040000s |
| unit.direct | 20.700000s |
| Pass fake through direct constructor call | 20.700000s |
| Fake records one call | 24.040000s |
| Invoke/verify payment fake | 24.040000s |
| No Spring context/runtime | 21.600000s |
| Actual managed proof | 26.608125s |
| Actual isolated proof | 28.700000s |
| Progressive recap begins | 30.740000s |
| Overview completes | 32.630000s |

The final complete reading hold is **33.060167–35.060167s**, exactly2s, before Thanks at35.060167s. The pay/records and direct-new anchors are explanatory edit cues tied to observed spoken words, not measured runtime events.

Eighteen captions contain3–7words and follow actual final speech. Inter700/52px white text uses text-width-following black82% rounded panels, radius12,padding26/14,max840px,center540/1380,maximum2lines. A dedicated caption region avoids technical content. The six-word opening hook remains a whole0–2.255583s cue; normal pacing is preserved rather than accelerating it solely to fit2s. Every opening headline word is visible fromframe0.

The two JUnit runs actually passed:2Spring/direct-new tests and2isolated tests. The isolated runtime classpath contains pure Java core/test classes and the standalone JUnit JAR only; ApplicationContext is asserted absent. Both managed implementations work. Null rejection is explicit code, not an automatic constructor-injection property. No real payment, listening approval, browser/phone playback approval or platform publication is claimed.
