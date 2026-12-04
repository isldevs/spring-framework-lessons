# YouTube Shorts metadata — Injection unit tests

Prepared publishing copy. Actual Java verification is complete: two isolated tests and one separate managed-context test passed. Final export and auditory acceptance status are recorded in verification-report.md. Naturalness, terminology pronunciation and perceived age remain UNVERIFIED through listening; successful ASR or rendering does not establish them. No upload, scheduling or publication is performed by preparing these files.

Approved publication date: **2026-11-29**. Proposed publication time: **19:00 Asia/Phnom_Penh** (12:00 UTC). The approved date remains unchanged despite later production; the owner must confirm any actual scheduling action.

## Title

Test Spring Services Without Starting Spring

## Description with hashtags

Constructor injection lets an isolated unit test supply its own PaymentGateway. Our OrderService calculates the total, calls a recording fake, and returns a result that JUnit can assert.

The example orders two items at 1,250 cents each. Assertions check order:fake-paid:2500, exactly one gateway call, the 2,500-cent amount, and the exact fake reference. A second isolated test rejects quantity zero before calling the gateway.

Both isolated JUnit tests run without Spring JARs on their runtime classpath, and assert that ApplicationContext is unavailable. A separate supplementary context test confirms that the same plain Java service can be Spring-managed; it is not part of the isolated run.

Unit tests verify this calculation and delegation. They do not establish Spring container wiring or proxy behavior. Use appropriate integration tests for those concerns. No performance benchmark or real payment is claimed.

Verified with JUnit 5.12.2; the separate managed example uses Spring Framework 6.2.11. Narration is AI-generated.

Official Spring unit-testing guidance:
https://docs.spring.io/spring-framework/reference/testing/unit.html

#SpringFramework #UnitTesting #JUnit #DependencyInjection #Java #Shorts #iSLDevs

## Comma-separated tags

Spring Framework, injection unit tests, unit testing, JUnit 5, constructor injection, dependency injection, test double, recording fake, OrderService, PaymentGateway, isolated tests, Java testing, Spring services, iSLDevs

## Suggested pinned comment

The unit test supplies the dependency through ordinary Java: new OrderService(fake).

We assert the returned result, one gateway call, and 2,500 cents. The isolated test runtime has no Spring JARs; a separate context test covers the managed example.

Passing isolated tests verifies the exercised logic and interactions. It does not prove Spring wiring or proxy behavior.

## Manual thumbnail selection and publication checks

1. Add the finished vertical MP4 in the YouTube app or another supported Shorts upload flow.
2. Where the native thumbnail/frame selector is offered, choose the opening composition showing Test Spring / Services Without / Starting Spring. The final phrase is highlighted blue. Do not assume YouTube chooses it automatically.
3. Inspect the actual feed/profile crop and readability before confirming. Available controls can differ by account, app and device.
4. Confirm the current native AI-content disclosure control for the synthetic narration. The description's AI statement does not replace any required upload disclosure.
5. Obtain actual listening acceptance and owner publication approval, and review current originality/reused-content/account notices and the retained font/model/music rights. No monetization or distribution approval is guaranteed.

Official policy references and bounded retrieval evidence are listed in platform-policy-review.md. The exact title/description/tags/pinned-comment fields are also source/publishing/*.txt for phone copying. No social upload or publication is authorized by this metadata file.
