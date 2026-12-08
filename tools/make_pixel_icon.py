r"""Makes a multi-size .ico from small pixel art (res\exe.png -> res\hyperzone.ico).
Sizes at or above the art's size are scaled by whole steps with hard pixel edges and padded;
smaller ones are box-filtered down. usage: python tools\make_pixel_icon.py in.png out.ico"""
import io, struct, sys
from PIL import Image

src = Image.open(sys.argv[1]).convert('RGBA')
frames = []
for s in (16, 24, 32, 48, 64, 96, 128, 256):
    if s >= src.width:
        k = s // src.width
        im = src.resize((src.width * k, src.height * k), Image.NEAREST)
        canvas = Image.new('RGBA', (s, s), (0, 0, 0, 0))
        canvas.paste(im, ((s - im.width) // 2, (s - im.height) // 2))
    else:
        canvas = src.resize((s, s), Image.BOX if src.width % s == 0 else Image.LANCZOS)
    buf = io.BytesIO()
    canvas.save(buf, 'PNG')
    frames.append((s, buf.getvalue()))
with open(sys.argv[2], 'wb') as f:
    f.write(struct.pack('<HHH', 0, 1, len(frames)))
    off = 6 + 16 * len(frames)
    for s, d in frames:
        f.write(struct.pack('<BBBBHHII', s % 256, s % 256, 0, 0, 1, 32, len(d), off))
        off += len(d)
    for _, d in frames:
        f.write(d)
print('wrote', sys.argv[2], [s for s, _ in frames])
