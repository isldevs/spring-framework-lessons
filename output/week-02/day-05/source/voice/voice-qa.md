# Actual narration QA — Field vs constructor

Actual local Kokorov1.0 inference succeeded using male80%am_puck/20%am_fenrir at1.02. Seven original full-scene batches were synthesized; one whole fifth scene was regenerated after the approved seven-word addition. Other fresh segments retained. Model/style hashes and provider/version evidence are retained; model-check.log and dependency-lock-check.json passed. No substituteTTS, slowdown, pitch/time manipulation or individual-word joins.

Clean narration: 36.400916667s,48kHz monoPCM24, SHA256 `c0fdcd3e51dd50986e4710aa82dcab68a0ad43c2bada31e852abeaefdf7e1118`. Speech above−60dB starts0.015125s and ends36.135562s. Peak-1.514414dBFS, RMS-20.286076dBFS, clipped samples0, first/last sample0. Actual−45dB/0.12s source scan has longest pre-hold quiet0.571000s at26.056667–26.627667s. Quiet includes model tails and edit joins; the full2s reading hold is intentional.

pYIN measured2109 voiced frames: F0p10=88.865853Hz,median114.580992Hz,p90=171.677512Hz,variation4.480777semitones. These measurements do not prove human naturalness or perceived age. Actual scene/term G2P text is retained, not auditory pronunciation approval.

Final unprompted faster-whisper small.en int8/beam5/noVAD/wordtimes:83 reference/83 observed normalized words,0 edits,0 WER. This is an actual raw recognition result, not a claim of perfect pronunciation or synchronization. Raw timings remain unchanged and are tied to current WAV. The recognized early Thanks onset34.72s precedes its actual source35.060167s; display starts at the actual source segment. Intermediate ASR word times are approximate20ms windows.

18 coherent caption cues,3–7 words, exact known final synthesis words. Shortest cue0.951s; longest3.0215s. Outer cue edges are exact scene audio edits; internal edges observed ASR next-word onsets. No evenly divided estimated timing or known-input mappings were needed. Hook cue0–2.255583s remains whole. Caption/anchor provenance and actual editing aliases are in alignment-provenance.json. Complete recap is visible32.63s and holds33.060167–35.060167s before Thanks35.060167–36.400917s.

**Listening gate: INCOMPLETE.** No supported auditory review was performed. Naturalness, smoothness, accurate term pronunciation, rhythm/joins and younger-to-middle adult perceived age are unverified. A human should listen to the actual WAV/final mix and approve or regenerate awkward full utterances before publication. Signal, ASR, G2P and F0 checks cannot provide that acceptance. Browser/phone playback is outside this voice-stage review.
