"""Rendu Blender (Cycles) : coffret VK Swiss en 3D + blister qui glisse hors de l'étui.
Usage : python3 box.py <slug> <out_dir> [frames] [res_x] [res_y] [samples] [only_frame]
"""
import bpy, sys, math, os
from mathutils import Vector

slug, out = sys.argv[1], sys.argv[2]
N = int(sys.argv[3]) if len(sys.argv) > 3 else 48
RX = int(sys.argv[4]) if len(sys.argv) > 4 else 960
RY = int(sys.argv[5]) if len(sys.argv) > 5 else 720
SPP = int(sys.argv[6]) if len(sys.argv) > 6 else 24
ONLY = int(sys.argv[7]) if len(sys.argv) > 7 else -1
TEX = f"/home/claude/b3d/tex/{slug}.png"
COL = {"ashwagandha": (0.38, 0.64, 0.19), "shilajit": (0.39, 0.28, 0.59), "bacopa": (0.26, 0.75, 0.94),
       "shatavari": (0.84, 0.54, 0.71), "tribulus": (0.96, 0.85, 0.30), "curcuma": (0.91, 0.50, 0.04)}[slug]

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"; sc.cycles.samples = SPP
sc.cycles.use_denoising = True
try: sc.cycles.denoiser = "OPENIMAGEDENOISE"
except Exception: pass
sc.cycles.max_bounces = 6; sc.cycles.transmission_bounces = 6; sc.cycles.glossy_bounces = 3
sc.render.resolution_x, sc.render.resolution_y = RX, RY
sc.render.film_transparent = True
sc.render.image_settings.file_format = "PNG"; sc.render.image_settings.color_mode = "RGBA"
sc.view_settings.view_transform = "Standard"
sc.view_settings.look = "None"
sc.frame_start, sc.frame_end = 0, N - 1

def mat(name, base, rough=0.5, metal=0.0, trans=0.0, ior=1.45, coat=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    p = m.node_tree.nodes["Principled BSDF"]
    p.inputs["Base Color"].default_value = (*base, 1)
    p.inputs["Roughness"].default_value = rough
    p.inputs["Metallic"].default_value = metal
    for k in ("Transmission Weight", "Transmission"):
        if k in p.inputs: p.inputs[k].default_value = trans; break
    p.inputs["IOR"].default_value = ior
    for k in ("Coat Weight", "Clearcoat"):
        if k in p.inputs: p.inputs[k].default_value = coat; break
    return m

paper = mat("paper", (0.93, 0.93, 0.92), 0.45)
accent = mat("accent", COL, 0.4)
foil = mat("foil", (0.80, 0.81, 0.83), 0.28, metal=1.0)
pvc = mat("pvc", (1, 1, 1), 0.04, trans=1.0, ior=1.4)
caps = mat("capsule", (0.20, 0.07, 0.015), 0.1, trans=0.15, ior=1.45, coat=0.8)
front = bpy.data.materials.new("front"); front.use_nodes = True
nt = front.node_tree; p = nt.nodes["Principled BSDF"]; p.inputs["Roughness"].default_value = 0.35
for k in ("Coat Weight", "Clearcoat"):
    if k in p.inputs: p.inputs[k].default_value = 0.25; break
img = nt.nodes.new("ShaderNodeTexImage"); img.image = bpy.data.images.load(TEX)
nt.links.new(img.outputs["Color"], p.inputs["Base Color"])

W, H, D = 1.62, 1.0, 0.24
root = bpy.data.objects.new("root", None); sc.collection.objects.link(root)

# étui (sleeve) : boîte ouverte côté droit, épaisseur de carton
def cube(name, size, loc, m, parent):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc)
    o = bpy.context.object; o.name = name; o.scale = size
    bpy.ops.object.transform_apply(scale=True)
    bpy.ops.object.modifier_add(type="BEVEL"); o.modifiers[-1].width = 0.004; o.modifiers[-1].segments = 2
    o.data.materials.append(m); o.parent = parent
    bpy.ops.object.shade_smooth()
    return o

