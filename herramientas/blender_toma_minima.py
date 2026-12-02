"""Toma 3D mínima con el módulo `bpy` de Blender (pip install bpy), sin interfaz.

Un cubo azul que gira sobre fondo liso, 1080x1920. Sirve para comprobar que el entorno puede
renderizar y como molde de tomas 3D ilustrativas (dilo en la descripción: es ilustrativo).

  python blender_toma_minima.py salida_dir [--cuadros 1,45]

Motor: BLENDER_WORKBENCH (corre sin GPU). EEVEE da mejor luz pero necesita OpenGL: pruébalo aparte.
Salida: PNG por cuadro; ffmpeg los une:  ffmpeg -framerate 30 -i salida_dir/f_%04d.png -c:v libx264 -pix_fmt yuv420p -crf 18 toma.mp4
"""
import argparse, math, pathlib
import bpy

ap = argparse.ArgumentParser(); ap.add_argument("salida"); ap.add_argument("--cuadros", default="")
a = ap.parse_args(); out = pathlib.Path(a.salida).resolve(); out.mkdir(parents=True, exist_ok=True)

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = "BLENDER_WORKBENCH"
sc.render.resolution_x, sc.render.resolution_y, sc.render.fps = 1080, 1920, 30
sc.frame_start, sc.frame_end = 1, 90
sc.view_settings.view_transform = "Standard"
sc.display.shading.light = "STUDIO"; sc.display.shading.color_type = "MATERIAL"
sc.world = bpy.data.worlds.new("w"); sc.world.color = (0.957, 0.945, 0.918)
sc.render.film_transparent = False

bpy.ops.mesh.primitive_cube_add(size=2)
cubo = bpy.context.object
mat = bpy.data.materials.new("acento"); mat.diffuse_color = (0.184, 0.435, 0.929, 1)
cubo.data.materials.append(mat)
cubo.rotation_euler = (0, 0, 0); cubo.keyframe_insert("rotation_euler", frame=1)
cubo.rotation_euler = (math.radians(30), 0, math.radians(180)); cubo.keyframe_insert("rotation_euler", frame=90)

bpy.ops.object.camera_add(location=(0, -11, 1.5), rotation=(math.radians(80), 0, 0))
sc.camera = bpy.context.object

cuadros = [int(x) for x in a.cuadros.split(",") if x] or list(range(1, 91))
for f in cuadros:
    sc.frame_set(f); sc.render.filepath = str(out / f"f_{f:04d}.png"); bpy.ops.render.render(write_still=True)
print("listo:", len(cuadros), "cuadros en", out)
