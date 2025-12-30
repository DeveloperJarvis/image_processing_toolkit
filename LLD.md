# Low-Level Design (LLD)

## Image Processing Toolkit (Python)

---

## 1. Overview

The Image Processing Toolkit is a **Python-based library and CLI tool** that performs **core image filtering operations** using **explicit pixel-level computations**, not high-level library shortcuts.

Supported filters:

- Grayscale conversion
- Blur (Box / Gaussian-style)
- Sharpen
- Edge detection (Sobel operator)

The toolkit is designed to emphasize:

- Mathematical understanding of filters
- Manual convolution and kernel operations
- Predictable, deterministic output

---

## 2. Functional Requirements

### Core Filters

| Filter      | Description                           |
| ----------- | ------------------------------------- |
| Grayscale   | Convert RGB image to intensity image  |
| Blur        | Smooth image using kernel convolution |
| Sharpen     | Enhance edges using high-pass filter  |
| Edge Detect | Detect edges using Sobel operator     |

### Input / Output

- Load images from disk
- Save processed images
- Support common formats (PNG, JPG)

### Modes

- Library usage (importable functions)
- CLI usage (command-line tool)

---

## 3. Non-Functional Requirements

- No use of OpenCV or NumPy
- Use only Pillow for loading/saving images
- Manual pixel access and math
- Efficient but readable implementation
- Cross-platform compatibility

---

## 4. High-Level Architecture

```
CLI Interface
     ↓
Image Loader (Pillow)
     ↓
Pixel Buffer (2D Array)
     ↓
Filter Engine
     ↓
Image Writer (Pillow)
```

---

## 5. Core Modules (LLD)

---

## 5.1 Image Loader Module

**Responsibilities**

- Load image from disk
- Convert image to RGB mode
- Extract pixel data

**Inputs**

- File path
- Image format

**Outputs**

- 2D pixel matrix (height × width × RGB)

---

## 5.2 Pixel Buffer

**Purpose**
Abstracts raw image data into a mutable structure.

**Structure**

- 2D list of pixels
- Each pixel: `(R, G, B)` tuple
- Pixel values range: `0–255`

**Responsibilities**

- Get/set pixel values
- Boundary checking
- Clamping values

---

## 5.3 Filter Engine

Central processing component that applies filters using **explicit math**.

---

### 5.3.1 Grayscale Filter

**Method**

- Weighted sum conversion

**Formula**

```
Gray = 0.299R + 0.587G + 0.114B
```

**Output**

- RGB image with `R = G = B = Gray`

---

### 5.3.2 Blur Filter

**Method**

- Convolution with smoothing kernel

**Example Kernel (3×3 Box Blur)**

```
1 1 1
1 1 1   × 1/9
1 1 1
```

**Responsibilities**

- Apply kernel over each pixel
- Handle edges via padding or skipping
- Average surrounding pixel values

---

### 5.3.3 Sharpen Filter

**Method**

- High-pass convolution

**Kernel Example**

```
 0 -1  0
-1  5 -1
 0 -1  0
```

**Effect**

- Emphasizes pixel differences
- Enhances edges and fine detail

---

### 5.3.4 Edge Detection (Sobel)

**Method**

- Gradient magnitude computation

**Sobel Kernels**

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

**Gradient Calculation**

```
G = sqrt(Gx² + Gy²)
```

**Output**

- High-intensity values represent edges
- Typically converted to grayscale

---

## 6. Convolution Engine

**Responsibilities**

- Apply NxN kernel to pixel buffer
- Iterate through image excluding borders
- Accumulate weighted sums
- Normalize and clamp output values

**Edge Handling Options**

- Zero padding
- Pixel replication
- Ignore border pixels

(Default: ignore borders for simplicity)

---

## 7. CLI Interface

### Command Format

```
python img_tool.py <input> <output> --filter <type>
```

### Example

```
python img_tool.py input.jpg output.jpg --filter sobel
```

### Supported Filters

- `grayscale`
- `blur`
- `sharpen`
- `edge`

---

## 8. Error Handling

- Invalid image paths
- Unsupported formats
- Incorrect filter names
- Numeric overflow protection
- File permission issues

---

## 9. Performance Considerations

- Pure Python pixel loops (intentionally)
- Small kernel sizes (3×3)
- No vectorization (educational clarity)

---

## 10. Testing Strategy

### Unit Tests

- Pixel math correctness
- Kernel convolution accuracy
- Boundary behavior

### Image Tests

- Known input → expected output
- Small synthetic images (3×3, 5×5)

---

## 11. Extensibility

Future enhancements:

- Gaussian blur
- Custom kernels
- Color edge detection
- Histogram equalization
- Batch processing
- Real-time preview

---

## 12. Summary

This Image Processing Toolkit:

- Demonstrates **core image processing mathematics**
- Uses **manual convolution**
- Avoids high-level abstractions
- Is ideal for learning, interviews, and systems-level understanding
