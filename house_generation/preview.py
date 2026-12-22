"""Pack the generated scene and render two views using Blender's Workbench."""

from pathlib import Path
import sys

import bpy
from mathutils import Vector


def render(scene, camera, target, direction, scale, path):
    camera.location = target + direction.normalized() * scale * 2
    camera.rotation_euler = (target - camera.location).to_track_quat("-Z", "Y").to_euler()
    camera.data.ortho_scale = scale
    scene.render.filepath = str(path)
    bpy.ops.render.render(write_still=True)


def main():
    source, output = map(Path, sys.argv[1:])
    bpy.ops.wm.open_mainfile(filepath=str(source))
    bpy.ops.file.pack_all()
    bpy.ops.wm.save_as_mainfile(filepath=str(output / "house.blend"), compress=True)

    scene = bpy.context.scene
    floors = bpy.data.collections.get("unique_assets:room_floor")
    if floors is None or not floors.objects:
        raise RuntimeError("Could not identify house geometry in the Infinigen scene.")

    corners = [
        obj.matrix_world @ Vector(corner)
        for obj in floors.objects
        for corner in obj.bound_box
    ]
    minimum = Vector(tuple(min(point[i] for point in corners) for i in range(3)))
    maximum = Vector(tuple(max(point[i] for point in corners) for i in range(3)))
    target = (minimum + maximum) / 2
    scale = (maximum - minimum).length * 1.12

    camera = bpy.data.objects.new("Preview camera", bpy.data.cameras.new("Preview camera"))
    scene.collection.objects.link(camera)
    camera.data.type = "ORTHO"
    camera.data.clip_end = scale * 4
    scene.camera = camera
    scene.render.engine = "BLENDER_WORKBENCH"
    scene.render.resolution_x = 1200
    scene.render.resolution_y = 1200
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "PNG"
    scene.display.shading.light = "STUDIO"
    scene.display.shading.color_type = "MATERIAL"
    scene.display.shading.show_cavity = True
    scene.display.shading.cavity_type = "BOTH"

    for name in ("unique_assets:room_ceiling", "unique_assets:room_exterior"):
        collection = bpy.data.collections.get(name)
        if collection is not None:
            collection.hide_render = True

    render(scene, camera, target, Vector((4, -6, 8)), scale, output / "preview.png")
    render(scene, camera, target, Vector((0, 0, 1)), scale, output / "floor-plan.png")


if __name__ == "__main__":
    main()
