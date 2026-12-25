# Reference 21 — source and inspection status

- Source repository: `vankong2000/vankong` (read-only; do not commit changes there).
- Exact source path: `فيديو مرجعي21` (no filename extension).
- Git object size: 5,146,772 bytes.
- The source blob has the same Git blob SHA as `assets/preview.gif` in the source repository, so it is an animated GIF, not an MP4.
- The earlier MP4-only reference-analysis workflow did not include this file. It analyzed only references 1–3.
- This repository now contains a separate GitHub Actions workflow, `.github/workflows/oxygen-reference-21.yml`, which downloads this exact source object read-only, records FFprobe metadata, samples 16 moments, and uploads a contact-sheet artifact.
- Do not claim the visual analysis is complete until that workflow has run successfully and its contact sheet has been reviewed.
