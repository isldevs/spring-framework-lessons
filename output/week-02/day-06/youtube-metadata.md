# YouTube Shorts metadata

## Publication plan

- Approved lesson topic: Multiple implementations
- Publication date: 2026-11-28 (Saturday)
- Proposed publication time: 19:00 Asia/Phnom_Penh (UTC+07:00; 12:00 UTC)
- Status: Publishing copy is based on three actual passing Spring context tests. Perceptual narration acceptance remains UNVERIFIED; this record does not claim a listening review or publication approval. See verification-report.md for the actual rendered-file status and measured media checks. No upload or scheduling occurred.

## Title

Two Beans, One Dependency: @Primary and @Qualifier

## Description and hashtags

CardPaymentGateway and BankPaymentGateway both implement PaymentGateway. A single constructor needs one implementation. Which bean is selected?

Three real Spring context tests verify separate cases: ambiguity without a deciding preference, CardPaymentGateway selected with @Primary, and BankPaymentGateway selected with @Qualifier("bank") even while the card bean remains primary.

@Primary expresses preference among eligible candidates for a single-valued dependency. @Qualifier narrows the candidate set. A primary bean cannot override an explicit qualifier constraint.

The constructor parameter is deliberately named dependency, while the bean IDs are cardGateway and bankGateway. Accidental injection-point name matching does not decide these examples. The tests assert the selected implementation and exact managed reference.

Verified with Spring Framework 6.2.11 and JUnit 5.12.2. No real payment is processed. Narration is AI-generated.

Official Spring references:
https://docs.spring.io/spring-framework/docs/6.2.11/javadoc-api/org/springframework/context/annotation/Primary.html
https://docs.spring.io/spring-framework/docs/6.2.11/javadoc-api/org/springframework/beans/factory/annotation/Qualifier.html
https://docs.spring.io/spring-framework/reference/core/beans/annotation-config/autowired-qualifiers.html

#SpringFramework #DependencyInjection #Primary #Qualifier #Java #Shorts #iSLDevs

## Tags (comma-separated)

Spring Framework, multiple implementations, dependency injection, Primary, Qualifier, PaymentGateway, CardPaymentGateway, BankPaymentGateway, NoUniqueBeanDefinitionException, Spring beans, constructor injection, Java, JUnit, iSLDevs

## Pinned comment

A primary bean does not bypass qualifier constraints.

Our @Qualifier("bank") dependency receives BankPaymentGateway even though CardPaymentGateway remains @Primary. The qualifier narrows eligibility first; the primary preference applies among eligible candidates for a single-valued dependency.

The parameter name matches neither bean ID, and all three context tests assert the actual outcome.

## Manual thumbnail and upload confirmation

When manually uploading the approved video, use the YouTube app's thumbnail/frame selector where offered and choose the recognizable opening composition from the first second. Check that “Two Beans. / One Dependency. / Which Wins?” remains readable, with only “Which Wins?” highlighted blue. Use a separate cover only if that current flow permits it. Controls vary; neither availability nor automatic selection is guaranteed.

Before publication, confirm actual voice listening acceptance, final media QA, publication approval and the proposed date/time. Review the current AI use control under Attributes (or its current equivalent). The description statement does not replace required native disclosure. Check account eligibility and current originality/inauthentic/reused-content notices; licensing or technical tests do not guarantee monetization. See platform-policy-review.md.
