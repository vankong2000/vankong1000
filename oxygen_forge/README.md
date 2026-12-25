# OXYGEN Forge

OXYGEN Forge is a modular foundation for producing stylized 3D animated story videos. The repository keeps the original project intact and adds this isolated engine package.

## Requirements
- Python 3.10+
- Blender 3.6+ for scene generation (install separately)
- FFmpeg/ffprobe for encoding and media inspection (install separately)

## Install

```bash
python -m pip install -e ./oxygen_forge
oxygen-forge doctor
oxygen-forge new-project --name MyEpisode --out projects
oxygen-forge validate projects/MyEpisode
```

## Implemented modules
- Project scaffolding and validation; deterministic character parameter presets.
- Frame timeline utilities and reusable action-clip definitions.
- Shot planner with contiguous frame ranges; camera framing presets.
- JSON environment registry; SRT subtitle writer; FFmpeg audio/video helpers.
- Blender proof-of-concept scene builder and FFprobe-based output checks.
- GitHub Actions Python test workflow.

## Important scope boundary
This is a working modular foundation, not a finished one-click studio. A production-ready character mesh library, full humanoid rig/IK, facial rig and lip-sync, procedural environment catalog, shot-by-shot animation authoring, render farm, and final reference-matched episode still require implementation and Blender runtime validation. Blender and FFmpeg are external applications and are not installed into a GitHub repository by committing code.

See [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) and [docs/ROADMAP.md](docs/ROADMAP.md).
