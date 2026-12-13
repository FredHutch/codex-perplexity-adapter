"""GPT-6.3 release checks with a separate, persistent $5 allowance."""
import argparse
import asyncio
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from scripts.qualify_gpt62 import run

OUT = Path(__file__).resolve().parents[1] / "build/qualification-0.1.21"

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--key-file", type=Path)
    parser.add_argument("--output-dir", type=Path, default=OUT)
    args = parser.parse_args()
    asyncio.run(run(args.output_dir, args.key_file, models=("gpt-6.3-astra",),
                    budget_directory=OUT / "live-budget", report_filename="live-gpt63.json"))
