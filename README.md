# NEXUS CLIENT

A modular Minecraft Bedrock add-on project.

## Current baseline
- Version: 0.2.0
- Behavior pack: `NEXUS_BP/`
- Resource pack: `NEXUS_RP/`
- Visual direction: minimalist cosmic — black background and subtle white stars.

## Visual iteration
The resource pack replaces Bedrock's six-face panorama using:
`textures/ui/panorama_0.png` through `panorama_5.png`.

Next target: make the starfield feel more expansive and distant without introducing planets, nebulae, colored glows, or other visual clutter.

## Motion
Panorama motion is handled by Minecraft's own panorama renderer, not by animation inside the PNGs. In Bedrock, enable **Settings → Video → Screen Animations** to allow panorama scrolling. Resource-pack panoramas can also reverse the scrolling direction by default.

## Project policy
This repository is the project source of truth. Keep changes small, testable, and compatible with the current Bedrock add-on structure. Preserve the existing behavior pack while iterating on visuals.
