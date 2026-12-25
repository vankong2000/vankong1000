"""Validated adapter for the original OXYGEN Canvas 2D renderer."""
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
OUTPUT_FPS = 60


def render_2d(
    scene: str,
    out: str | Path = "renders/2d",
    *,
    width: int = 1920,
    version: int = 3,
    edit: dict[str, Any] | None = None,
    frames: int | None = None,
    fps: int = OUTPUT_FPS,
    python: str | None = None,
) -> dict[str, Any]:
    """Render original hand-authored 2D cartoon scenes with motion-interpolated MP4 output."""
    if scene not in SCENES:
        raise ValueError(f"Unknown 2D scene {scene!r}; choose one of: {', '.join(SCENES)}")
    if width < 320 or width > 7680:
        raise ValueError("width must be between 320 and 7680")
    if version not in (1, 2, 3):
        raise ValueError("version must be 1, 2 or 3")
    if fps not in (25, 30, 50, 60):
        raise ValueError("fps must be 25, 30, 50 or 60")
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
        "--version", str(version), "--fps", str(fps),
        "--edit", json.dumps(edit or {}, ensure_ascii=False),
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
        "ok": True, "engine": "canvas-2d-cartoon", "scene": scene,
        "fps": fps, "width": width, "height": width * 9 // 16,
        "outputs": outputs, "stdout": completed.stdout.strip(),
    }
