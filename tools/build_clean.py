"""Build dist/2nd-brain-clean.html: the same app with none of the owner's data or team wording, for others to use.
It starts empty (its own database), with a generic starter set of categories in the same groups as the original."""
import os, json, re
root = os.path.join(os.path.dirname(__file__), '..')
src = open(os.path.join(root, 'dist/inspirations-map.html'), encoding='utf-8').read()
STARTER = [
  ("ai-video", "AI Video", 0, "AI"), ("ai-image", "AI Image & Photo", 1, "AI"), ("ai-3d", "AI 3D & Spaces", 2, "AI"),
  ("ai-vfx", "AI VFX & Compositing", 3, "AI"), ("ai-tools", "AI Assistants & Tools", 4, "AI"),
  ("vfx-breakdowns", "VFX Breakdowns", 5, "VFX"), ("mocap", "Mocap & Digital Humans", 6, "VFX"), ("realtime", "Real-time & Virtual Production", 7, "VFX"),
  ("comp", "Compositing & Editing", 10, "VFX"), ("camera", "Camera, Light & Grade", 11, "VFX"),
  ("fx-sim", "Simulation & FX", 8, "3D"), ("3d", "3D, Blender & Assets", 9, "3D"), ("motion", "Motion Design & Animation", 12, "3D"),
  ("tech-ai", "AI Industry & Chips", 18, "Tech"), ("tech-xr", "Displays, Holograms & XR", 19, "Tech"), ("tech-interactive", "Projection & Interactive", 20, "Tech"),
  ("tech-robotics", "Robotics & Gadgets", 21, "Tech"), ("tech-capture", "Spatial Capture & Real-time", 22, "Tech"),
  ("ideas", "Ideas", 13, "General"), ("learning", "Learning", 14, "General"), ("people", "People", 16, "General"), ("books", "Books", 17, "General"),
  ("proj-active", "In Progress", 23, "Projects"), ("proj-next", "Not Started", 24, "Projects"), ("proj-hold", "On Hold", 25, "Projects"),
  ("proj-done", "Done & Archived", 26, "Projects"), ("proj-team", "Team", 32, "Projects"),
]
cats = "const DEFAULT_CATS = [\n" + "".join(f'  {{ id: {json.dumps(i)}, name: {json.dumps(n)}, color: {c}, group: {json.dumps(g)} }},\n' for i, n, c, g in STARTER) + "];"
out, n = re.subn(r"const DEFAULT_CATS = \[\n(?:  \{[^\n]*\},\n)+\];", cats, src, count=1)
assert n == 1, "DEFAULT_CATS not found"
subs = [
  ('metaLabel("core").name || "Capability Development"', 'metaLabel("core").name || "2nd Brain"'),
  ("horizon scans (rated technology and trend scans from their Notion Inspiration Pool, each with an SDE priority)", "horizon scans (rated technology and trend scans, each with a priority)"),
  ('" · horizon scans not synced yet"', '""'),
]
for a, b in subs:
    assert out.count(a) >= 1, a
    out = out.replace(a, b)
for bad in ("sspanda88", "So Drama", "CapDev", "SDE priority", "Capability Development\""):
    assert bad not in out, bad
open(os.path.join(root, 'dist/2nd-brain-clean.html'), 'w', encoding='utf-8').write(out)
print('built dist/2nd-brain-clean.html', len(out), 'bytes')
