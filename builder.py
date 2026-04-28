import os
import json

OUTPUT = "output/resourcepack"

def build_resourcepack(result):
    os.makedirs(OUTPUT, exist_ok=True)

    pack = {
        "translated": result["translated"],
        "missing": result["missing"]
    }

    with open(os.path.join(OUTPUT, "summary.json"), "w", encoding="utf-8") as f:
        json.dump(pack, f, ensure_ascii=False, indent=2)
