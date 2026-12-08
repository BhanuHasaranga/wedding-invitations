import random
from PIL import Image, ImageOps

SRC = r"D:\Projects\wedding-invitations\kanishka_and_hashini\ref\preview-20261125-004714-42b47113.avif"
OUT = r"D:\Projects\wedding-invitations\kanishka_and_hashini\site\assets\heart-pattern.png"

random.seed(42)

heart = Image.open(SRC).convert("RGBA")

# trim transparent border
bbox = heart.getbbox()
heart = heart.crop(bbox)

TILE_W, TILE_H = 900, 1400
canvas = Image.new("RGBA", (TILE_W, TILE_H), (0, 0, 0, 0))

N_HEARTS = 14
MAX_ATTEMPTS = 200
PADDING = 10  # minimum gap between heart bounding boxes

placed_boxes = []

def overlaps(box, boxes, padding):
    x0, y0, x1, y1 = box
    x0 -= padding; y0 -= padding; x1 += padding; y1 += padding
    for bx0, by0, bx1, by1 in boxes:
        if x0 < bx1 and x1 > bx0 and y0 < by1 and y1 > by0:
            return True
    return False

placed = 0
attempts = 0
while placed < N_HEARTS and attempts < MAX_ATTEMPTS:
    attempts += 1
    size = random.randint(60, 150)
    angle = random.uniform(0, 360)
    opacity = random.uniform(0.55, 0.85)

    h = heart.resize((size, int(size * heart.height / heart.width)), Image.LANCZOS)
    h = h.rotate(angle, expand=True, resample=Image.BICUBIC)

    x = random.randint(0, max(1, TILE_W - h.width))
    y = random.randint(0, max(1, TILE_H - h.height))
    box = (x, y, x + h.width, y + h.height)

    if overlaps(box, placed_boxes, PADDING):
        continue

    # apply opacity
    r, g, b, a = h.split()
    a = a.point(lambda p: int(p * opacity))
    h = Image.merge("RGBA", (r, g, b, a))

    canvas.alpha_composite(h, (x, y))
    placed_boxes.append(box)
    placed += 1

canvas.save(OUT)
print("saved", OUT, canvas.size, "placed", placed, "of", N_HEARTS)
