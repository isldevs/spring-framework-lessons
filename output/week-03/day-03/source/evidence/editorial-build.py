#!/usr/bin/env python3
"""Write final phone publishing fields only after real Java proof is present."""
from pathlib import Path
import hashlib,json,re
R=Path(__file__).resolve().parents[2];E=R/'source/evidence'
j=json.loads((E/'java-verification-result.json').read_text())
assert (j['tests_found'],j['tests_succeeded'],j['tests_failed'],j['tests_skipped'])==(3,3,0,0)
assert (j['compile_exit'],j['junit_exit'],j['application_exit'])==(0,0,0)
raw=(E/'java-application.stdout.txt').read_text()
assert 'use result: ready:payments.example.test' in raw
policies=json.loads((E/'policy-official-snapshots.json').read_text());assert len(policies)==6 and all(x['http_status']==200 for x in policies)
fields={
 'title':'When Does @PostConstruct Run in Spring?',
 'description':'''Your constructor and @PostConstruct run at different times.

In this setter-injection example, Spring constructs PaymentClient, supplies its Settings dependency, then invokes the Jakarta @PostConstruct callback. The callback validates the injected endpoint before ordinary use.

Three real JUnit tests passed: lifecycle order with the dependency available, invalid configuration causing initialization failure, and plain Java construction without automatic injection or callback execution. A lazy-bean control also shows that this callback does not require every bean to be initialized. The standalone example returned ready:payments.example.test.

Use jakarta.annotation.PostConstruct with modern Spring. This is a callback for the managed bean, not a signal that the entire application is ready. Do not assume transactional proxy advice is active during it. Constructor injection supplies arguments during construction; this animation illustrates setter injection.

Verified with Spring Framework 6.2.11, Jakarta Annotation API 2.1.1 and JUnit 5.12.2. The reserved example.test endpoint is validation data; no payment or network request is sent. Narration is AI-generated.

Official Spring reference:
https://docs.spring.io/spring-framework/reference/core/beans/annotation-config/postconstruct-and-predestroy-annotations.html

#SpringFramework #PostConstruct #BeanLifecycle #Java #DependencyInjection #Shorts #iSLDevs''',
 'tags':'Spring Framework, PostConstruct, jakarta.annotation.PostConstruct, bean lifecycle, bean initialization, setter injection, dependency injection, Spring beans, Java, configuration validation, CommonAnnotationBeanPostProcessor, iSLDevs',
 'pinned-comment':'''@PostConstruct runs after dependency injection for this managed bean. Other beans can still be lazy or uninitialized, and transactional proxy advice should not be assumed during the callback.

The example uses jakarta.annotation.PostConstruct and setter injection. Constructor injection supplies its arguments during construction. Plain new does not automatically perform Spring injection or invoke the annotation.''',
 'facebook-caption':'''Constructed does not mean initialized. ☕

Follow PaymentClient as Spring constructs it, injects Settings and invokes jakarta.annotation.PostConstruct. The callback validates the endpoint before the client is used.

Three actual JUnit tests passed, covering callback order, invalid configuration and plain Java construction. The example returns ready:payments.example.test without sending a payment or network request.

The timing concerns this managed bean. Other beans can still be uninitialized, and transactional proxy advice is not guaranteed inside the callback.

Narration is AI-generated.

#SpringFramework #PostConstruct #BeanLifecycle #Java #JavaDevelopers #DependencyInjection #iSLDevs'''
}
(R/'source/publishing-fields.json').write_text(json.dumps(fields,indent=2,ensure_ascii=False)+'\n')
P=R/'source/publishing';P.mkdir(exist_ok=True)
for key,name in [('title','youtube-title'),('description','youtube-description'),('tags','youtube-tags'),('pinned-comment','youtube-pinned-comment'),('facebook-caption','facebook-caption')]:
 (P/(name+'.txt')).write_text(fields[key]+'\n')
