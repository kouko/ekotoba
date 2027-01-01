# ComfyUI package

1. Install the custom nodes listed in manifest.json at the pinned commits.
2. Download each model file from its manifest source, verify the hash, and
   place it where ComfyUI expects that model type. Models are not bundled.
3. Run: `python run.py --prompt "..." --seed 123`
4. Outputs and sidecar JSON files are written beside this README.

The local ComfyUI server has no authentication. Do not expose it beyond
this machine.
