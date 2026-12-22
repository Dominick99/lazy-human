# lazy-human
Experiments in autonomous household robotics, simulation, and learning.

## Generate a house

Use Docker with the Compose plugin, or Docker Desktop set to Linux containers.
Run this from the repository root:

```sh
docker compose run --build --rm generate --seed 42
```

The first run downloads and builds the generator image. Infinigen furnishes the
house on the CPU, so generation can take a while. The scene and previews persist
in `houses/seed-42/` after the container exits. Use `--name my-house` to choose
another output folder. Each run uses a new folder to preserve earlier scenes.

- `house.blend` is the editable Blender scene with its resources packed in.
- `preview.png` and `floor-plan.png` show the house from an angle and from above.
- `generation.json` records the Infinigen revision, seed, and settings.

The saved default house is intended for reuse across experiments. The Blender
scene is the source asset for a later simulator export.

[Infinigen Indoors](https://github.com/princeton-vl/infinigen/blob/main/docs/source/HelloRoom.md)
