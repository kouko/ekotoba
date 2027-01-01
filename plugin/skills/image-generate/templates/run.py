"""Submit workflow-api.json to a local ComfyUI server and save outputs.

Usage: python run.py [--server http://127.0.0.1:8188]
Reads manifest.json for the parameter map; injects prompt/seed by node title.
Writes each output image beside a sidecar JSON. No model files are bundled.
"""
import argparse, json, pathlib, time, urllib.request

HERE = pathlib.Path(__file__).parent

def post(server, path, payload):
    req = urllib.request.Request(server + path, data=json.dumps(payload).encode(),
                                 headers={"Content-Type": "application/json"})
    return json.loads(urllib.request.urlopen(req).read())

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--server", default="http://127.0.0.1:8188")
    ap.add_argument("--prompt", required=True)
    ap.add_argument("--seed", type=int, default=None)
    args = ap.parse_args()
    manifest = json.loads((HERE / "manifest.json").read_text())
    workflow = json.loads((HERE / "workflow-api.json").read_text())
    titles = {v: k for k, v in manifest["parameter_map"].items()}
    for node in workflow.values():
        title = node.get("_meta", {}).get("title")
        if title in titles and titles[title] == "prompt":
            node["inputs"]["text"] = args.prompt
        if title in titles and titles[title] == "seed" and args.seed is not None:
            node["inputs"]["seed"] = args.seed
    prompt_id = post(args.server, "/prompt", {"prompt": workflow})["prompt_id"]
    while True:
        history = json.loads(urllib.request.urlopen(
            f"{args.server}/history/{prompt_id}").read())
        if prompt_id in history:
            print(json.dumps(history[prompt_id].get("outputs", {}), indent=2))
            return
        time.sleep(2)

if __name__ == "__main__":
    main()
