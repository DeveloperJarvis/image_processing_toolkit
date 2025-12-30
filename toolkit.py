# --------------------------------------------------
# -*- Python -*- Compatibility Header
#
# Copyright (C) 2023 Developer Jarvis (Pen Name)
#
# This file is part of the image_processing_toolkit Library. This library is free
# software; you can redistribute it and/or modify it under the
# terms of the GNU General Public License as published by the
# Free Software Foundation; either version 3, or (at your option)
# any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program. If not, see <https://www.gnu.org/licenses/>.
#
# SPDX-License-Identifier: GPL-3.0-or-later
#
# image_processing_toolkit - Implement filters: blur, sharpen, edge-detect (Sobel), grayscale
#                   Use only Pillow or raw pixel manipulations
#                   Skills: math + image manipulation
#
# Author: Developer Jarvis (Pen Name)
# Contact: https://github.com/DeveloperJarvis
#
# --------------------------------------------------

# --------------------------------------------------
# image_processing_toolkit MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------
from PIL import Image
import math


# --------------------------------------------------
# utility functions
# --------------------------------------------------
def clamp(value):
    return max(0, min(255, int(round(value))))


def load_image(path):
    return Image.open(path).convert("RGB")


def save_image(image, path):
    image.save(path)


# --------------------------------------------------
# pixel operations
# --------------------------------------------------
def apply_grayscale(image):
    w, h = image.size
    pixels = image.load()

    for y in range(h):
        for x in range(w):
            r, g, b = pixels[x, y]
            gray = clamp(
                0.299 * r + 0.587 * g + 0.114 * b
            )
            pixels[x, y] = (gray, gray, gray)
    
    return image


def convolve(image, kernel, factor=1.0, bias=0):
    w, h = image.size
    pixels = image.load()
    output = image.copy()
    out_pixels = output.load()

    k = len(kernel)
    offset = k // 2

    for y in range(offset, h - offset):
        for x in range(offset, w - offset):
            r = b = g = 0
            for ky in range(k):
                for kx in range(k):
                    px = x + kx - offset
                    py = y + ky - offset
                    pr, pg, pb = pixels[px, py]
                    weight = kernel[ky][kx]
                    r += pr * weight
                    g += pg * weight
                    b += pb * weight
            
            out_pixels[x, y] = (
                clamp(r * factor + bias),
                clamp(g * factor + bias),
                clamp(b * factor + bias),
            )
    
    return output


# --------------------------------------------------
# filters
# --------------------------------------------------
def apply_blur(image):
    kernel = [
        [1, 1, 1],
        [1, 1, 1],
        [1, 1, 1],
    ]
    return convolve(image, kernel, factor=1 / 9)


def apply_sharpen(image):
    kernel = [
        [0, -1, 0],
        [-1, 5, -1],
        [0, -1, 0],
    ]
    return convolve(image, kernel)


def apply_sobel(image):
    image = apply_grayscale(image)
    w, h = image.size
    pixels = image.load()
    output = image.copy()
    out_pixels = output.load()

    gx_kernel = [
        [-1, 0, 1],
        [-2, 0, -2],
        [-1, 0, 1],
    ]

    gy_kernel = [
        [-1, -2, -1],
        [0, 0, 0],
        [1, 2, 1],
    ]

    for y in range(1, h -1):
        for x in range(1, w - 1):
            gx = gy = 0
            for ky in range(3):
                for kx in range(3):
                    px = x + kx - 1
                    py = y + ky - 1
                    intensity = pixels[px, py][0]
                    gx += intensity * gx_kernel[ky][kx]
                    gy += intensity * gy_kernel[ky][kx]
            
            magnitude = clamp(math.sqrt(
                gx * gx + gy * gy
            ))
            out_pixels[x, y] = (
                magnitude, magnitude, magnitude
            )
    
    return output


# --------------------------------------------------
# cli
# --------------------------------------------------
def main():
    import sys

    if len(sys.argv) != 4:
        print("Usage:")
        print("  python toolkit.py <input_image>" +
              "<output_image> <filter>")
        print()
        print("Filters:")
        print("  grayscale")
        print("  blur")
        print("  sharpen")
        print("  sobel")
        sys.exit(1)
    
    input_path = sys.argv[1]
    output_path = sys.argv[2]
    filter_name = sys.argv[3].lower()

    try:
        image = load_image(input_path)

        if filter_name == "grayscale":
            result = apply_grayscale(image)
        elif filter_name == "blur":
            result = apply_blur(image)
        elif filter_name == "sharpen":
            result = apply_sharpen(image)
        elif filter_name == "sobel":
            result = apply_sobel(image)
        else:
            raise ValueError(
                f"Unkown filter: {filter_name}"
            )
        
        save_image(result, output_path)
        print(f"✔️ Saved processed image to {output_path}")
    
    except FileNotFoundError:
        print("❌ Input file not found")
        sys.exit(2)
    except Exception as e:
        print(f"❌ Error {e}")
        sys.exit(3)


if __name__ == "__main__":
    main()
