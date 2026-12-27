#!/usr/bin/env python3
"""Compare the six shipped contracts, independently of host execution."""
import argparse
import json
from pathlib import Path
import zipfile

TARGETS = {
    "chat": ("chatgpt_chat", "assistant/runtime-contract.json"),
    "claude-project": ("claude_project", "project/runtime-contract.json"),
    "claude-skills": ("claude_skills", "runtime-contract.json"),
    "claude-plugin": ("claude_plugin", "runtime-contract.json"),
    "opencode": ("opencode", ".opencode/runtime-contract.json"),
    "plugin": ("openai_plugin", "runtime-contract.json"),
}

def normalized(contract):
    tools = contract["tools"]["tools"]
    return {**{k: contract[k] for k in ("capabilities", "artifacts", "workspace_state")},
            "tools": {t["id"]: {k:v for k,v in t.items() if k != "runtime_state"} for t in tools}}

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--dist", type=Path, default=Path("dist"))
    args = parser.parse_args()
    baseline = None
    for target, (runtime, member) in TARGETS.items():
        paths = list(args.dist.glob(f"metamodel-builder-{target}-*.zip"))
        assert len(paths) == 1, paths
        with zipfile.ZipFile(paths[0]) as z:
            contract = json.loads(z.read(member))
            assert contract["runtime_id"] == runtime, runtime
            current = normalized(contract)
            assert len(current["tools"]) == 11, runtime
            if baseline is None:
                baseline = current
            else:
                assert current == baseline, f"{runtime}: contract drift"
            if target == "claude-plugin":
                manifest = json.loads(z.read(".claude-plugin/plugin.json"))
                assert manifest["name"] == "metamodel-builder"
                router = z.read("skills/start/SKILL.md").decode()
                for skill in ("metamodellering", "kallanpassning", "sparx-ea", "dokumentation"):
                    assert f"/metamodel-builder:{skill}" in router
                    assert f"skills/{skill}/SKILL.md" in z.namelist()
        print(f"PASS: {runtime} contract")
    print("Six runtime contracts and Claude start router: PASS (structural only)")

if __name__ == "__main__":
    main()
