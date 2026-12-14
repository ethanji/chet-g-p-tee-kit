#!/usr/bin/env python3
"""Read the versioned Chet canon without network or external dependencies."""
import argparse
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def load(relative):
    return json.loads((ROOT / relative).read_text())

def verify():
    assets = load("manifest.json")["assets"]
    for entry in assets:
        path = ROOT / entry["path"]
        data = path.read_bytes()
        if len(data) != entry["bytes"] or hashlib.sha256(data).hexdigest() != entry["sha256"]:
            raise SystemExit(f"Asset mismatch: {entry['path']}")
    print(f"Verified {len(assets)} reference assets.")

def main():
    canon = load("canon/chet.json")
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("verify")
    prompt = commands.add_parser("prompt")
    prompt.add_argument("--look", choices=canon["looks"], default="classic")
    prompt.add_argument("--framing", choices=["close", "medium", "wide", "full-body"], default="medium")
    prompt.add_argument("--scene", required=True)
    args = parser.parse_args()
    if args.command == "verify":
        verify()
        return
    print(f"Photographic cinematic {args.framing} shot. {canon['identity']} "
          f"{canon['headset']} {canon['looks'][args.look]}. {args.scene}. "
          "Match face geometry and hair precisely to the master portrait and profile sheet; "
          "natural skin and eyes, no mirroring, no exaggerated nose or facial redesign.")
    print(f"Reference first: {canon['master_portrait']}, {canon['master_angles']}; "
          f"body: {canon['body_reference']}.")

if __name__ == "__main__":
    main()
