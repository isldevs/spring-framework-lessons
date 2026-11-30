# Reproduction — Field vs constructor

Approved topic: **Field vs constructor**. Publication: **2026-11-27**, proposed **19:00 Asia/Phnom_Penh** (12:00 UTC). Preserve the approved date and sequence; internal curriculum identifiers belong only in production records and directories. Manual publication approval remains required.

## Java verification

Run `bash source/java/run.sh` from the lesson directory. Pinned dependencies are Spring/spring-test 6.2.11, JUnit Jupiter 5.12.2/platform 1.12.2, Micrometer 1.15.4 and ECJ 3.40 targeting Java 17. The actual run used JDK 21.0.13. Eleven JARs have checksum/source/license records.

The actual four tests execute in two separate JUnit JVM runs. Two tests in a JVM with Spring on its classpath verify both managed implementations and the plain-new field failure. Only the managed comparison creates a context; the plain-new case stays outside Spring. Two isolated tests run only pure Java core/test classes plus the standalone JUnit JAR. Their runtime classpath contains no Spring JARs, and `Class.forName("org.springframework.context.ApplicationContext")` is asserted to fail.

PaymentConfig registers a demo PaymentGateway and imports FieldPaymentService and ConstructorPaymentService. Both managed services use the exact same gateway and return demo-paid:2500. Spring sets the field after constructing the field-injected instance. A plain new FieldPaymentService() outside Spring leaves that field null, and pay(2500) throws NullPointerException.

The pure Java ConstructorPaymentService receives a PaymentGateway argument, stores it in a final field and uses Objects.requireNonNull. The explicit guard rejects null; a constructor parameter by itself does not provide that guarantee. The isolated FakeGateway records one call and 2500 cents, while pay returns fake-paid:2500. Its reference is asserted unchanged. No real payment or comprehensive application behavior is claimed.

Raw compilation commands, separate JUnit commands/classpaths, XML, stdout/stderr, proof lines and six tested-source hashes are retained under source/evidence/java-*. Main/core/test compilation and both JUnit runs exited0 with empty stderr. Current source hashes can be checked against the execution record; media validation must not pretend to rerun Java. Official Spring documentation evidence is retained separately.

## Narration and synchronization

Literal inputs are in script-input.json. voice/setup.sh creates the local environment and downloads licensed pinned Kokoro model/style assets; models.sha256 and retained licenses permit reproduction. Use that environment's Python for generate.py, qa.py --asr-model small.en and align.py. Male style is80%am_puck/20%am_fenrir at normal1.02, with coherent scene utterances and brief joins. Actual final clean duration is36.400916667s. The whole fifth scene was regenerated once to add the verified one-call explanation; other fresh utterances were retained. The final unprompted raw ASR is83/83 normalized words,0edits; it is not listening acceptance. Raw unprompted ASR scores/times remain unchanged; any display-only span mapping is documented separately. Captions use observed word spans and sample-derived utterance edges, not evenly divided timing.

Listen to actual generated speech before approving smoothness, pronunciation or perceived age. No such auditory acceptance is claimed here. Virtual environments, downloaded speech models, caches, bytecode and symlinks are excluded; hashes, locks, download scripts, phonemes, source segments and provenance remain.

## Graphics and audio

Install animation/requirements.txt, then run audio_mix.py and render.py --render. The Pillow renderer writes native1080×1920/60FPS frames. FFmpeg exports H.264/AAC48kHz,Rec.709SDR with fast-start metadata. Inter's unmodified OFL asset is selected at weight900 for the heavy white/blue cover and700 for52px captions. Actual cover geometry is recorded in thumbnail-style.json; measured captions in subtitle-style.json.

Source frame0 must equal cover.png before lossy encoding, with every headline word visible and a separate exact-hook caption. The headline stays stable0–1s while the technical background moves;1–2s carries the relevant element into the explanation. The source core and caption rectangles stay withinX90..990/Y250..1520. Code/reference diagrams distinguish Spring-managed field injection from plain new and explicit constructor arguments. Captions use measured textbbox/RGBA white text on rounded82%black panels, padding26/14,radius12,maxwidth840,center540/1380.

Original NumPy music/effects are speech-ducked and normalized in two passes. Run validate.py and report.py for actual encoded evidence. Inspect decoded opening, transitions, captions, recap hold and last frame; complete reports before final source freeze. Run deliver.py only after that freeze to create and verify both platform copies, manifests and ZIPs. Never invent an auditory or phone-playback approval. The prepared local phone player remains unpublished pending manual approval.

## Rebuild

From the lesson directory, run `bash source/rebuild.sh`. This requires free/open-source Java, Python/venv, FFmpeg/FFprobe, curl and network access for pinned setup inputs. It never pushes, uploads, schedules, deploys a preview page or publishes. Before any publication, follow platform-policy-review.md and current manual thumbnail/cover/disclosure controls. A reproducible build does not grant platform approval.
