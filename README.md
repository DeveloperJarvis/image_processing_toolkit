# image_processing_toolkit

A **Python-based image processing toolkit** that implements fundamental image filters using **explicit pixel-level math** and **manual convolution**, relying only on **Pillow (PIL)** for image input/output.

This project is designed for **learning, interviews, and low-level understanding** of how image filters work internally.

---

## Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Design Goals](#design-goals)
- [Supported Filters](#supported-filters)
- [Architecture Overview](#architecture-overview)
- [Requirements](#requirements)
- [Usage](#usage)
- [Implementation Notes](#implementation-notes)
- [Limitations](#limitations)
- [Roadmap](#roadmap)
- [License](#license)
- [Author](#author)

---

## Overview

**image_processing_toolkit** provides a minimal yet powerful framework for applying common image filters using **raw pixel manipulation and mathematical operations**.

Unlike high-level libraries such as OpenCV, this toolkit explicitly implements:

- Grayscale conversion
- Convolution-based filters
- Sobel edge detection

This makes it ideal for understanding **how image processing algorithms actually work** under the hood.

---

## Features

- 📷 Load and save images using Pillow
- 🎨 Grayscale conversion using luminance formula
- 🌫 Blur filter via kernel convolution
- ✨ Sharpen filter using high-pass kernel
- 🧭 Edge detection using Sobel operator
- 🧮 Manual pixel math (no NumPy, no OpenCV)
- 💻 CLI and library usage support

---

## Design Goals

- **Educational clarity** over performance
- **No hidden abstractions**
- **Explicit mathematical operations**
- **Cross-platform compatibility**
- **Minimal dependencies**

---

## Supported Filters

### Grayscale

Converts RGB images to grayscale using:

```
Gray = 0.299R + 0.587G + 0.114B
```

---

### Blur

Applies smoothing via convolution using a 3×3 kernel:

```
1 1 1
1 1 1   × 1/9
1 1 1
```

---

### Sharpen

Enhances image details using a high-pass kernel:

```
 0 -1  0
-1  5 -1
 0 -1  0
```

---

### Edge Detection (Sobel)

Detects edges using gradient magnitude:

**Gx**

```
-1  0  1
-2  0  2
-1  0  1
```

**Gy**

```
-1 -2 -1
 0  0  0
 1  2  1
```

```
G = sqrt(Gx² + Gy²)
```

---

## Architecture Overview

```
CLI Interface
     ↓
Image Loader (Pillow)
     ↓
Pixel Buffer
     ↓
Filter Engine
     ↓
Image Writer (Pillow)
```

---

## Requirements

- Python 3.x
- Pillow (`pip install pillow`)

---

## Usage

### Command-Line Interface

```bash
python img_tool.py input.jpg output.jpg --filter grayscale
python img_tool.py input.jpg output.jpg --filter blur
python img_tool.py input.jpg output.jpg --filter sharpen
python img_tool.py input.jpg output.jpg --filter edge
```

---

### Library Usage

```python
from image_processing_toolkit import filters

filters.apply_grayscale(image)
filters.apply_blur(image)
filters.apply_sharpen(image)
filters.apply_sobel(image)
```

---

## Implementation Notes

- All filters use **manual convolution**
- Pixel values are **clamped between 0–255**
- Border pixels are handled via boundary checks
- Images are processed in **RGB mode**

---

## Limitations

- Not optimized for large images
- No GPU acceleration
- No floating-point image formats
- No real-time preview

These limitations are intentional to keep the focus on **core algorithm understanding**.

---

## Roadmap

- Gaussian blur
- Custom kernel support
- Histogram equalization
- Batch processing
- Performance optimizations
- Optional NumPy backend

---

## License

This project is licensed under the **GNU General Public License v3.0 or later**.

See the `LICENSE` file for more details.

---

## Author

**Developer Jarvis (Pen Name)**
GitHub: [https://github.com/DeveloperJarvis](https://github.com/DeveloperJarvis)
