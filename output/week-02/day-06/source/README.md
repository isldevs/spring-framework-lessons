# Reproduction — Multiple implementations

Approved exact topic **Multiple implementations**, publication **2026-11-28**, proposed **19:00 Asia/Phnom_Penh** (12:00UTC). Preserve this date despite later production. Internal curriculum numbers belong only in folder/production records, not public media or publishing copy.

## Current checkpoint

The actual technical core and a local narration candidate are available. Production is **INCOMPLETE pending actual listening acceptance**. No finished MP4, new thumbnail, animation/audio-mix export, storyboard, platform upload package or live-preview deployment is claimed here. Do not infer completed work from reserved filenames or the requested creative direction. No rendering/build script is referenced until it actually exists.

## Real Java verification

From the lesson directory run:

```sh
bash source/java/run.sh
```

The actual stack is Spring/spring-test6.2.11,JUnitJupiter5.12.2/platform1.12.2,Micrometer1.15.4 and ECJ3.40 targetingJava17 on the captured Java21.0.13 runtime. This is not a claim that a full JDK/Maven/Boot toolchain is installed. Eleven pinned JARs have published-checksum,source and license records. Three actual JUnit methods compile and execute; there are zero failures/skips. The deliberately failing ambiguous refresh produces an expected Spring WARN on stderr; compiler stderr is empty.

CardPaymentGateway and BankPaymentGateway implement PaymentGateway. Configs.Ambiguous imports OrderService and two eligible implementations without a primary preference. Required constructor injection fails refresh with UnsatisfiedDependencyException/rootNoUniqueBeanDefinitionException and two candidates. Configs.Preferred supplies the card bean as @Primary, and OrderService receives that exact CardPaymentGateway instance. Configs.Narrowed imports QualifiedOrderService(@Qualifier("bank") PaymentGateway dependency); the bank instance is selected even while the card definition remains primary.

Bean IDs are cardGateway/bankGateway; semantic qualifier labels are card/bank. Reflection checks the preserved parameter name dependency, which matches neither bean ID. Separate fresh contexts avoid conflating the examples. Tests assert startup state, candidate definitions, selected class/id and exact managed reference. These are single-valued constructor-dependency cases, not a universal name-only/type-only resolution algorithm or full business-behavior test. No real payment or standalone application/main execution is claimed.

Raw commands/stdout/stderr/XML,seven tested-source hashes and dependency records remain in source/evidence/java-*. Four official Spring pages and eight claim excerpts are retained. Exact6.2.11 Primary/Qualifier APIs are version-pinned. The attempted versioned6.2 reference URLs returned404; the recorded official unversioned current references returned200 and are explicitly not represented as pinned6.2 pages.

## Local voice and alignment

Literal final synthesis inputs live in script-input.json. Use the retained source/voice/setup.sh and its environment's Python for generate.py and qa.py --asr-model small.en. Example commands from the lesson directory:

```sh
bash source/voice/setup.sh
source/voice/.venv/bin/python source/voice/generate.py --speed 1.02 --hook-speed 1.02 --voice am_puck80_fenrir20
source/voice/.venv/bin/python source/voice/qa.py --asr-model small.en
source/voice/.venv/bin/python source/voice/align.py
```

The present voice/align.py and voice README describe final caption derivation. Observed ASR word windows and sample-derived utterance edges supply synchronization; raw transcript/error score/times remain distinct from any known-input display mapping. No evenly divided estimates or invented listening approval. The local male style is80%am_puck/20%am_fenrir at normal1.02, coherent scene utterances,brief joins and a completed-recap reading hold before Thanks. A whole scene was regenerated to add the useful parameter-name explanation without slowing speech to fill time. Actual final clean narration is36.963208s,82words,18cues. Unprompted small.en recognizes82/82normalized words with0edits and no display mappings; the whole hook is0–1.884792s. The completed-recap hold is33.622458–35.622458s before Thanks. Current-WAV hash and raw ASR records remain retained; this recognition result is not listening acceptance.

Model binaries, virtual environments, caches, bytecode and symlinks are excluded from repository delivery; setup scripts, dependency locks,model/style/ASR hashes,phonemes,segments and licenses preserve reproduction. Actual voice smoothness,pronunciation and perceived age require listening review. ASR/G2P/pitch/signal analysis cannot certify them. Root will provide the concrete audio for human review before design/export proceeds.

## Publishing and reserved design

Draft youtube-metadata.md/facebook-metadata.md and source/publishing-fields.json use the actual verified selection cases and disclose AI narration. The requested future cover is Two Beans. / One Dependency. / Which Wins?, with only Which Wins? highlighted blue. No new graphic/render/export result is represented as complete here. Before publication, actual final video QA,voice acceptance,manual cover/frame selection,native AI disclosure/account controls and owner approval remain required. Review platform-policy-review.md and current app notices; no monetization or automatic thumbnail-selection approval is guaranteed. No social upload,scheduling or live-player deployment is performed.
