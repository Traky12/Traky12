# CASTÚO-SYSTEM — Vector motion guide

## Purpose

The project uses clearer, livelier motion as a reading aid: short signal packets travel documented paths, connected nodes breathe, and key destinations pulse. The movement remains illustrative; it never represents live telemetry, field activity, an approval, a production state or a decision.

## Playback and static fallback

- The SVG files remain self-contained vectors; no script, external font, remote stylesheet or runtime dependency is required.
- The profile READMEs embed a 1280×800 animated GIF (10 s, 10 fps) rather than relying on CSS motion in an SVG image. The diagram source SVG remains unchanged. A static PNG is offered using a reduced-motion picture source and an explicit link; media-query support in the rendered GitHub client remains to be checked.
- Every animation has a stable visual fallback. The diagram must still communicate its full flow when animation is unavailable or disabled.
- `prefers-reduced-motion: reduce` disables continuous motion. Moving particles and flowing dashes are cues only; they are not measurements.
- Logo source files and approved derivatives are excluded from animation and remain unmodified.

## Motion-ready artwork

| Asset | Intended cue | Browser view |
|---|---|---|
| Profile header | Moving evidence signals, brighter node pulses and a breathing halo | [Open SVG](https://raw.githubusercontent.com/Traky12/Traky12/main/assets/brand/profile-header.svg) |
| e3bundle | Signal packets hop across the five verification steps | [Open SVG](https://raw.githubusercontent.com/Traky12/Traky12/main/assets/brand/e3bundle-flow.svg) |
| Agro-edge concept | Two moving network signals, more visible node pulses and a breathing center glow | [Open SVG](https://raw.githubusercontent.com/Traky12/Traky12/main/assets/brand/agro-edge-concept.svg) |
| Governed flow sovereignty | Staged signal packets, pulsing source nodes and a brighter destination pulse | [Open SVG](https://raw.githubusercontent.com/Traky12/Traky12/main/assets/diagrams/governed-flow-sovereignty.svg) |
| Governed orchestration | Animated GIF in README, separate static PNG and original SVG | [English](https://raw.githubusercontent.com/Traky12/Traky12/main/assets/diagrams/castuo-governed-orchestration.svg) · [Spanish](https://raw.githubusercontent.com/Traky12/Traky12/main/assets/diagrams/castuo-governed-orchestration.es.svg) |

## Change review

When changing motion, review both the SVG as a still image and in a browser with animation enabled. Check readability at README display size, contrast, text wrapping and the reduced-motion preference. Keep English and Spanish diagram structure and timing aligned. Update this guide when a visual is added, removed or its cue changes.
