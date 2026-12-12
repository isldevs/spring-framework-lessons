# YouTube Shorts metadata — Initialization failure

Approved topic: **Initialization failure**  
Theme: **Bean Lifecycle**  
Proposed publication: **2026-12-03, 19:00 Asia/Phnom_Penh (12:00 UTC)**  
Status: prepared for manual publication; no upload, scheduling or publication performed.

## Title

One Failed Bean Can Stop Spring Startup

## Description with hashtags

An initialization exception can abort Spring context refresh.

Our non-lazy ConfigValidator singleton checks required configuration in InitializingBean.afterPropertiesSet(). An HTTP endpoint is rejected with IllegalStateException. Spring reports BeanCreationException with that root cause, and eager refresh fails.

Three real JUnit context tests passed: invalid eager initialization, corrected configuration in a separate new context, and deferred lazy initialization. The corrected context returned ready:api.example.test.

The lazy case shows the boundary: refresh succeeds first, then getBean triggers the failure. That context stays active and its HealthyBean still returns healthy. This startup result does not mean every later bean creation failure shuts down an active application.

Inspect the original cause, fix the configuration and start a new context. This example validates a reserved example.test endpoint; it sends no external request.

Verified with Spring Framework 6.2.11 and JUnit 5.12.2. Narration is AI-generated.

Official Spring references:
https://docs.spring.io/spring-framework/reference/core/beans.html
https://docs.spring.io/spring-framework/reference/core/beans/dependencies/factory-lazy-init.html

#SpringFramework #BeanLifecycle #BeanCreationException #Java #DependencyInjection #Shorts #iSLDevs

## Comma-separated tags

Spring Framework, initialization failure, BeanCreationException, InitializingBean, afterPropertiesSet, bean lifecycle, eager singleton, lazy initialization, ApplicationContext, context refresh, Java, configuration validation, iSLDevs

## Suggested pinned comment

The useful clue is the original cause: our initialization callback rejects invalid configuration, and eager context refresh fails.

The corrected example starts a separate new context. The lazy example fails on later lookup while its context and healthy bean remain usable. These are different creation timings. Do not assume every runtime bean failure shuts down the application.

## Manual thumbnail selection and publication checks

1. Add the finished vertical MP4 through a supported YouTube Shorts upload flow.
2. Where the native frame/thumbnail selector is offered, select the opening One Failed Bean / Can Stop / Spring Startup composition, with Spring Startup on blue. Do not assume automatic selection.
3. Inspect actual feed/profile crops and small-size readability. Account/app/device controls can differ.
4. Confirm applicable native altered/synthetic-content disclosure controls for AI narration. A description statement does not replace any required native control.
5. Obtain owner publication approval, final video review and manual voice listening approval when actual listening was unavailable. Check current originality/reused-content/account notices and retained font/model/music conditions. No monetization or recommendation outcome is guaranteed.

Fresh official retrievals and bounded applicability checks are in platform-policy-review.md. Exact phone-copy fields are in source/publishing/*.txt. This file authorizes no social upload, scheduling or publication.
