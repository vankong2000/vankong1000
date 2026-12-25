"""Run the repository's original Canvas renderer through the unified OXYGEN CLI.

The 2D source remains authoritative (index.html, details.js, timing.js, rain.js,
draw.js and settings.js). This adapter deliberately orchestrates it rather than
reimplementing or forking its drawing logic.
"""
from __future__ import annotations

import json
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any

REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
RENDER_SCRIPT = REPOSITORY_ROOT / "scripts" / "render.py"
SCENES = ("speed", "rank", "bottle", "grip", "rain", "verdict", "all")


def render_2d(
    scene: str,
    out: str | Path = "renders/2d",
    *,
    width: int = 1920,
    version: int = 3,
    edit: dict[str, Any] | None = None,
    frames: int | None = None,
    python: str | None = None,
) -> dict[str, Any]:
    """Render one original 2D scene or all six to H.264 MP4.

    Requires the same Playwright/Chromium and FFmpeg dependencies as scripts/render.py.
    """
    if scene not in SCENES:
        raise ValueError(f"Unknown 2D scene {scene!r}; choose one of: {', '.join(SCENES)}")
    if width < 320 or width > 7680:
        raise ValueError("width must be between 320 and 7680")
    if version not in (1, 2, 3):
        raise ValueError("version must be 1, 2 or 3")
    if frames is not None and frames < 1:
        raise ValueError("frames must be a positive integer")
    if not RENDER_SCRIPT.is_file():
        raise FileNotFoundError(f"Original 2D renderer not found: {RENDER_SCRIPT}")
    if shutil.which("ffmpeg") is None:
        raise RuntimeError("FFmpeg is required for 2D rendering; install ffmpeg and retry")

    output = Path(out).expanduser().resolve()
    output.mkdir(parents=True, exist_ok=True)
    command = [
        python or sys.executable, str(RENDER_SCRIPT), scene,
        "--width", str(width), "--out", str(output),
        "--version", str(version), "--edit", json.dumps(edit or {}, ensure_ascii=False),
    ]
    if frames is not None:
        command.extend(["--frames", str(frames)])
    completed = subprocess.run(
        command, cwd=REPOSITORY_ROOT, text=True, capture_output=True, check=False
    )
    if completed.returncode:
        raise RuntimeError(
            "2D render failed. Confirm Playwright Chromium is installed.\n"
            + (completed.stderr or completed.stdout)[-6000:]
        )
    names = ("speed", "rank", "bottle", "grip", "rain", "verdict") if scene == "all" else (scene,)
    outputs = [str(output / f"{name}.mp4") for name in names]
    missing = [p for p in outputs if not Path(p).is_file() or Path(p).stat().st_size == 0]
    if missing:
        raise RuntimeError("2D renderer reported success but outputs are missing: " + ", ".join(missing))
    return {
        "ok": True, "engine": "canvas-2d", "scene": scene,
        "fps": 25, "width": width, "height": width * 9 // 16,
        "outputs": outputs, "stdout": completed.stdout.strip(),
    }
