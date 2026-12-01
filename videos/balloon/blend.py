import json
from PIL import Image
plan = json.load(open('out/xf/plan.json'))
for q in plan:
    a = Image.open(f"out/xf/f{q['f']:05d}.png").convert('RGB'); b = Image.open(f"out/full/f{q['f']:05d}.png").convert('RGB')
    Image.blend(a, b, q['alpha']).save(f"out/full/f{q['f']:05d}.png")
print('blended', len(plan))
