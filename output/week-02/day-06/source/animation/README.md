# Reproduce the animation

Run from the lesson directory with Python3, Pillow and NumPy, plus FFmpeg with libx264. Exact production versions are retained in the lesson verification report.

```sh
python source/animation/render.py
python source/animation/render.py --render-silent
```

The first command generates cover.png, measured style JSON, source scene/crop/opening images and source/evidence/layout-preflight.json. It fails on unsafe glyph bounds, unsafe component boxes, overlap with the dedicated caption region, or a source frame0/cover mismatch. The second repeats preflight, then streams RGB frames directly to FFmpeg at native1080×1920/60FPS. It does not save a large frame sequence.

Input is the finalized ASR/sample-aligned source/timing.json and its exact spoken captions. Font files, font licenses and Inter provenance are under assets/. Inter is rendered with opsz32 and weight900 for headline,700 for captions; DejaVu Sans Mono is used for Java syntax and bean identifiers.

The silent intermediate video-silent.mp4 is H.264/libx264 fast CRF19, BT.709 limited-range yuv420p, and fast-start MP4. The root audio/mux pipeline adds the original generated sound bed and Kokoro narration as AAC. source/evidence/animation-render.command.json and animation-render.result.json record the actual encode command/result.

Scene timing follows actual narration anchors. The qualification example removes card eligibility at21.18s, selects bank at21.43s, and displays the supplied managed reference at25.84s. Card remains registered and primary; exclusion applies only to this qualified injection. Filter then preference is a conceptual constraint summary for this controlled example, not a claim that every Spring resolution path executes in one universal method order.

Source frame0 equals cover.png exactly. Normal lossy differences in the final decoded H.264 frame must be measured separately; no pixel identity is claimed for the encoded result. Narration generation and rendering do not prove auditory naturalness; report its actual review status separately.
