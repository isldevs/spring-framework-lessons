# Multiple implementations — timed storyboard

Approved publication: 2026-11-28, proposed 19:00 Asia/Phnom_Penh. Public media contains no internal curriculum numbering. Native1080×1920,60FPS; 2218frames/36.966667s export target follows the actual36.963208s narration. All technical cues below are observed speech/edit anchors, not Spring runtime measurements.

| Time | Narration / purpose | Progressive mechanism animation |
|---|---|---|
| 0.000–1.965 | “Two matching beans. Which one wins?” | Source frame0 is the complete separate cover composition: Two Beans. / One Dependency. / Which Wins? Only Which Wins? has a blue rounded highlight. CardPaymentGateway and BankPaymentGateway registrations both connect to PaymentGateway dependency. White request/reference carriers move immediately while headline stays stable0–1s. From1–2s the exact technical diagram travels upward into the explanation; the headline dissolves without any black frame. Separate spoken hook caption stays in its reserved band. |
| 1.965–9.631 | Two implementations; one requested interface; no bean-name tie-breaker. | Both real implementation types and IDs cardGateway/bankGateway are visible. Interface claim appears at3.82s; OrderService(PaymentGateway dependency) appears at5.96s. Parameter dependency is highlighted at6.80s so neither bean ID can accidentally decide the example. |
| 9.631–14.778 | No deciding rule; startup failure. | Two compatible candidates flow toward a single OrderService constructor. At11.86s the constructor is marked ambiguous. At13.70s the actual deepest cause NoUniqueBeanDefinitionException is displayed. The test also captures the wrapping UnsatisfiedDependencyException in retained Java evidence. |
| 14.778–20.272 | Separate unqualified scenario; @Primary preference. | A fresh context has the same two compatible, eligible candidates. At15.10s @Primary marks card; its selection path animates to OrderService. At15.88s the supplied CardPaymentGateway is shown; at18.64s the single-valued injection qualification is reinforced. Bank remains registered and eligible. |
| 20.272–26.965 | Separate qualified scenario; narrowing comes before eligible preference. | @Qualifier("bank") is attached to the PaymentGateway constructor requirement. At21.18s the card candidate is crossed out for this injection while its @Primary marker remains visible. Bank is eligible and selected. At25.84s the supplied BankPaymentGateway and the fact that card remains registered/primary are explicit. This controlled example does not claim a universal framework method execution order. |
| 26.965–35.622 | Three real context tests and a concrete recap. | Display actual outcomes: expected ambiguity failure; primary selects CardPaymentGateway; qualifier selects BankPaymentGateway;3JUnit tests pass. At31.26s the recap begins with the requested interface/constructor parameter, then qualifier eligibility, then selection among eligible beans, then the Bank reference entering the constructor. Complete overview at33.05s; full reading hold33.622458–35.622458. |
| 35.622–36.967 | “Thanks for watching.” | A short clean thank-you card follows the completed recap hold. Matching final spoken caption appears independently in the dedicated caption band. |

## Layout and caption implementation

- Critical safe area X90..990,Y250..1520; noncaption content stays aboveY1290.
- Dedicated caption region X90..990,Y1295..1505; caption center540,1380.
- Inter900 headline104/100/104px. White#FFFFFF, navy#090F20. Blue#0866FF highlight radius20 and padding18horizontal/8vertical.
- Captions: exact finalized spoken words,18real ASR/sample-aligned cues; Inter70052px, white on RGBAblack209/255≈82%, rounded12px, padding26horizontal/14vertical, measured dynamic width≤840px, maximum2lines. No evenly divided timestamps.
- Component purple, dependency flow cyan, successful selection Spring green, ambiguity red. Original Pillow/NumPy visuals only.
- Renderer measures textbbox and box boundaries, checks safe area/caption overlap, and compares sourceframe0 with cover before streaming the encode.
- Audio naturalness/listening acceptance remains unverified unless separately recorded. This storyboard does not claim a listening or video playback review.

Reproduce graphics with `python source/animation/render.py`; stream silent encoded video with `python source/animation/render.py --render-silent`. Root audio/mux pipeline supplies the final AAC mix and MP4.
