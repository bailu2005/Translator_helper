#!/usr/bin/env python3
"""Generate extension icons from assets/icon-source.png.

The source can be PNG/JPEG/WebP. Off-white pixels connected to the image border
are made transparent, then the artwork is cropped, padded and resized.
"""

from __future__ import annotations

import sys
from collections import deque
from pathlib import Path

from PIL import Image, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / 'assets'
PUBLIC_ICON = ROOT / 'public' / 'icon'
STORE = ROOT / 'store'

SOURCE_NAMES = [
    'icon-source.png',
    'icon-source.jpg',
    'icon-source.jpeg',
    'icon-source.webp',
]
SIZES = (16, 32, 48, 128)
EDGE_SIZE = 300
PADDING_RATIO = 0.02


def find_source() -> Path:
    for name in SOURCE_NAMES:
        path = ASSETS / name
        if path.is_file():
            return path
    candidates = ', '.join(str(ASSETS / name) for name in SOURCE_NAMES)
    raise SystemExit(f'Missing icon source. Save the original image as one of: {candidates}')


def is_background(pixel: tuple[int, int, int, int]) -> bool:
    r, g, b, a = pixel
    if a < 16:
        return True
    return min(r, g, b) >= 230 and (max(r, g, b) - min(r, g, b)) <= 18


def remove_outer_background(image: Image.Image) -> Image.Image:
    image = image.convert('RGBA')
    width, height = image.size
    pixels = image.load()

    if all(pixels[x, y][3] < 16 for x, y in ((0, 0), (width - 1, 0), (0, height - 1), (width - 1, height - 1))):
        return image

    visited = bytearray(width * height)
    queue: deque[tuple[int, int]] = deque()

    def enqueue(x: int, y: int) -> None:
        index = y * width + x
        if visited[index]:
            return
        if not is_background(pixels[x, y]):
            return
        visited[index] = 1
        queue.append((x, y))

    for x in range(width):
        enqueue(x, 0)
        enqueue(x, height - 1)
    for y in range(height):
        enqueue(0, y)
        enqueue(width - 1, y)

    while queue:
        x, y = queue.popleft()
        for nx, ny in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)):
            if 0 <= nx < width and 0 <= ny < height:
                enqueue(nx, ny)

    for y in range(height):
        row = y * width
        for x in range(width):
            if visited[row + x]:
                r, g, b, _ = pixels[x, y]
                pixels[x, y] = (r, g, b, 0)

    return image


def crop_to_content(image: Image.Image) -> Image.Image:
    bbox = image.getbbox()
    if bbox is None:
        raise SystemExit('Source image is fully transparent after background removal.')
    return image.crop(bbox)


def square_with_padding(image: Image.Image, padding_ratio: float = PADDING_RATIO) -> Image.Image:
    width, height = image.size
    side = max(width, height)
    padding = max(1, round(side * padding_ratio))
    canvas_side = side + padding * 2
    canvas = Image.new('RGBA', (canvas_side, canvas_side), (0, 0, 0, 0))
    canvas.alpha_composite(image, ((canvas_side - width) // 2, (canvas_side - height) // 2))
    return canvas


def resize(image: Image.Image, size: int) -> Image.Image:
    resized = image.resize((size, size), Image.Resampling.LANCZOS)
    if size <= 48:
        resized = resized.filter(ImageFilter.UnsharpMask(radius=0.6, percent=60, threshold=0))
    return resized


def main() -> int:
    source = find_source()
    image = Image.open(source)
    image = remove_outer_background(image)
    image = crop_to_content(image)
    image = square_with_padding(image)

    PUBLIC_ICON.mkdir(parents=True, exist_ok=True)
    STORE.mkdir(parents=True, exist_ok=True)

    for size in SIZES:
        output = PUBLIC_ICON / f'{size}.png'
        resize(image, size).save(output, optimize=True)
        print(f'wrote {output.relative_to(ROOT)}')

    edge = resize(image, EDGE_SIZE)
    edge_path = STORE / 'edge-logo-300.png'
    edge.save(edge_path, optimize=True)
    print(f'wrote {edge_path.relative_to(ROOT)}')

    chrome_store = STORE / 'chrome-icon-128.png'
    resize(image, 128).save(chrome_store, optimize=True)
    print(f'wrote {chrome_store.relative_to(ROOT)}')

    preview = Image.new('RGBA', (16 + 32 + 48 + 128 + 64, 128), (0, 0, 0, 0))
    x = 16
    for size in SIZES:
        preview.alpha_composite(resize(image, size), (x, 128 - size))
        x += size + 16
    preview_path = STORE / 'icon-preview.png'
    preview.save(preview_path, optimize=True)
    print(f'wrote {preview_path.relative_to(ROOT)}')

    return 0


if __name__ == '__main__':
    sys.exit(main())
