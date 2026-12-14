"""Frames at given times on one sheet: python contact_sheet.py episodes/<slug> OUT.jpg T1 T2 ..."""
import sys
from PIL import Image
import briefvideo as bv

bv.load_episode(sys.argv[1])
times = [float(x) for x in sys.argv[3:]]
sheet = Image.new('RGB', (1440, 270 * ((len(times) + 2) // 3)))
for i, t in enumerate(times):
    sheet.paste(bv.frame_at(t).resize((480, 270)), ((i % 3) * 480, (i // 3) * 270))
sheet.save(sys.argv[2])
