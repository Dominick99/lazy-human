# lazy-human
Experiments in autonomous household robotics, simulation, and learning.

## Use the saved house

Open the [preview](houses/default/preview.png) or [floor plan](houses/default/floor-plan.png).
The editable [Blender scene](houses/default/house.blend) and its
[generation settings](houses/default/generation.json) are saved in the repository.

## Generate another house

Use Docker with the Compose plugin, or Docker Desktop set to Linux containers.
Run this from the repository root:

```sh
docker compose run --build --rm generate --seed 42
```

The first run downloads and builds the generator image. Each run generates a
compact floor plan on CPU and skips furniture placement. The scene and previews persist
in `houses/seed-42/` after the container exits. Use `--name my-house` to choose
another output folder. Each run uses a new folder to preserve earlier scenes.

- `house.blend` is the editable Blender scene with its resources packed in.
- `preview.png` and `floor-plan.png` show the house from an angle and from above.
- `generation.json` records the Infinigen revision, seed, and settings.

[Infinigen Indoors](https://github.com/princeton-vl/infinigen/blob/main/docs/source/HelloRoom.md)
