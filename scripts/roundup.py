import sys, os
from PIL import Image

def build(slugs, out_path="/downloads/ig-roundup.jpg", size=1080, cols=3):
    imgs = []
    for s in slugs:
        p = f"static/img/{s}.webp"
        if not os.path.exists(p):
            continue
        im = Image.open(p).convert("RGB")
        w, h = im.size
        side = min(w, h)
        im = im.crop(((w - side)//2, (h - side)//2, (w + side)//2, (h + side)//2)).resize((size//cols, size//cols), Image.LANCZOS)
        imgs.append(im)
    if not imgs:
        raise SystemExit("no images")
    cell = size // cols
    rows = (len(imgs) + cols - 1) // cols
    canvas = Image.new("RGB", (size, cell * rows), (17, 17, 17))
    for i, im in enumerate(imgs[:cols*rows]):
        canvas.paste(im, ((i % cols) * cell, (i // cols) * cell))
    canvas.save(out_path, "JPEG", quality=90)
    return out_path, len(imgs)

if __name__ == "__main__":
    print(build(sys.argv[1:]))
