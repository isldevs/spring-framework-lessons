# YouTube Shorts metadata — @PostConstruct

Prepared publishing copy. Three real JUnit tests and the standalone example executed successfully. Actual rendered-file checks and remaining approval are recorded separately in verification-report.md. If auditory review is unavailable, voice naturalness, terminology pronunciation, rhythm and perceived age require manual listening approval; ASR/rendering does not establish them. Preparing these files does not upload, schedule or publish the video.

Approved publication date: **2026-12-02**. Proposed publication time: **19:00 Asia/Phnom_Penh** (12:00 UTC). These locked values remain unchanged despite later production; confirm any actual scheduling action manually.

## Title

When Does @PostConstruct Run in Spring?

## Description with hashtags

Your constructor and @PostConstruct run at different times.

In this setter-injection example, Spring constructs PaymentClient, supplies its Settings dependency, then invokes the Jakarta @PostConstruct callback. The callback validates the injected endpoint before ordinary use.

Three real JUnit tests passed: lifecycle order with the dependency available, invalid configuration causing initialization failure, and plain Java construction without automatic injection or callback execution. A lazy-bean control also shows that this callback does not require every bean to be initialized. The standalone example returned ready:payments.example.test.

Use jakarta.annotation.PostConstruct with modern Spring. This is a callback for the managed bean, not a signal that the entire application is ready. Do not assume transactional proxy advice is active during it. Constructor injection supplies arguments during construction; this animation illustrates setter injection.

Verified with Spring Framework 6.2.11, Jakarta Annotation API 2.1.1 and JUnit 5.12.2. The reserved example.test endpoint is validation data; no payment or network request is sent. Narration is AI-generated.

Official Spring reference:
https://docs.spring.io/spring-framework/reference/core/beans/annotation-config/postconstruct-and-predestroy-annotations.html

#SpringFramework #PostConstruct #BeanLifecycle #Java #DependencyInjection #Shorts #iSLDevs

## Comma-separated tags

Spring Framework, PostConstruct, jakarta.annotation.PostConstruct, bean lifecycle, bean initialization, setter injection, dependency injection, Spring beans, Java, configuration validation, CommonAnnotationBeanPostProcessor, iSLDevs

## Suggested pinned comment

@PostConstruct runs after dependency injection for this managed bean. Other beans can still be lazy or uninitialized, and transactional proxy advice should not be assumed during the callback.

The example uses jakarta.annotation.PostConstruct and setter injection. Constructor injection supplies its arguments during construction. Plain new does not automatically perform Spring injection or invoke the annotation.

## Manual thumbnail selection and publication checks

1. Add the finished vertical MP4 through a supported YouTube Shorts upload flow.
2. Where the native frame/thumbnail selector is offered, select the opening composition: When Does / @PostConstruct / Actually Run?, with @PostConstruct on blue. Do not assume automatic selection.
3. Inspect actual feed/profile crops and small-size readability. Account/app/device controls can differ.
4. Confirm applicable native altered/synthetic-content disclosure controls for the AI narration. The description statement does not replace any required native disclosure.
5. Obtain manual voice listening approval when unavailable, final video review and owner publication approval. Review current originality/reused-content/account notices and retained font/model/music permissions. No monetization or distribution outcome is guaranteed.

Fresh official retrievals and bounded applicability checks appear in platform-policy-review.md. Exact phone-copy fields are also in source/publishing/*.txt. This file authorizes no social upload, scheduling or publication.
