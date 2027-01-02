"""Submit workflow-api.json to a local ComfyUI server, download outputs,
and write a sidecar beside each image.

Usage: python run.py --prompt "..." [--seed 123] [--request-id ID]
Validates manifest.json first and submits nothing on a failed check.
Prints a local resource estimate and asks for confirmation before running.
No model files are bundled.
"""
import argparse, datetime, json, pathlib, sys, time, urllib.request

HERE = pathlib.Path(__file__).parent

def fail(message):
    print(f"error: {message}", file=sys.stderr)
    sys.exit(1)

def validate(manifest, workflow):
    titles = {n.get("_meta", {}).get("title") for n in workflow.values()}
    for key, title in manifest.get("parameter_map", {}).items():
        if title not in titles:
            fail(f"parameter_map[{key}] title {title!r} not in workflow")
    for model in manifest.get("models", []):
        for field in ("filename", "source", "hash", "license"):
            if not model.get(field):
                fail(f"model entry missing {field}: {model}")
    if "capabilities" not in manifest:
        fail("manifest missing capabilities")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--server", default="http://127.0.0.1:8188")
    ap.add_argument("--prompt", required=True)
    ap.add_argument("--seed", type=int, default=None)
    ap.add_argument("--request-id", default="unknown")
    ap.add_argument("--yes", action="store_true", help="skip confirmation")
    args = ap.parse_args()
    if not args.server.startswith(("http://127.0.0.1", "http://localhost")):
        fail("server must be loopback; the local API has no authentication")
    manifest = json.loads((HERE / "manifest.json").read_text())
    workflow = json.loads((HERE / "workflow-api.json").read_text())
    validate(manifest, workflow)
    models = ", ".join(m["filename"] for m in manifest.get("models", [])) or "unknown"
    print(f"Estimate: local run, models: {models}, count: 1, cost: local")
    if not args.yes and input("Run? [y/N] ").strip().lower() != "y":
        fail("cancelled before execution")
    titles = {v: k for k, v in manifest["parameter_map"].items()}
    for node in workflow.values():
        title = node.get("_meta", {}).get("title")
        if titles.get(title) == "prompt":
            node["inputs"]["text"] = args.prompt
        if titles.get(title) == "seed" and args.seed is not None:
            key = "seed" if "seed" in node["inputs"] else "noise_seed"
            node["inputs"][key] = args.seed
    req = urllib.request.Request(args.server + "/prompt",
        data=json.dumps({"prompt": workflow}).encode(),
        headers={"Content-Type": "application/json"})
    prompt_id = json.loads(urllib.request.urlopen(req, timeout=30).read())["prompt_id"]
    deadline = time.time() + 1800
    while time.time() < deadline:
        history = json.loads(urllib.request.urlopen(
            f"{args.server}/history/{prompt_id}", timeout=30).read())
        if prompt_id in history:
            entry = history[prompt_id]
            status = entry.get("status", {})
            if status.get("status_str") == "error":
                fail(f"backend error: {status}")
            saved = []
            for output in entry.get("outputs", {}).values():
                for image in output.get("images", []):
                    name = image["filename"]
                    url = (f"{args.server}/view?filename={name}"
                           f"&subfolder={image.get('subfolder','')}"
                           f"&type={image.get('type','output')}")
                    data = urllib.request.urlopen(url, timeout=60).read()
                    (HERE / name).write_bytes(data)
                    sidecar = {
                        "request_id": args.request_id,
                        "prompt_sent": args.prompt, "revised_prompt": None,
                        "negative_prompt_sent": None,
                        "backend": "comfyui-package", "model": models,
                        "model_version": "unknown", "seed": args.seed,
                        "reference_images": [], "loras": [],
                        "degradations": [],
                        "estimate": {"amount": None, "unit": "local",
                                     "note": "local run"},
                        "actual_cost": None, "local_note": "local ComfyUI run",
                        "timestamp": datetime.datetime.now(
                            datetime.timezone.utc).isoformat(),
                        "output_file": name}
                    (HERE / (name + ".sidecar.json")).write_text(
                        json.dumps(sidecar, indent=2))
                    saved.append(name)
            if not saved:
                fail("backend returned no images")
            print("\n".join(saved))
            return
        time.sleep(2)
    fail("timed out waiting for history")

if __name__ == "__main__":
    main()
