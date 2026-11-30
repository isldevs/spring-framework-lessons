# YouTube Shorts metadata

## Publication plan

- Approved topic: Field vs constructor
- Publication date: 2026-11-27 (Friday)
- Proposed publication time: 19:00 Asia/Phnom_Penh (UTC+07:00; 12:00 UTC)
- Status: Prepared files only. No upload, scheduling, cover selection or publication performed. Manual approval remains required.

## Title

Field vs Constructor Injection: Make Dependencies Explicit

## Description and hashtags

Field injection can work. So why prefer constructor injection for required dependencies?

Both PaymentService implementations work when Spring manages them. Spring constructs the field-injected service and then sets its gateway. Direct Java construction with new does not run that Spring injection step: the field stays null, and pay fails with NullPointerException.

ConstructorPaymentService takes PaymentGateway explicitly and stores it in a final field. Our code uses Objects.requireNonNull to reject null. The constructor parameter alone does not guarantee a non-null value.

Four real JUnit tests verify both managed services, the direct-new field case, an isolated constructor test and the explicit null guard. The isolated run has no Spring JARs on its runtime classpath. It supplies a fake gateway, checks fake-paid:2500, and verifies exactly one charge with the expected amount.

Verified with Spring Framework 6.2.11 and JUnit 5.12.2. No real payment is processed. Narration is AI-generated.

Official Spring references:
https://docs.spring.io/spring-framework/docs/6.2.11/javadoc-api/org/springframework/beans/factory/annotation/Autowired.html
https://docs.spring.io/spring-framework/reference/6.2/core/beans/dependencies/factory-collaborators.html

#DependencyInjection #SpringFramework #ConstructorInjection #Java #UnitTesting #Shorts #iSLDevs

## Tags (comma-separated)

field injection, constructor injection, Spring Framework, dependency injection, PaymentService, PaymentGateway, Autowired, Java unit testing, test double, Objects.requireNonNull, JUnit 5, Java, iSLDevs

## Pinned comment

Field injection works when Spring manages the instance. A plain new call does not run Spring's field-injection step.

Constructor injection exposes the required argument and makes a fake easy to supply in a unit test. Our Objects.requireNonNull check rejects null; constructor injection by itself does not guarantee non-null.

## Manual thumbnail selection

Where the YouTube app offers a Shorts thumbnail/frame selector, choose the recognizable opening composition from the first second. Confirm that “Field Injection / vs Constructor / Which Is Better?” and its blue highlight remain legible in the displayed crop. Use cover.png only where the upload flow supports a separate image. App controls and automatic choices differ; neither availability nor automatic selection is guaranteed.

## Manual upload confirmation

Confirm publication approval, the proposed time, actual voice listening acceptance and the current AI use control under Attributes (or its current equivalent). Review realistic-sounding synthetic narration separately from the schematic graphics. The description's AI statement does not replace a required native disclosure. Check account eligibility and current policies; technical verification and compatible asset licenses do not guarantee monetization approval. See platform-policy-review.md for fresh official-source evidence.