common='''Prepared publishing copy. Three real JUnit tests and the standalone example executed successfully. Actual rendered-file checks and remaining approval are recorded separately in verification-report.md. If auditory review is unavailable, voice naturalness, terminology pronunciation, rhythm and perceived age require manual listening approval; ASR/rendering does not establish them. Preparing these files does not upload, schedule or publish the video.

Approved publication date: **2026-12-02**. Proposed publication time: **19:00 Asia/Phnom_Penh** (12:00 UTC). These locked values remain unchanged despite later production; confirm any actual scheduling action manually.'''
youtube=f'''# YouTube Shorts metadata — @PostConstruct

{common}

## Title

{fields['title']}

## Description with hashtags

{fields['description']}

## Comma-separated tags

{fields['tags']}

## Suggested pinned comment

{fields['pinned-comment']}

## Manual thumbnail selection and publication checks

1. Add the finished vertical MP4 through a supported YouTube Shorts upload flow.
2. Where the native frame/thumbnail selector is offered, select the opening composition: When Does / @PostConstruct / Actually Run?, with @PostConstruct on blue. Do not assume automatic selection.
3. Inspect actual feed/profile crops and small-size readability. Account/app/device controls can differ.
4. Confirm applicable native altered/synthetic-content disclosure controls for the AI narration. The description statement does not replace any required native disclosure.
5. Obtain manual voice listening approval when unavailable, final video review and owner publication approval. Review current originality/reused-content/account notices and retained font/model/music permissions. No monetization or distribution outcome is guaranteed.

Fresh official retrievals and bounded applicability checks appear in platform-policy-review.md. Exact phone-copy fields are also in source/publishing/*.txt. This file authorizes no social upload, scheduling or publication.
'''
facebook=f'''# Facebook Reels metadata — @PostConstruct

{common}

## Caption with hashtags

{fields['facebook-caption']}

## Manual cover selection and publication checks

1. Add the finished vertical MP4 through the supported Facebook Reel creation flow.
2. Where your current account/app offers a cover selector, select the opening When Does / @PostConstruct / Actually Run? composition or matching cover.png. Inspect the actual crop before confirming; no automatic cover selection is promised.
3. Confirm applicable native AI info/self-disclosure controls for synthetic narration. Caption text does not replace any required native disclosure.
4. Confirm the proposed schedule manually. Obtain owner publication approval and manual voice listening approval if actual auditory review was unavailable.
5. Check current originality/reused-content/account eligibility notices and retained font/model/music permissions. This lesson's own source and teaching do not guarantee monetization or recommendation.

The official Reels tutorial spans Facebook and Instagram; it does not establish identical cover controls for every Facebook device/account. See platform-policy-review.md and source/evidence/policy-official-snapshots.json. Exact phone text is source/publishing/facebook-caption.txt. No upload, scheduling or publication occurs here.
'''
(R/'youtube-metadata.md').write_text(youtube);(R/'facebook-metadata.md').write_text(facebook)
readme=f'''# Reproduce @PostConstruct

Approved topic **@PostConstruct**, theme **Bean Lifecycle**, publication **2026-12-02**, proposed **19:00 Asia/Phnom_Penh** (12:00 UTC). Preserve this locked topic/date/sequence. Internal folder numbering does not belong in public video, audio or metadata. No command here authorizes social upload, scheduling or live-player deployment.

## Curriculum preservation

The requested78_WEEK_OVERVIEW.md was absent from the selected workspace including hidden/ignored paths, available local Git history and the complete current remote master tree. Connected GitHub retrieval returned404. The searched tree was0fee0145d6d09b6336297569d0695356b59a5975, with7040entries and truncated=false. Broad matches were prior search evidence and Spring documentation. No curriculum file was created, edited, renamed or replaced. The explicit locked prompt supplies this lesson's topic/date. See evidence/curriculum-local-check.json and curriculum-remote-check.json. This is not a complete78-week curriculum audit.

## Real Java callback example

From the lesson directory:

```sh
bash source/java/run.sh
```

The project pins Spring/spring-test6.2.11, Jakarta Annotation API2.1.1, JUnit Jupiter5.12.2/platform1.12.2, Micrometer1.15.4 and ECJ3.40 targetingJava17. Actual runtime/compiler versions, commands, dependency checksums and licenses accompany the Java stage. A Java21runtime must not be relabeled a full JDK/javac/Maven/Boot installation. JUnit XML, raw stdout/stderr, captured exceptions and executed source hashes are retained under source/java and source/evidence/java-*.

PaymentClient is a Spring-managed component. Its constructor receives Trace as application-owned instrumentation; its illustrated Settings dependency is absent initially. Spring calls the @Autowired setSettings setter, then the Jakarta @PostConstruct validate callback reads the injected endpoint and checks https plus a host. It records validated=true before normal use. validated and Trace events are demo application state, not universal Spring status flags. The reserved https://payments.example.test endpoint is parsed and validated; no payment or network request occurs.

The focused sequence is:

```text
constructed > injected > post-construct > validated > used
```

Three actual JUnit tests passed with no failures/skips. They assert order/state/dependency identity and callback count, invalid configuration failing initialization with its actual nested cause, and plain new leaving setter injection/callback unapplied. Repeated lookup returns the same initialized singleton without repeating the callback. An unrelated @Lazy bean remains uncreated during target initialization/use and is created only after explicit lookup. This demonstrates that this bean's PostConstruct is not a global application-readiness signal. The standalone PostConstructDemo returned ready:payments.example.test. Exact actual proof is evidence/java-junit.stdout.txt and java-application.stdout.txt, summarized in java-verification-result.json.

Constructor injection supplies arguments during construction; the animation deliberately shows setter injection. Plain Java construction does not automatically execute Spring annotation processing. The example's Spring post-processor invokes the Jakarta callback during the normal initialization path, not after every application bean or after every possible processor/proxy stage. Do not assume transaction proxy advice is active during the callback. No universal absence of advice, complete-lifecycle coverage, benchmark or full-business-correctness claim is made. Official documentation and relevant exact-version framework-source inspection are retained by the Java stage.

## Local Kokoro narration and alignment

Literal synthesis inputs are source/script-input.json. Regenerate only when intended:

```sh
bash source/voice/setup.sh
source/voice/.venv/bin/python source/voice/generate.py --speed 1.02 --hook-speed 1.02 --voice am_puck80_fenrir20
source/voice/.venv/bin/python source/voice/qa.py --asr-model small.en
source/voice/.venv/bin/python source/voice/align.py
```

Follow [voice/README.md](voice/README.md) for the complete environment verification, silence scan and final provenance steps required after regeneration. Generate whole coherent utterances at normal pacing, not isolated-word splices or slowdown to fill runtime. Use final actual ASR windows and sample-derived edges, never uniformly divided estimates. Preserve raw scores/timestamps and any documented technical-term display mappings. Locks/model/style/ASR hashes and license evidence preserve reproducibility without committing binary models, caches or environments.

Actual listening approval is separate. If unavailable, naturalness, terminology pronunciation, rhythm, joins and younger-to-middle-adult perceived age require manual approval. ASR/G2P/pitch/signal analysis, rendering and browser playback do not establish these qualities. The current brief explicitly permits pending manual approval; no auditory acceptance or inferior substitute TTS is invented.

## Visual and original audio production

Install the production Python lock in an environment separate from the voice lock, with the recorded FFmpeg/FFprobe build on PATH:

```sh
python -m pip install -r source/requirements-production.txt
python source/audio/mix.py
python source/animation/render.py --render-silent
python source/mux.py
python source/write-narration-script.py
python source/qa/verify.py
```

Render native1080×1920frames. Sourceframe0 and cover use the complete When Does / @PostConstruct / Actually Run? headline, only @PostConstruct on blue. Meaningful technical background motion starts immediately while the headline remains stable0–1s, then the same technical element transitions1–2s. The spoken hook has its own subtitle band. Exact FPS, font sizes and timing are reported from the finished revision.

Captions use InterBold700–800,48–56px,white,82%black rounded panels,r12,padding26/14,dynamic actual glyph width≤840,max2lines,center540/1380. Pillow textbbox measures the bounds and RGBA alpha_composite produces the panel. Important content stays in90..990/250..1520 above the dedicated caption region. Actual thumbnail-style.json/subtitle-style.json/layout evidence retain the parameters used.

Animate construction, injected settings, annotated callback, endpoint validation/failure and ordinary use. Preserve the setter-injection scope, per-bean readiness boundary and transaction-advice caution. Finish a progressively revealed concrete initialization overview, hold it complete for at least2seconds, then show separately narrated Thanks in the same MP4.

Original NumPy music/effects sit beneath unchanged narration. Measure mix WAV and encoded AAC separately; one does not prove the other. No sampled commercial song or proprietary stock asset. Final FFprobe, full decode, frame/audio timestamps, alignment, safe-area/layout, opening/crops/transitions/recap/ending and audio metrics are in ../verification-report.md. Decoded first-frame similarity allows lossy differences and must not be described as pixel-identical.

## Publishing and frozen packages

source/publishing-fields.json and source/publishing/ contain the exact five phone-copy fields: youtube-title.txt, youtube-description.txt, youtube-tags.txt, youtube-pinned-comment.txt and facebook-caption.txt. They match both platform metadata files and disclose AI narration. The final chat handoff must paste all five in separate copyable blocks as well as supplying downloads.

Six official YouTube/Meta policy pages were fetched on2026-12-09, allHTTP200. Bounded excerpts, response hashes and applicability checks are in source/evidence/policy-*. Full articles are not redistributed. Confirm actual native disclosure/account controls, cover/crops, current originality/reused-content notices and license conditions before publication. No monetization or automatic thumbnail-selection guarantee.

After actual media, reports, sources and review records are frozen:

```sh
python source/deliver.py --packages
python source/deliver.py --finalize
```

The finalizer must independently probe/decode packaged copies, verify master equality, refresh SHA-256 manifests and check ZIP membership/CRC/every-member SHA. Rebuild manifests/ZIPs after any signed file changes. Complete production and separate platform-upload ZIPs live alongside the lesson folder. Actual outcomes belong to the final report/status and delivery audit.

An optional local mobile-player build is not a deployment. A headless play/seek/download check does not establish physical-phone or auditory acceptance. Do not claim a live URL without actual deployment and manual authorization. Repository file/source delivery retains standing authorization; social publication remains manual.
'''
(R/'source/README.md').write_text(readme)
# Assert exact five phone fields are present verbatim in the appropriate metadata.
phone_names={'title':'youtube-title','description':'youtube-description','tags':'youtube-tags','pinned-comment':'youtube-pinned-comment','facebook-caption':'facebook-caption'}
phone={k:(P/(n+'.txt')).read_text()==fields[k]+'\n' for k,n in phone_names.items()}
meta={k:fields[k] in (facebook if k=='facebook-caption' else youtube) for k in fields}
assert all(phone.values()) and all(meta.values())
assert all(fields[k].strip() for k in fields)
numbering=bool(re.search(r'\b(?:week|day|lesson|episode)\s*0?\d+',youtube+'\n'+facebook,re.I));assert not numbering
paths=[R/'youtube-metadata.md',R/'facebook-metadata.md',R/'source/publishing-fields.json']+list(P.glob('*.txt'))
summary={'five_fields_nonempty':True,'field_lengths':{k:len(v) for k,v in fields.items()},'phone_txt_matches':True,'phone_checks':phone,'metadata_contains_exact_fields':True,'metadata_checks':meta,'approved_topic':'@PostConstruct','publication_date':'2026-12-02','proposed_publish_time':'19:00 Asia/Phnom_Penh','public_internal_numbering':False,'actual_technical_verification':'3JUnit tests plus standalone PostConstructDemo; fresh source/evidence/java-*','listening_acceptance':'Not claimed; manual approval when actual listening unavailable','file_sha256':{str(p.relative_to(R)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}}
(E/'publishing-consistency.json').write_text(json.dumps(summary,indent=2)+'\n')
print(json.dumps(summary,indent=2))
