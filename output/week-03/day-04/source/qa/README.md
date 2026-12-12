# Objective media QA — Initialization failure

Run from the lesson root only after the final narration, alignment, renderer and mux are frozen:

```sh
python source/qa/precheck-java-evidence.py
python source/qa/verify.py
python source/mobile-preview/build.py qa/mobile-player
node source/qa/browser-player.mjs
python source/qa/extra-samples.py
```

The Java-evidence precheck executes the verifier's current raw-log/XML/source/dependency/document/stack assertions. It does not rerun the Java tests or establish any media result. The main verifier measures the actual final MP4, checks all video/audio timestamps, decodes the file, checks cover SSIM and sampled source layout, and verifies the literal caption script against retained observed ASR windows. Display mappings permit only indexed, identical-letter word-boundary changes; semantic substitutions are rejected.

The browser test requires Node24 or newer, Playwright1.62.1 and `/usr/bin/chromium`. Exact installed versions and license records are retained; use `npm install` in this directory to recreate the pinned Playwright package if needed. Check that port8767 is free first. The test starts an ephemeral localhost-only server, actually plays and seeks the final file at390×844, downloads it and compares its SHA-256, then closes the server. No Site or social publication is performed.

Run the browser test after the CPU-heavy FFmpeg/source checks. Frame-drop counters from this short functional probe are not a smoothness benchmark or physical-phone test. The extra sample script extracts actual encoded callback, exception, failed-refresh, lazy-active, corrected-context, proof and recap stills plus opening/cut contacts for bounded root visual inspection.

Image, waveform, ASR, codec and browser checks do not establish auditory naturalness, pronunciation, perceived voice age or subjective mix quality. Manual listening approval remains pending when listening is unavailable, as permitted by this lesson brief. The root records only the images actually inspected in `qa/visual-review.json`; no every-frame watch is inferred.
