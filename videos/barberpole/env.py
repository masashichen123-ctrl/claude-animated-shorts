# Scene setup shared by the test renders and the final shot script.
import bpy, math, sys, os
from mathutils import Vector

def setup(samples=12, scale=1.0):
    sc = bpy.context.scene
    w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; wn = w.node_tree
    bg = wn.nodes['Background']; sky = wn.nodes.new('ShaderNodeTexSky'); sky.sky_type = 'MULTIPLE_SCATTERING'
    sky.sun_disc = False; sky.sun_elevation = math.radians(52); sky.sun_rotation = math.radians(250); sky.altitude = 200
    wn.links.new(sky.outputs[0], bg.inputs[0]); bg.inputs[1].default_value = 0.17
    sun_d = bpy.data.lights.new('sun', 'SUN'); sun_d.energy = 6.0; sun_d.angle = math.radians(2.5); sun_d.color = (1.0, 0.86, 0.68)
    sun = bpy.data.objects.new('sun', sun_d); sc.collection.objects.link(sun)
    D = Vector((0.45, 0.5, -0.9)).normalized(); sun.rotation_euler = D.to_track_quat('-Z', 'Y').to_euler()
    cam_d = bpy.data.cameras.new('cam'); cam_d.lens = 30; cam_d.sensor_fit = 'VERTICAL'; cam_d.sensor_height = 36
    cam = bpy.data.objects.new('cam', cam_d); sc.collection.objects.link(cam); sc.camera = cam
    cam_d.dof.use_dof = True; cam_d.dof.aperture_fstop = 2.2; cam_d.clip_start = 0.05; cam_d.clip_end = 600
    r = sc.render; r.engine = 'CYCLES'; sc.cycles.device = 'CPU'
    r.resolution_x, r.resolution_y = int(1080 * scale), int(1920 * scale); r.resolution_percentage = 100
    sc.cycles.samples = samples; sc.cycles.use_adaptive_sampling = True; sc.cycles.adaptive_threshold = 0.03
    sc.cycles.use_denoising = True; sc.cycles.denoiser = 'OPENIMAGEDENOISE'
    sc.cycles.max_bounces = 4; sc.cycles.diffuse_bounces = 2; sc.cycles.glossy_bounces = 2; sc.cycles.transmission_bounces = 2
    sc.cycles.caustics_reflective = False; sc.cycles.caustics_refractive = False; sc.cycles.light_sampling_threshold = 0.02
    r.use_persistent_data = True
    sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Punchy'; sc.view_settings.exposure = 0.1
    r.image_settings.file_format = 'PNG'
    return cam, sun, bg

def look(cam, pos, tgt, lens=30, focus=None, fstop=2.2):
    cam.location = pos
    d = Vector(tgt) - Vector(pos); cam.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    cam.data.lens = lens; cam.data.dof.aperture_fstop = fstop
    cam.data.dof.focus_distance = focus if focus else d.length
