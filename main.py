"""Sandbox entrypoint: copy PREDICTED.json to /output/PREDICTED.json.

Deterministic, no network, no secrets. The live trading bot is trade.py,
run by the operator against predicted.gg during NYSE sessions.
"""
import os
import shutil


def main():
    src = "/bot/PREDICTED.json"
    if not os.path.exists(src):
        src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "PREDICTED.json")
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(src, "/output/PREDICTED.json")


if __name__ == "__main__":
    main()
