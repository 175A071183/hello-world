---
name: blender
description: Control Blender headlessly from Python (bpy) to model, texture, light, animate, render images, and import/export 3D files (.blend, .glb/.gltf, .fbx, .obj, .stl). Use whenever the user asks to make or change a 3D scene, render a 3D image, or convert 3D models with Blender.
---

# Blender (headless, via `bpy`)

## Setup
Run `bash .claude/skills/blender/scripts/setup.sh` (installs `bpy` from PyPI into `~/.blender-venv`;
needs the Python version the wheel targets: bpy 5.x → Python 3.13, bpy 4.x → 3.11). Then run scripts with
`~/.blender-venv/bin/python script.py args...` (`sys.argv` works normally — no `--` needed, unlike the `blender -b -P` CLI).

## Workflow
1. Start clean: `bpy.ops.wm.read_factory_settings(use_empty=True)` — or `bpy.ops.wm.open_mainfile(filepath=...)` to edit an existing file.
2. Build: `bpy.ops.mesh.primitive_*_add(...)`, then `obj = bpy.context.object`. Prefer `bpy.data` for direct edits (faster, no context issues).
3. Materials: `m = bpy.data.materials.new(n); m.use_nodes = True; bsdf = m.node_tree.nodes["Principled BSDF"]`, set `inputs["Base Color"|"Metallic"|"Roughness"].default_value`, then `obj.data.materials.append(m)`.
4. Modifiers: `obj.modifiers.new("Bevel", "BEVEL")`, `"SUBSURF"`, `"ARRAY"`, `"BOOLEAN"`, `"SOLIDIFY"`...
5. Light / camera: `bpy.ops.object.light_add(type='AREA'|'SUN'|'POINT')`; `camera_add`, aim with a `TRACK_TO` constraint, set `scene.camera`.
   World color: new world, `use_nodes=True`, `nodes["Background"].inputs["Color"]`.
6. Animation: set a property, `obj.keyframe_insert("location", frame=N)`; `scene.frame_start/end`; render with `bpy.ops.render.render(animation=True)`.
7. Render: **use Cycles on CPU** (`scene.render.engine='CYCLES'; scene.cycles.device='CPU'`; 32–64 samples + `use_denoising=True`).
   EEVEE/Workbench need a GPU (Vulkan/EGL) and fail in headless containers.
   `scene.render.filepath = "/abs/out.png"; bpy.ops.render.render(write_still=True)`.
8. Save / export: `wm.save_as_mainfile`, `export_scene.gltf` (.glb), `export_scene.fbx`, `wm.obj_export`, `wm.stl_export`;
   import with `import_scene.gltf`, `wm.obj_import`, `wm.stl_import`, `import_scene.fbx`.
9. **Always look at the rendered PNG** (Read tool) to verify the result before reporting; iterate on camera/light if it looks off.

## Gotchas
- Use absolute paths for outputs; relative ones resolve against the .blend location (`//`).
- Operators depend on context (active/selected object); if one fails with "context is incorrect", use the `bpy.data` API instead.
- Blender 4+/5 renamed Principled BSDF inputs (e.g. "Specular" → "Specular IOR Level", "Emission" → "Emission Color").
- Filter log noise: pipe output through `grep -vE "^Fra:|Sample"`.
- Driving a live Blender GUI on the user's PC needs an MCP bridge (e.g. the open-source `blender-mcp` addon) on that machine; this skill covers headless only.

## Example
`scripts/example_scene.py OUT_DIR` — floor, gold sphere, bevelled cube, area light, tracked camera, keyframes,
Cycles render (~8 s on CPU at 800×500), and .glb + .blend export.