t = 0.012
sleeve = bpy.data.objects.new("sleeve", None); sc.collection.objects.link(sleeve); sleeve.parent = root
cube("front_board", (W, t, H), (0, -D / 2, 0), paper, sleeve)
cube("back_board", (W, t, H), (0, D / 2, 0), paper, sleeve)
cube("top_board", (W, D, t), (0, 0, H / 2), paper, sleeve)
cube("bot_board", (W, D, t), (0, 0, -H / 2), paper, sleeve)
cube("left_board", (t, D, H), (-W / 2, 0, 0), accent, sleeve)
# face avant imprimée
bpy.ops.mesh.primitive_plane_add(size=1, location=(0, -D / 2 - t / 2 - 0.0015, 0), rotation=(math.pi / 2, 0, 0))
fp = bpy.context.object; fp.scale = (W, H, 1); bpy.ops.object.transform_apply(scale=True)
fp.data.materials.append(front); fp.parent = sleeve
# bandeau couleur sur le dessus
cube("top_band", (W * 0.999, D * 0.25, 0.002), (0, -D * 0.3, H / 2 + t / 2 + 0.001), accent, sleeve)

# blister : carte alu + 6 dômes PVC + 6 gélules
blister = bpy.data.objects.new("blister", None); sc.collection.objects.link(blister); blister.parent = root
bw, bh = W * 0.93, H * 0.86
cube("card", (bw, 0.01, bh), (0, 0, 0), foil, blister)
for r in range(2):
    for c in range(3):
        x = (c - 1) * bw / 3.2; z = (0.5 - r) * bh / 2.1
        bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=24, radius=0.1, location=(x, -0.02, z))
        g = bpy.context.object; g.scale = (0.75, 0.75, 2.15); bpy.ops.object.transform_apply(scale=True)
        g.data.materials.append(caps); g.parent = blister; bpy.ops.object.shade_smooth()
        bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=24, radius=0.1, location=(x, -0.01, z))
        d = bpy.context.object; d.scale = (1.05, 0.62, 2.5); bpy.ops.object.transform_apply(scale=True)
        d.data.materials.append(pvc); d.parent = blister; bpy.ops.object.shade_smooth()

# ombre portée sur fond transparent
bpy.ops.mesh.primitive_plane_add(size=12, location=(0, 0, -H / 2 - 0.02))
sh = bpy.context.object; sh.is_shadow_catcher = True

# lumières studio
def area(loc, rot, size, power, color=(1, 1, 1)):
    bpy.ops.object.light_add(type="AREA", location=loc, rotation=rot)
    l = bpy.context.object; l.data.size = size; l.data.energy = power; l.data.color = color
    return l
area((-2.5, -3.2, 2.8), (math.radians(55), 0, math.radians(-38)), 3.0, 300, (1, 0.97, 0.92))
area((3.2, -1.5, 1.6), (math.radians(70), 0, math.radians(62)), 2.0, 150, (0.9, 0.95, 1))
area((0, 3, 3), (math.radians(-45), 0, math.radians(180)), 3, 220)
world = bpy.data.worlds.new("w"); sc.world = world; world.use_nodes = True
world.node_tree.nodes["Background"].inputs[1].default_value = 0.22

bpy.ops.object.camera_add(location=(0.15, -4.6, 1.15))
cam = bpy.context.object; sc.camera = cam; cam.data.lens = 50
tgt = bpy.data.objects.new("tgt", None); sc.collection.objects.link(tgt); tgt.location = (0.15, 0, -0.05)
tc = cam.constraints.new("TRACK_TO"); tc.target = tgt; tc.track_axis = "TRACK_NEGATIVE_Z"; tc.up_axis = "UP_Y"

def ease(x): return x * x * (3 - 2 * x)
for f in range(N):
    u = f / (N - 1)
    a = ease(min(1, u / 0.55))            # rotation de l'étui
    b = ease(max(0, (u - 0.35) / 0.65))   # sortie du blister
    root.rotation_euler = (math.radians(8 * (1 - a)), 0, math.radians(-42 * (1 - a) + 4 * a))
    root.location = (0.35 - 0.7 * b, 0, 0.04 * math.sin(u * math.pi))
    blister.location = (1.05 * b, -0.01 * b, 0)
    root.keyframe_insert("rotation_euler", frame=f); root.keyframe_insert("location", frame=f)
    blister.keyframe_insert("location", frame=f)

os.makedirs(out, exist_ok=True)
frames = [ONLY] if ONLY >= 0 else range(N)
for f in frames:
    sc.frame_set(f); sc.render.filepath = os.path.join(out, f"{f:03d}.png")
    bpy.ops.render.render(write_still=True)
