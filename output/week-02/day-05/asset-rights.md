# Asset rights — Field vs constructor

This record separates input rights from technical media QA and perceptual narration acceptance.

| Input | Origin and retained evidence |
| --- | --- |
| English script and publishing text | Original explanation of managed field injection, plain Java construction, explicit constructor arguments, a fake gateway and verified test behavior. Literal source/script-input.json and platform copy are retained. No creator transcript is copied. |
| Cover and motion graphics | Original Pillow typography, annotated Java snippets, object/reference flow and lesson-specific scene composition. Existing project drawing helpers are reused transparently; no imported creator thumbnail, stock portrait or stock footage. |
| Captions | Original segmentation of final speech, rendered with measured Inter glyph bounds and RGBA rounded backgrounds. subtitle-style.json and alignment provenance retain the actual settings. |
| Background music and effects | Original Python/NumPy waveform synthesis in source/animation/audio_mix.py. No sampled commercial song, stock recording or paid audio API. |
| Male English AI narration | Local Kokoro v1.0 male styles am_puck/am_fenrir. Apache-2.0 model/style distribution evidence, model card, voice table and license are under source/voice/licenses/. Model/style hashes and setup scripts are retained. |
| Inference and alignment | kokoro-onnx and open-source Whisper/faster-whisper tooling; applicable MIT license evidence and pinned requirements are retained. |
| Inter Variable font | Unmodified SIL Open Font License font. source/assets/Inter-OFL.txt and inter-provenance.json retain the source commit/hash. Runtime weight/optical-size selection does not alter the distributed font. |
| DejaVu Sans Mono | Code font under retained Bitstream Vera/DejaVu permission terms in source/assets/DejaVu-LICENSE.txt. |
| Spring and Micrometer | Pinned test dependencies under Apache-2.0, with notices/licenses under source/java/licenses/. |
| ECJ and JUnit tooling | ECJ EPL-2.0 and bundled JUnit/dependency notices retained under source/java/licenses/. |

Python, Pillow, NumPy, SciPy, Java/Spring, local Kokoro/Whisper and FFmpeg/FFprobe are free/open-source production tools. Retained software/model/font licenses permit commercial use subject to their terms. No paid API or proprietary stock asset is used. The requested white/blue creative direction does not imply Meta endorsement or copying another creator's artwork.

The voice is synthetic, not a human recording or a named person's imitation. Perceived young-to-middle adult male age, smoothness, pronunciation and final delivery still require actual listening acceptance. Automated ASR/G2P/pitch/signal measurements cannot provide that acceptance. See platform-policy-review.md for disclosure/account checks. Licensing and originality records do not guarantee monetization approval.
