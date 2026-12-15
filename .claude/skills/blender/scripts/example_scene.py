import bpy, math, sys
out = sys.argv[1]
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene

def mat(name, rgb, metal=0.0, rough=0.4):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*rgb, 1)
    b.inputs["Metallic"].default_value = metal
    b.inputs["Roughness"].default_value = rough
    return m

bpy.ops.mesh.primitive_plane_add(size=20)
bpy.context.object.data.materials.append(mat("Floor", (0.8,0.8,0.8)))
bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=(0,0,1), segments=64, ring_count=32)
s = bpy.context.object; bpy.ops.object.shade_smooth()
s.data.materials.append(mat("Gold", (1,0.7,0.2), metal=1, rough=0.2))
bpy.ops.mesh.primitive_cube_add(size=1.2, location=(2.2,0.5,0.6), rotation=(0,0,math.radians(30)))
c = bpy.context.object
bev = c.modifiers.new("Bevel","BEVEL"); bev.width=0.08; bev.segments=4
c.data.materials.append(mat("Red", (0.8,0.05,0.05)))
# keyframe animation
s.location.z = 1; s.keyframe_insert("location", frame=1)
s.location.z = 2; s.keyframe_insert("location", frame=24)

bpy.ops.object.light_add(type='AREA', location=(3,-3,5)); L=bpy.context.object
L.data.energy = 800; L.data.size = 3
bpy.ops.object.camera_add(location=(6,-6,4)); cam = bpy.context.object
t = cam.constraints.new('TRACK_TO'); t.target = s
sc.camera = cam
w = bpy.data.worlds.new("W"); sc.world = w; w.use_nodes = True
w.node_tree.nodes["Background"].inputs["Color"].default_value = (0.05,0.07,0.1,1)

sc.render.engine = 'CYCLES'
sc.cycles.device = 'CPU'; sc.cycles.samples = 32; sc.cycles.use_denoising = True
sc.render.resolution_x, sc.render.resolution_y = 800, 500
sc.render.filepath = out + "/render.png"
bpy.ops.render.render(write_still=True)
bpy.ops.export_scene.gltf(filepath=out + "/scene.glb")
bpy.ops.wm.save_as_mainfile(filepath=out + "/scene.blend")
print("OBJECTS:", [o.name for o in sc.objects])
