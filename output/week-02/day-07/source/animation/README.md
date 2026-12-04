# Injection unit-test animation

Original lesson-specific native1080×1920 Pillow renderer. It visualizes a recording fake supplied to the actual OrderService constructor, price×quantity calculation, one gateway call, returned receipt and real JUnit assertions. The illustration is ordinary Java code; it does not establish Spring container wiring or proxy behavior. The separate managed-context test is not represented as an isolated-test result.

From the lesson directory:

```sh
python source/animation/render.py
python source/animation/render.py --render-silent
```

The first command creates the cover, style records, scene/opening/crop previews and a measured layout preflight. The second repeats preflight and streams RGB frames directly into FFmpeg/libx264 at60FPS, avoiding large image-sequence intermediates. It writes video-silent.mp4 plus exact command/result/probe evidence. Root production separately muxes the unchanged narration/music mix into the actual final MP4.

Reproduction versions: Python3.12.14,Pillow13.0.0,NumPy2.3.5,FFmpeg7.1.5 with libx264. Requirements are pinned in requirements.txt. Font assets are unmodified InterVariable with SILOFL1.1 and DejaVuSansMono with retained notices; provenance and font hashes remain in assets/. The current headline uses Inter900 at104/100/104px; only Starting Spring is on blue#0866FF, radius20/padding18/8. Captions use Inter700/52px,white,RGBAblack209≈82%,radius12,padding26/14,dynamicwidth≤840,max2lines,center540/1380.

QA API: render_frame(t,data), TEXT_BOUNDS,SHAPE_BOUNDS,CAPTION_LAYOUTS,HEADLINE_ROI,TECHNICAL_ROI. All critical text/shapes are measured and build failure occurs on unsafe text, caption-region intrusion or unsafe shapes. Safearea90..990/250..1520. The source cover equals sourceframe0 before lossy encoding. Headline remains stable0–1s while the actual fake-constructor-argument reference marker moves from1/60s. The same test panel moves into the explanation1–2s; a hook longer than2s remains in the technical introduction and never falls through to the ending.

Narration/visual anchors come from the finalized observed ASR times in source/timing.json. They are editorial cues, not measured Java/Spring execution speed. The complete recap is held for the sample-derived2seconds before Thanks. No benchmark, listening acceptance, phone playback approval or social publication is claimed by this renderer.
