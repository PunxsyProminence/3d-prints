# COPY of C:Dev3d-shop	oolss_profile.py (2026-12-08), changed only to index presets in .../<kind>/base folders.
# Build a Flash Studio project 3MF for a plain mesh (STL) with Flash Studio's own SYSTEM presets, resolved through
# their "inherits" chains (machine, process, filament), written over a template project's settings.
#   fs_profile.py <template.3mf> <mesh.stl> <out.3mf> "<machine preset>" "<process preset>" "<filament preset>" [obj_name]
# Example: fs_profile.py tpl.3mf plate.stl plate.3mf "Flashforge Creator 5 Pro 0.4 nozzle" "0.20mm Standard @FF C5" "Flashforge HS PLA @FF C5P"
# The mesh is placed at the plate centre, resting on z = 0. Plate thumbnails stay the template's (stale) until Flash Studio re-saves. Extra settings: env FS_SET="key=value;..." (applied last).
import sys, os, re, json, glob, zipfile, numpy as np, trimesh
PROF = r"C:\Program Files\Flashforge\Flash Studio Desktop\resources\profiles"
tpl, mesh_p, out, mach, proc, fil = sys.argv[1:7]
name = sys.argv[7] if len(sys.argv) > 7 else os.path.splitext(os.path.basename(mesh_p))[0]

idx = {}
for f in glob.glob(os.path.join(PROF, "**", "*.json"), recursive=True):
    try: d = json.load(open(f, encoding="utf-8"))
    except Exception: continue
    kind = os.path.basename(os.path.dirname(f))            # presets sit in .../machine, .../process, .../filament
    if kind == "base": kind = os.path.basename(os.path.dirname(os.path.dirname(f)))  # 3D-Prints copy: also index .../filament/base
    if isinstance(d, dict) and "name" in d and kind in ("machine", "process", "filament"):
        idx.setdefault((kind, d["name"]), d)
def resolve(kind, nm):
    d = idx.get((kind, nm))
    if d is None: raise SystemExit(f"preset not found: {kind} / {nm}")
    base = resolve(kind, d["inherits"]) if d.get("inherits") else {}
    base = dict(base); base.update({k: v for k, v in d.items() if k not in ("inherits",)}); return base
M, P, F = resolve("machine", mach), resolve("process", proc), resolve("filament", fil)

zin = zipfile.ZipFile(tpl)
cfg = json.loads(zin.read("Metadata/project_settings.config"))
nfil = len(cfg["filament_settings_id"])
skip = {"name", "type", "from", "instantiation", "setting_id", "inherits", "compatible_printers", "compatible_printers_condition",
        "compatible_prints", "compatible_prints_condition", "version", "is_custom_defined", "renamed_from", "description"}
changed = 0
# Process presets broke the CLI slice (exit -19, 2026-12-06): keep the template's process ("0.20mm Standard @FF C5",
# which lists the Creator 5 Pro as compatible) and change process keys with fs_run.py overrides instead.
apply = os.environ.get("FS_APPLY", "M,F").split(",")
for src, per_filament in [(x, y) for tag, x, y in (("M", M, False), ("P", P, False), ("F", F, True)) if tag in apply]:
    for k, v in src.items():
        if k in skip or k not in cfg: continue
        if per_filament and isinstance(cfg[k], list):
            vv = v if isinstance(v, list) else [v]; v = [vv[0]] * len(cfg[k])
        elif isinstance(cfg[k], list) and not isinstance(v, list): v = [v]
        if cfg[k] != v: cfg[k] = v; changed += 1
cfg["printer_settings_id"] = mach; cfg["print_settings_id"] = proc; cfg["filament_settings_id"] = [fil] * nfil
cfg["printer_model"] = M.get("printer_model", cfg.get("printer_model"))
for kv in [x for x in os.environ.get("FS_SET", "").split(";") if x.strip()]:
    k, v = kv.split("=", 1)
    cfg[k] = (v.split("|") if "|" in v else [v] * len(cfg[k])) if isinstance(cfg.get(k), list) else v

t = trimesh.load(mesh_p, force="mesh", process=False); t.merge_vertices()
lo, hi = t.bounds; c = (lo + hi) / 2; V = t.vertices - c
obj = [n for n in zin.namelist() if n.startswith("3D/Objects/") and n.endswith(".model")]; assert len(obj) == 1
head = zin.read(obj[0]).decode("utf-8"); head = head[:head.index("<mesh>")]
vx = "\n".join(f'     <vertex x="{a:.4f}" y="{b:.4f}" z="{z:.4f}"/>' for a, b, z in V)
tx = "\n".join(f'     <triangle v1="{i}" v2="{j}" v3="{k}"/>' for i, j, k in t.faces)
body = head + "<mesh>\n    <vertices>\n" + vx + "\n    </vertices>\n    <triangles>\n" + tx + "\n    </triangles>\n   </mesh>\n  </object>\n </resources>\n <build/>\n</model>\n"
root = zin.read("3D/3dmodel.model").decode("utf-8")
area = M.get("printable_area", ["0x0", "256x0", "256x256", "0x256"]); xs = [float(p.split("x")[0]) for p in area]; ys = [float(p.split("x")[1]) for p in area]
px, py = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
root = re.sub(r'(<item [^>]*transform=")[^"]*(")', lambda m: m.group(1) + f"1 0 0 0 1 0 0 0 1 {px} {py} {hi[2] - c[2]:.4f}" + m.group(2), root)
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as zo:
    for n in zin.namelist():
        data = zin.read(n)
        if n == obj[0]: data = body.encode("utf-8")
        elif n == "3D/3dmodel.model": data = root.encode("utf-8")
        elif n == "Metadata/model_settings.config":
            s = data.decode("utf-8")
            s = re.sub(r'(<metadata key="name" value=")[^"]*(")', lambda m: m.group(1) + name + m.group(2), s)
            ext = os.environ.get("FS_EXTRUDER", "1")                    # printer slot (1-4) for the whole object
            s = re.sub(r'(<metadata key="extruder" value=")[^"]*(")', lambda m: m.group(1) + ext + m.group(2), s)
            data = s.encode("utf-8")
        elif n == "Metadata/project_settings.config": data = json.dumps(cfg, indent=4).encode("utf-8")
        zo.writestr(n, data)
print(json.dumps(dict(out=out, triangles=len(t.faces), size_mm=np.round(hi - lo, 1).tolist(), settings_changed=changed,
                      printer=cfg["printer_settings_id"], process=cfg["print_settings_id"], filament=fil, plate_centre=[px, py])))
