# Reproduce the bean-initialization animation

From the lesson directory:

```sh
python source/animation/render.py
python source/animation/render.py --render-silent
```

The first command creates cover.png, style JSON, timed storyboard, source previews, crop checks and measured layout evidence. The second streams native1080×1920/60FPS RGB frames to FFmpeg/libx264, retaining command, actual FFprobe and before/after source-input hashes. It writes video-silent.mp4 for the root mux step, not a completed soundtrack. No large intermediate frame sequence is saved.

Install the pinned Pillow13.0.0 and NumPy2.3.5 dependencies from requirements.txt and use FFmpeg with libx264. Retained unmodified Inter Variable/OFL and DejaVu notices live in assets/. The Inter font uses optical-size32 and weight900 for the104px cover, weight700/52px for RGBA white-on-black82% captions. Caption measurements use textbbox and dynamic rounded panels, with no font shrink to hide overflow.

API: render_frame(t, timing), with globals TEXT_BOUNDS, SHAPE_BOUNDS, CAPTION_LAYOUTS, HEADLINE_ROI and TECHNICAL_ROI. Actual timing comes from source/timing.json's local ASR/sample edges; the renderer does not divide narration into uniform estimated windows. Preflight fails on unsafe text/shapes or dedicated caption-region overlap.

The persistent object card illustrates only LifecycleBean's repository and initialized application fields. Trace was already constructor supplied. Setter population is this example, not all dependency-injection timing. InitializingBean.afterPropertiesSet checks the repository and sets the demo flag. The observing BeanPostProcessor returns the original object in this example, so wrapping/proxy creation is not implied. Separate constructor and lazy controls show the verified timing qualifications. The six-step initialization overview is intentionally not an exhaustive lifecycle/destruction/Aware-callback diagram.

Source frame0 equals the separate cover composition. All headline words remain visible/stable0–1s while the construction marker moves from1/60s;1–2s transforms the same object card into the explanation. A separate caption band aroundY1380 stays clear of technical content. The completed overview is held for2seconds before Thanks, using the stored final narration timings.

These sources do not claim auditory naturalness or pronunciation acceptance. They do not upload, publish or schedule anything. Inspect final encoded evidence and use the root verification report for actual delivery status.
