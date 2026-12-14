# slop-clear

Strip metadata from images to avoid AI content filtering on Facebook, Instagram, TikTok, and other social media platforms.

## 📖 What It Does

Removes EXIF, XMP, and PNG text metadata that platforms use to detect AI-generated images, while preserving the actual image data. This helps your images pass through AI detection filters without losing the visual content.

## 🚀 Quick Start

### Install

```bash
# Using pip
pip install pillow

# Or from this repository
pip install -e .
```

### Basic Usage

**From Command Prompt:**
```cmd
slop-clear "C:\path\to\image.png"
```

**Or using Python:**
```bash
python -m slop_clear "C:\path\to\image.png"
```

**Or run the batch file directly:**
```cmd
slop-clear.bat "C:\path\to\image.png"
```

### Supported Formats

- **PNG** - Strips tEXt, iTXt, zTXt chunks (description, title, software metadata)
- **JPEG/JPG** - Strips EXIF and XMP data
- **WebP** - Strips most metadata on re-save

## 🛠️ How It Works

The tool removes non-essential PNG chunks that contain metadata:

| Chunk | Contains | Removed? |
|-------|----------|----------|
| `IHDR` | Image dimensions, bit depth | ✅ Preserved (essential) |
| `IDAT` | Actual pixel data | ✅ Preserved (the image!) |
| `IEND` | Image end marker | ✅ Preserved |
| `tEXt` | Key-value text chunks | ✅ Removed |
| `iTXt` | Internationalized text | ✅ Removed |
| `zTXt` | Compressed text | ✅ Removed |
| EXIF | Camera settings, GPS, date | ✅ Removed (JPEG) |
| XMP | Description, creator info | ✅ Removed |

## 📦 Installation

### Option 1: Install via pip (recommended)

```bash
pip install -e .
```

This installs the `slop-clear` command globally.

### Option 2: Use the batch file

1. Navigate to the `slop-clear` directory:
   ```cmd
   cd C:\Users\Legion\Downloads\slop-clear
   ```

2. Run directly:
   ```cmd
   slop-clear.bat "image.png"
   ```

### Option 3: Python module

```bash
python -m slop_clear "image.png"
```

## 📸 Usage Examples

### Single image with spaces in filename:
```cmd
slop-clear "Your Dreams, Reimagined Through SOPs-2.png"
```

### Multiple images:
```cmd
slop-clear "image1.png" "image2.jpg" "photo.webp"
```

### From Python script:
```python
from slop_clear.tool import main
main()
```

## ⚠️ Important Notes

- **Back up your images** before running (modifies files in-place)
- The image itself is preserved - only metadata is removed
- Visual AI detection may still trigger based on image style/quality
- Recommended to also resize/compress if images look "AI-typical"
- Works best on PNG and JPEG formats

## 🐛 Known Limitations

- Some optional PNG blocks may remain (per ExifTool developer guidance)
- Deeply embedded ICC profiles may persist
- Platforms may have other AI detection methods unrelated to metadata

## 🛠️ Development

```bash
# Install dev dependencies
pip install -e ".[dev]"

# Run tests (if any)
pytest

# Lint
flake8 slop_clear/
```

## 📄 License

MIT - see [LICENSE](LICENSE) for details.

## 🤝 Contributing

1. Fork the repo
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Create a Pull Request

## 📬 Contact

- GitHub: [diggajupadhyay/slop-clear](https://github.com/diggajupadhyay/slop-clear)
- Issues: [GitHub Issues](https://github.com/diggajupadhyay/slop-clear/issues)