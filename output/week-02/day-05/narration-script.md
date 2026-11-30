# Narration script — Field vs constructor

Approved topic: **Field vs constructor**. Publication: **2026-11-27**, proposed **19:00 Asia/Phnom_Penh** (12:00 UTC). Date and sequence are unchanged. No public week/day/episode numbering.

Original final synthesis input: **83 whitespace words**. Actual clean narration: **36.400916667 seconds**,48kHz monoPCM24. Local Kokoro male80%am_puck/20%am_fenrir,normal1.02 in seven coherent scene utterances. The whole fifth scene was regenerated once to add the verified fake-call explanation. Ordinary joins are0.08s; full recap reading hold2s precedes the separate spoken Thanks. No speech slowdown, pitch shifting, time stretching or isolated-word splicing.

**0.000000–2.255583s**

This service hides a required dependency.

**2.335583–7.522250s**

Field injection works in Spring. Spring constructs the service, then sets its gateway.

**7.602250–12.018500s**

Use new outside Spring, and that field stays null. Calling pay then fails.

**12.098500–18.669000s**

Constructor injection makes the gateway explicit. Our null check rejects null; constructors alone don't.

**18.749000–26.528125s**

In a unit test, pass a fake gateway directly. No Spring context is needed. The fake records exactly one payment call.

**26.608125–33.060167s**

Both managed versions pass. The isolated test passes too. Make required dependencies visible.

**35.060167–36.150917s**

Thanks for watching.

Clean WAV SHA-256: `c0fdcd3e51dd50986e4710aa82dcab68a0ad43c2bada31e852abeaefdf7e1118`. Final unprompted small.en ASR: 83 expected/83 observed words,0 edits,raw normalized WER0.0000%. No caption display mappings were required. Raw recognition and word times remain unchanged. Actual auditory naturalness, smoothness, pronunciation and perceived young-to-middle adult age are **UNVERIFIED**; production remains incomplete for that essential listening criterion.
