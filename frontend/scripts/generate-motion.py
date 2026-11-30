"""Generate original, seamless Synora motion assets. Requires Pillow and ffmpeg."""
import math
import pathlib
import subprocess
from PIL import Image, ImageDraw, ImageFilter

OUT = pathlib.Path(__file__).resolve().parents[1] / "public" / "media"
OUT.mkdir(parents=True, exist_ok=True)
W, H, FPS, SECONDS = 960, 540, 24, 8
command = ["ffmpeg", "-y", "-f", "rawvideo", "-vcodec", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-an", "-c:v", "libx264", "-preset", "medium", "-crf", "23", "-pix_fmt", "yuv420p", "-g", "12", "-movflags", "+faststart", str(OUT / "synora-flow.mp4")]
process = subprocess.Popen(command, stdin=subprocess.PIPE, stderr=subprocess.PIPE)
for frame in range(FPS * SECONDS):
    t = frame / (FPS * SECONDS) * math.tau
    image = Image.new("RGB", (W, H), (8, 30, 23))
    glow = Image.new("RGB", (W, H))
    brush = ImageDraw.Draw(glow)
    cx, cy = 695 + 45 * math.sin(t), 265 + 30 * math.cos(t)
    for radius in range(330, 0, -8):
        power = (1 - radius / 340) ** 1.6
        brush.ellipse((cx-radius, cy-radius*.8, cx+radius, cy+radius*.8), fill=(int(10+power*34), int(30+power*59), int(23+power*27)))
    image = Image.blend(image, glow.filter(ImageFilter.GaussianBlur(35)), .85)
    lines = Image.new("RGB", (W, H))
    draw = ImageDraw.Draw(lines)
    for strand in range(85):
        points = []
        for step in range(220):
            a = step / 219 * math.tau
            twist = a + t + strand * .012
            radius = 125 + strand * 1.7 + 22 * math.sin(a * 3 + t)
            x = cx + math.cos(a) * radius + 38 * math.sin(twist * 2)
            y = cy + math.sin(a) * radius * .64 + 38 * math.cos(twist)
            points.append((x, y))
        brightness = (math.sin(strand * .13 + t) + 1) / 2
        draw.line(points, fill=(int(35+brightness*54), int(80+brightness*83), int(49+brightness*47)), width=1)
    from PIL import ImageChops
    image = ImageChops.screen(image, lines)
    draw = ImageDraw.Draw(image)
    for dot in range(45):
        x = (dot * 173.7) % W
        y = (dot * 79.3 + 10 * math.sin(t + dot)) % H
        draw.ellipse((x, y, x+1, y+1), fill=(91, 136, 102))
    if frame == 0:
        image.save(OUT / "synora-flow.jpg", quality=90)
    process.stdin.write(image.tobytes())
process.stdin.close()
error = process.stderr.read().decode()
if process.wait():
    raise RuntimeError(error)
print(f"Created video and poster in {OUT}")
