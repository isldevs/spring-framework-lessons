#!/usr/bin/env python3
"""Export the literal final narration and exact edit windows, without estimating speech."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[1]
t=json.loads((R/'source/timing.json').read_text())
s=json.loads((R/'source/script-input.json').read_text())
assert hashlib.sha256((R/'narration.wav').read_bytes()).hexdigest()==t['narration_sha256']
assert s['phrases']==[p['text'] for p in t['phrases']]
words=sum(len(p.split()) for p in s['phrases'])
out=['# Initialization failure — narration script','',f'Literal final synthesis inputs: {words} whitespace words. Local Kokoro v1.0, male 80% am_puck / 20% am_fenrir, normal speed 1.02. Clean narration {t["duration"]:.9f}s,48kHz mono PCM24. Actual listening approval remains pending.','',f'Final WAV SHA-256: `{t["narration_sha256"]}`.','']
for p in t['phrases']:
    out.extend([f'{p["start"]:.6f}–{p["end"]:.6f}s','','```text',p['text'],'```',''])
out.extend([f'Completed recap reading hold {t["recap_hold_start"]:.6f}–{t["recap_hold_end"]:.6f}s, followed by Thanks. These are exact synthesis edit boundaries, not Spring runtime measurements. Short captions and edit cues use observed ASR windows in source/timing.json.',''])
(R/'narration-script.md').write_text('\n'.join(out))
print(f'Exported final script: {words}words, {t["duration"]:.9f}s, hold {t["recap_hold_start"]}–{t["recap_hold_end"]}s.')
