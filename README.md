# QR Code Generator Tool

## Description
A Python-based QR Code Generator that converts text and URLs into scannable QR code images with customizable filenames, colors, and configurations.

## Features
- Accepts URLs and text through user input.
- Generates scannable QR codes.
- Supports custom filenames.
- Allows custom foreground and background colors.
- Supports QR version, error correction, box size, and border configuration.
- Saves QR codes as PNG images.

## Technologies Used
- Python
- qrcode
- Pillow (PIL)

## Installation

Install the required package:

```bash
pip install "qrcode[pil]"
```

## How to Run

1. Clone or download this repository.
2. Open the project folder in VS Code.
3. Install the required package.
4. Run the Python file:

```bash
python generating_qr.py
```

5. Enter the required details in the terminal.
6. Your QR code will be saved as a PNG image.

## Example
- Input: `https://www.google.com`
- Filename: `google_qr`
- Foreground Color: `blue`
- Background Color: `white`
- Output: `google_qr.png`

## Project Structure

```text
qr_code_generator/
│
├── generating_qr.py
└── google_qr.png
```

## Learning Outcomes
- Understanding Python libraries and package installation.
- Working with user input.
- Generating and customizing QR codes.
- Saving images using Python.
- Understanding QR code configuration.
