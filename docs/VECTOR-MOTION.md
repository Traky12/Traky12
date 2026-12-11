# CASTÚO-SYSTEM — Vector motion guide

## Purpose

The project uses clearer, livelier motion as a reading aid: short signal packets travel documented paths, connected nodes breathe, and key destinations pulse. The movement remains illustrative; it never represents live telemetry, field activity, an approval, a production state or a decision.

## Playback and static fallback

- The SVG files remain self-contained vectors; no script, external font, remote stylesheet or runtime dependency is required.
- The profile READMEs embed a 1280×800 animated GIF (10 s, 10 fps) rather than relying on CSS motion in an SVG image. The diagram source SVG remains unchanged. A static PNG is offered using a reduced-motion picture source and an explicit link; the picture source was retained in GitHub Preview; actual preference switching remains to be checked.
- Every animation has a stable visual fallback. The diagram must still communicate its full flow when animation is unavailable or disabled.
- The SVG CSS and README picture source request reduced motion when supported; the explicit PNG link is the fallback when a client does not honor that preference. Moving particles and flowing dashes are cues only; they are not measurements.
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

## Offline verification (no Actions required)

From the repository root, with Python 3 and Pillow available, run:

```bash
python3 scripts/verify_profile_motion.py --self-test
python3 scripts/verify_profile_motion.py
```

The verifier checks the [partial SHA-256 manifest](evidence/profile-motion-20261211-sha256.json), both README embed contracts, static PNGs and 100 distinct 100 ms GIF frames per language. It fails closed on missing, unexpected, duplicate, altered or symlinked manifest files. This is a bounded local artifact check, not CI, Gitleaks, independent review, signature verification or WCAG certification. For re-rendering, use `python3 scripts/render_profile_motion.py --output <new-local-directory>` with Pillow, svgpathtools, Inkscape and FFmpeg installed. Review new files and refresh the manifest before promotion; tool versions can change rendered bytes.
