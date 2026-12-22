import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile


HOUSES = Path("/houses")
CONFIGS = ["fast_solve.gin", "overhead.gin", "studio.gin"]
OVERRIDES = [
    "compose_indoors.terrain_enabled=False",
    "compose_indoors.invisible_room_ceilings_enabled=True",
]


def main():
    parser = argparse.ArgumentParser(description="Generate and preview an Infinigen house.")
    parser.add_argument("--seed", type=int, default=0)
    parser.add_argument("--name", help="Output folder name. Defaults to seed-N.")
    args = parser.parse_args()

    name = args.name or f"seed-{args.seed}"
    if name in {".", ".."} or not name[0].isalnum() or not all(
        character.isascii() and (character.isalnum() or character in "-_")
        for character in name
    ):
        parser.error("--name must start with a letter or number and use ASCII letters, numbers, - or _")

    destination = HOUSES / name
    if destination.exists():
        parser.error(f"{destination} already exists. Choose another name.")

    with tempfile.TemporaryDirectory(prefix="infinigen-") as work:
        work = Path(work)
        generated = work / "generated"
        subprocess.run(
            [
                sys.executable, "-m", "infinigen_examples.generate_indoors",
                "--seed", str(args.seed), "--task", "coarse",
                "--output_folder", str(generated),
                "-g", *CONFIGS, "-p", *OVERRIDES,
            ],
            check=True,
        )
        bundle = work / "bundle"
        bundle.mkdir()
        subprocess.run(
            [sys.executable, str(Path(__file__).with_name("preview.py")),
             str(generated / "scene.blend"), str(bundle)],
            check=True,
        )
        solve_state = generated / "solve_state.json"
        if solve_state.is_file():
            shutil.copy2(solve_state, bundle)
        (bundle / "generation.json").write_text(
            json.dumps(
                {
                    "infinigen_commit": os.environ["INFINIGEN_COMMIT"],
                    "seed": args.seed,
                    "configs": CONFIGS,
                    "overrides": OVERRIDES,
                },
                indent=2,
            ) + "\n",
            encoding="utf-8",
        )
        with tempfile.TemporaryDirectory(prefix=".staging-", dir=HOUSES) as staging:
            staged_bundle = Path(staging) / "bundle"
            shutil.copytree(bundle, staged_bundle)
            staged_bundle.rename(destination)
    print(f"Saved house and previews to {destination}", flush=True)


if __name__ == "__main__":
    main()
