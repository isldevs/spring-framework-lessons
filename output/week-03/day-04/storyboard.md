# Timed storyboard — Initialization failure

Locked topic and publication date2026-12-03 retained. Final local ASR word windows drive edit cues. Native1080×1920/60FPS. Critical content90..990/250..1520; dedicated captionscenteredaroundY1380.

| Time(s) | Scene | Mechanism and qualification |
| --- | --- | --- |
| 0.000000–3.309167 | Complete thumbnail and immediate hook | Complete requested cover headline visible from sourceframe0; only Spring Startup is blue. Exact first speech cue appears in its own caption band. An exception marker moves from an eager singleton initialization callback toward failing refresh from1/60s. From1–2s the same callback card expands into the ConfigValidator construction scene; headlines leave/enter sequentially without black or doubling. |
| 3.309167–8.523625 | Eager creation and required check | ApplicationContext.refresh creates this non-lazy singleton. Settings is constructor-supplied. The instance exists but its private initialized demo flag is false. InitializingBean.afterPropertiesSet checks the required HTTPS endpoint before the bean can be used normally. |
| 8.523625–14.995375 | Actual exception propagation | Invalid HTTP settings cause afterPropertiesSet to throw the actual IllegalStateException. Spring retains the root cause in BeanCreationException and the eager refresh aborts, leaving this context inactive. Object construction and completed bean initialization are distinct; no JVM termination or all-side-effects rollback claim is shown. |
| 14.995375–20.077125 | Counterexample: lazy lookup after startup | A separate lazy context refreshes successfully with zero target callbacks. Later getBean creates the bad target and raises BeanCreationException, but this already-running context stays active and the same HealthyBean still returns healthy. This is not a guarantee that application code always recovers. |
| 20.077125–25.403042 | Corrected separate fresh context | Change the configuration to the tested https://api.example.test endpoint, then register DemoConfigs.Valid in a NEW context and refresh it. afterPropertiesSet succeeds and the target initializes. The failed eager context is not resumed or refreshed again; no network request/payment occurs. |
| 25.403042–34.065792 | Actual three-case proof and recap | Three actual JUnit tests passed: eager refresh failure, corrected fresh-context success, and later lazy lookup failure with continued context activity. Reveal the concrete startup/exception/root-cause/fix/new-context/use path; hold the complete overview for at least2seconds before Thanks. |
| 34.065792–35.406542 | Thanks | Brief spoken Thanks for watching follows the completed overview hold inside this same MP4. |

Completed recap hold: **32.065792–34.065792s** before Thanks.

## Verified cases

Eager invalid: constructed→initializing→rejected, BeanCreationException/IllegalStateException, context inactive. Corrected separate fresh context: constructed→initializing→initialized→used, ready:api.example.test. Lazy invalid: refresh succeeds without target initialization; later getBean fails while this context remains active and HealthyBean stays usable. The initialized flag is application demo state, not a universal Spring status bit. The callback is InitializingBean.afterPropertiesSet, not PostConstruct.

## Final observed speech cues

```json
{
  "create": {
    "refresh": 3.56,
    "creates": 4.44,
    "eager": 5.14,
    "check": 7.48
  },
  "failure": {
    "invalid": 8.56,
    "throw": 9.56,
    "wrap": 11.12,
    "rootcause": 11.7,
    "context": 12.7,
    "cannot": 13.14,
    "finish": 13.58,
    "starting": 13.92
  },
  "lazy": {
    "later": 16.68,
    "running": 17.64,
    "active": 19.04
  },
  "corrected": {
    "endpoint": 20.58,
    "new": 21.9,
    "initializes": 24.04
  },
  "proof": {
    "tests": 25.72,
    "three": 26.94,
    "rootcause": 28.46,
    "fix": 29.34,
    "retry": 30.6,
    "complete": 31.55
  }
}
```

Inter900104pxwhiteheadline, only Spring Startup highlightedblue#0866FF,r20,pad18/8. Inter70052pxwhitecaptionsblack82%RGBA,r12,pad26/14. Measured images and signal checks do not establish auditory naturalness or perceived age.
