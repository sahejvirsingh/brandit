# 07 — Motion (optional)

Include when the brand appears in video, product UI, social animation, digital
signage or events. Document interactive motion curves, durations, logo builds,
and sound/sonic rules where applicable.

## Questions (one at a time, with a recommendation)
1. Where does the brand move? (UI, social video, ads, logo sting, presentations, events)
   — *Recommend: logo animation + UI transitions + social templates.*
2. Personality in motion: calm/precise, energetic/bouncy, mechanical/technical?
   — *Recommend: derive from personality traits (e.g. "confident, not flashy" → no bounce).*
3. Sound: is there a sonic logo or music style? — *Recommend: skip unless video-heavy.*

## Decisions to record
| Item | Spec to write | Recommended default |
|---|---|---|
| Principles | 3 rules, each with a reason | Purposeful (motion explains change), Quick (never blocks), Consistent |
| Easing | Named curves with cubic-bezier values | Enter `cubic-bezier(0.2, 0, 0, 1)` (ease-out), Exit `cubic-bezier(0.4, 0, 1, 1)` (ease-in), Standard `cubic-bezier(0.4, 0, 0.2, 1)` |
| Durations | Token scale | Micro 100–150 ms, Small UI 200–250 ms, Panels/modals 300–400 ms, Page/hero 500–700 ms; never > 1 s in UI |
| Distance | How far things travel | 8–24 px for UI; scale from 0.96–0.98, never from 0 |
| Logo animation | Build sequence, length, end frame, safe area | 1.5–3 s, ends on static primary logo, holds ≥ 1 s |
| Transitions | Cut, fade, slide, mask — which and when | Fade/slide in UI; brand-shape masks in video |
| Typography in motion | Kinetic type rules | Animate by line or word, never per letter for body text |
| Video | Frame rates, end card, lower thirds, captions | 24/30 fps, branded end card 3–5 s, captions always on |
| Sound | Sonic logo, music mood, voice-over tone | — |
| Accessibility | Reduced motion | Respect `prefers-reduced-motion`: replace movement with opacity or none; no flashing > 3 times/second; autoplay ≤ 5 s or pausable |

## Output snippet
```
### Motion principles
1. **Purposeful** — motion shows where something came from or went. Never decoration alone.
2. **Quick** — UI motion is 100–400 ms. People should never wait for an animation.
3. **Calm** — ease-out to enter, ease-in to leave, no bounce or elastic effects.

| Token | Duration | Curve | Use |
|---|---|---|---|
| motion-fast | 150 ms | cubic-bezier(0.2,0,0,1) | hover, press, toggles |
| motion-base | 250 ms | cubic-bezier(0.2,0,0,1) | menus, tooltips, cards |
| motion-slow | 400 ms | cubic-bezier(0.2,0,0,1) | modals, panels |
```

## Common mistakes
- Adjectives only ("smooth, delightful") with no curves or durations.
- Logo animations that end on a non-standard frame or distort the mark.
- No reduced-motion rule.
- Animating the logo by rearranging its parts in ways the static misuse rules forbid.
