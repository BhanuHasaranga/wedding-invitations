import random
from PIL import Image, ImageOps

SRC = r"D:\Projects\wedding-invitations\kanishka_and_hashini\ref\pngtree-pink-heart-png-png-image_11502182.png"
OUT = r"D:\Projects\wedding-invitations\kanishka_and_hashini\site\assets\heart-pattern.png"

random.seed(42)

def remove_white_bg(img, threshold=235):
    img = img.convert("RGBA")
    datas = img.getdata()
    new_data = []
    for r, g, b, a in datas:
        if r >= threshold and g >= threshold and b >= threshold:
            new_data.append((r, g, b, 0))
        else:
            new_data.append((r, g, b, a))
    img.putdata(new_data)
    return img

heart = Image.open(SRC)
heart = remove_white_bg(heart)

# trim transparent border
bbox = heart.getbbox()
heart = heart.crop(bbox)

TILE_W, TILE_H = 900, 1400
canvas = Image.new("RGBA", (TILE_W, TILE_H), (0, 0, 0, 0))

N_HEARTS = 14
for _ in range(N_HEARTS):
    size = random.randint(40, 110)
    angle = random.uniform(0, 360)
    opacity = random.uniform(0.10, 0.28)

    h = heart.resize((size, int(size * heart.height / heart.width)), Image.LANCZOS)
    h = h.rotate(angle, expand=True, resample=Image.BICUBIC)

    # apply opacity
    r, g, b, a = h.split()
    a = a.point(lambda p: int(p * opacity))
    h = Image.merge("RGBA", (r, g, b, a))

    x = random.randint(-h.width // 4, TILE_W - h.width * 3 // 4)
    y = random.randint(-h.height // 4, TILE_H - h.height * 3 // 4)

    canvas.alpha_composite(h, (x, y))

canvas.save(OUT)
print("saved", OUT, canvas.size)
