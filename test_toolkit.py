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
# test_image_processing_toolkit MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------
import unittest
from PIL import Image
from toolkit import(
    apply_grayscale,
    apply_blur,
    apply_sharpen,
    apply_sobel
)


# ------------------------------------
# test image processing toolkit
# ------------------------------------
class TestImgaeProcessingToolkit(unittest.TestCase):

    def create_test_image(self):
        img = Image.new("RGB", (3, 3))
        pixels = img.load()

        # Simple known pattern
        pixels[0, 0] = (0, 0, 0)
        pixels[1, 0] = (100, 100, 100)
        pixels[2, 0] = (200, 200, 200)

        pixels[0, 1] = (50, 50, 50)
        pixels[1, 1] = (150, 150, 150)
        pixels[2, 1] = (250, 250, 250)

        pixels[0, 2] = (0, 0, 0)
        pixels[1, 2] = (100, 100, 100)
        pixels[2, 2] = (200, 200, 200)

        return img
    
    # --------------------
    # grayscale
    # --------------------
    def test_grayscale_identity(self):
        img = self.create_test_image()
        out = apply_grayscale(img)
        self.assertEqual(
            out.getpixel((1, 1)), (150, 150, 150)
        )
    
    # --------------------
    # blur
    # --------------------
    def test_blur_center_pixel(self):
        img = self.create_test_image()
        out = apply_blur(img)

        # Average of surrounding 3x3 values
        sum = 0 + 100 + 200 + 50 + 150 + 250 + 0 + 100 + 200
        expected = round(sum / 9)
        self.assertEqual(
            out.getpixel((1, 1)), 
            (expected, expected, expected)
        )
    
    # --------------------
    # sharpen
    # --------------------
    def test_sharpen_center_pixel(self):
        img = self.create_test_image()
        out = apply_sharpen(img)

        # Expected sharpen result (manually computed)
        self.assertEqual(
            out.getpixel((1, 1)), (250, 250, 250)
        )

    # --------------------
    # sobel
    # --------------------
    def test_sobel_edge_direction(self):
        img = self.create_test_image()
        out = apply_sobel(img)

        # Center should detect vertical gradient
        center = out.getpixel((1, 1))[0]
        self.assertTrue(center > 0)
    
    # --------------------
    # edge cases
    # --------------------
    def test_small_image_no_crash(self):
        img = Image.new("RGB", (1, 1), (128, 128, 128))
        apply_grayscale(img)
        apply_blur(img)
        apply_sharpen(img)
        apply_sobel(img)    # Should not crash
    
    def test_border_pixels_unchanges(self):
        img = self.create_test_image()
        out = apply_blur(img)
        self.assertEqual(
            out.getpixel((0, 0)), (0, 0, 0)
        )


if __name__ == "__main__":
    unittest.main()
