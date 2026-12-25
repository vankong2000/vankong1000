# Automatic speech-to-mouth workflow

Install optional local transcription support with: python -m pip install faster-whisper

Install Rhubarb Lip Sync separately and ensure rhubarb is on PATH. Run:

oxygen-forge lipsync-auto projects/Episode01/audio/dialogue.wav --out projects/Episode01/audio/rhubarb.json --model small

The command writes transcript.json, rhubarb-dialog.txt, and rhubarb.json. Blender imports Rhubarb cues during rendering. For noisy audio, unusual accents, or overlapping speakers, inspect transcript and timing before export. Processing is local-first; the Whisper model may download on first use.
