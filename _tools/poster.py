import sys, os
FONTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonts')
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps

BROWN = (52, 30, 18)
CREAM = (248, 242, 230)
W, H = 800, 1200


TITLE_BOLD = 2  # 제목을 더 굵게: 글자 테두리를 같은 색으로 2px 두껍게


def title_font(size=74):
    # 사이트 이름 "by. mika"와 같은 Abhaya Libre Bold
    return ImageFont.truetype(FONTS + '/AbhayaLibre-Bold.ttf', size)


def sans_font(size=28):
    f = ImageFont.truetype(FONTS + '/Inter.ttf', size)
    f.set_variation_by_axes([28, 620])
    return f


def draw_text_with_shadow(base, items, shadow_rgb, blur=10, alpha=170, bold=0):
    """items: list of (xy, text, font, fill, anchor); bold: extra outline (px) in the text colour to thicken it"""
    sh = Image.new('L', base.size, 0)
    sd = ImageDraw.Draw(sh)
    for xy, t, f, _, anc in items:
        sd.text(xy, t, font=f, fill=255, anchor=anc, stroke_width=3, stroke_fill=255)
    sh = sh.filter(ImageFilter.GaussianBlur(blur)).point(lambda v: v * alpha // 255)
    base.paste(Image.new('RGB', base.size, shadow_rgb), (0, 0), sh)
    d = ImageDraw.Draw(base)
    for xy, t, f, fill, anc in items:
        d.text(xy, t, font=f, fill=fill, anchor=anc, stroke_width=bold, stroke_fill=fill)


def wrap(d, title, f, maxw):
    lines = []
    for part in title.replace('\\n', '\n').split('\n'):
        cur = ''
        for w in part.split(' '):
            t = (cur + ' ' + w).strip()
            if d.textlength(t, font=f) > maxw and cur:
                lines.append(cur); cur = w
            else:
                cur = t
        lines.append(cur)
    return lines


def footer(b, role, year, y=1150):
    s = sans_font()
    draw_text_with_shadow(b, [((48, y), role, s, (255, 255, 255), 'ls'),
                              ((W - 48, y), year, s, (255, 255, 255), 'rs')],
                          (0, 0, 0), blur=8, alpha=200)


def poster(src_path, title, year, out, focus_x=0.5, role='Stylist', zoom=1.0, ink=None, glow=None):
    """ink: title colour (RGB) instead of the automatic brown/cream; glow: strength 0..255 of the soft halo behind the title."""
    src = ImageOps.exif_transpose(Image.open(src_path)).convert('RGB')
    arr = np.asarray(src).astype(int)
    cols = np.where(arr.max(axis=(0, 2)) > 20)[0]; rows = np.where(arr.max(axis=(1, 2)) > 20)[0]
    src = src.crop((cols[0], rows[0], cols[-1] + 1, rows[-1] + 1))  # drop black bars
    sw, sh = src.size; r = max(W / sw, H / sh) * zoom
    im = src.resize((round(sw * r), round(sh * r)), Image.LANCZOS)
    x0 = int(min(max(im.width * focus_x - W / 2, 0), im.width - W)); y0 = (im.height - H) // 2
    b = im.crop((x0, y0, x0 + W, y0 + H)).convert('RGBA')
    light = np.asarray(b.convert('L').crop((0, 40, 560, 150))).mean() > 110
    ov = Image.new('RGBA', (W, H)); od = ImageDraw.Draw(ov)
    tw = (245, 238, 228) if light else (0, 0, 0)
    for y in range(400):
        od.line([(0, y), (W, y)], fill=tw + (int((130 if light else 150) * (1 - y / 400) ** 1.5),))
    for y in range(260):
        od.line([(0, H - 1 - y), (W, H - 1 - y)], fill=(0, 0, 0, int(170 * (1 - y / 260) ** 1.3)))
    b = Image.alpha_composite(b, ov).convert('RGB')
    d = ImageDraw.Draw(b); f = title_font()
    lines = wrap(d, title, f, W - 96)
    items = [((48, 112 + i * 70), l, f, ink or (BROWN if light else CREAM), 'ls') for i, l in enumerate(lines)]
    draw_text_with_shadow(b, items, (250, 245, 236) if light else (0, 0, 0), blur=12, alpha=glow or (150 if light else 190), bold=TITLE_BOLD)
    footer(b, role, year)
    b.save(out, quality=88)


def band(src, role, year, out):
    im = ImageOps.exif_transpose(Image.open(src)).convert('RGB')
    im = im.resize((W, round(im.height * W / im.width)), Image.LANCZOS)
    b = Image.new('RGB', (W, H), (14, 13, 12)); b.paste(im, (0, 0))
    footer(b, role, year, y=im.height + (H - im.height) // 2 + 10)
    b.save(out, quality=88)


if __name__ == '__main__':
    a = sys.argv
    poster(a[1], a[2], a[3], a[4], float(a[5]), a[6], float(a[7]) if len(a) > 7 else 1.0)
