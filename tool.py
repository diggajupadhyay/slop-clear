#!/usr/bin/env python3
"""
slop-clear - Strip metadata from images to avoid AI content detection
on platforms like Facebook, Instagram, TikTok.

Removes EXIF, XMP, and other metadata that could trigger AI filters
while preserving the actual image data.
"""

import sys
import os
import struct


def strip_png_metadata(filepath):
    """Strip metadata from PNG files by keeping only essential chunks."""
    with open(filepath, 'rb') as f:
        data = f.read()

    # Verify PNG signature
    sig = data[:8]
    expected_sig = b'\x89PNG\r\n\x1a\n'
    if sig != expected_sig:
        print(f"Error: Not a valid PNG file: {filepath}")
        return False

    # Parse chunks, keeping only IHDR, IDAT, IEND
    output = b'\x89PNG\r\n\x1a\n'  # Start with signature
    offset = 8

    while offset < len(data):
        if offset + 8 > len(data):
            break
        chunk_len = struct.unpack('>I', data[offset:offset+4])[0]
        chunk_type = data[offset+4:offset+8]
        chunk_data = data[offset+8:offset+8+chunk_len]

        # Keep only IHDR, IDAT, IEND chunks (removes all text metadata)
        if chunk_type in (b'IHDR', b'IDAT', b'IEND'):
            output += data[offset:offset+12+chunk_len]

        offset += 12 + chunk_len

    # Ensure IEND is present
    if not output.endswith(b'IEND'):
        output += b'IEND' + b'\xae\x42\x60\x82'

    with open(filepath, 'wb') as f:
        f.write(output)

    print(f"  [OK] PNG metadata stripped: {filepath}")
    return True


def strip_jpeg_metadata(filepath):
    """Strip metadata from JPEG files using Pillow."""
    try:
        from PIL import Image
        img = Image.open(filepath)
        # Save with minimal metadata
        img.save(filepath, 'JPEG', quality=95, optimize=True, exif=b'')
        img.close()
        print(f"  [OK] JPEG metadata stripped: {filepath}")
        return True
    except Exception as e:
        print(f"  [ERROR] Could not process JPEG: {filepath}: {e}")
        return False


def strip_image_metadata(filepath):
    """Strip metadata from an image based on its format."""
    ext = os.path.splitext(filepath)[1].lower()

    if ext == '.png':
        return strip_png_metadata(filepath)
    elif ext in ('.jpg', '.jpeg'):
        return strip_jpeg_metadata(filepath)
    elif ext == '.webp':
        try:
            from PIL import Image
            img = Image.open(filepath)
            img.save(filepath, 'WEBP', quality=80)
            img.close()
            print(f"  [OK] WebP metadata stripped: {filepath}")
            return True
        except Exception as e:
            print(f"  [ERROR] Could not process WebP: {filepath}: {e}")
            return False
    else:
        print(f"  [SKIP] Unsupported format: {ext}")
        return False


def main():
    """Main entry point for slop-clear."""
    print("=== slop-clear: Strip image metadata ===")
    print("   Removes metadata that triggers AI content filters")
    print()

    # Check if paths were provided as arguments
    if len(sys.argv) > 1:
        files = sys.argv[1:]
    else:
        # Default: process all images in current directory
        files = [f for f in os.listdir('.') 
                 if f.lower().endswith(('.png', '.jpg', '.jpeg', '.webp'))]

    if not files:
        print("No image files found.")
        if len(sys.argv) <= 1:
            print("Usage: python tool.py [image-file] [image-file] ...")
            print("   Or run from a directory containing images.")
        return

    total = len(files)
    success = 0
    skipped = 0
    errors = 0

    print(f"Processing {total} file(s)...\n")

    for filepath in files:
        if not os.path.isfile(filepath):
            print(f"  [SKIP] Not a file: {filepath}")
            skipped += 1
            continue

        if strip_image_metadata(filepath):
            success += 1
        else:
            errors += 1

    print(f"\n=== Complete ===")
    print(f"  Success: {success}")
    print(f"  Skipped: {skipped}")
    print(f"  Errors: {errors}")


if __name__ == '__main__':
    main()